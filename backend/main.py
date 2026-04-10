"""
FastAPI Backend for Child-Saver
Endpoints: /predict, /insights, /summary, /age-rules
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from typing import Optional
import joblib
import pandas as pd
import numpy as np
import json
import os
import sys

# Add parent dir to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from backend.utils.recommender import get_recommendations, get_age_based_rules

app = FastAPI(
    title="Child-Saver API",
    description="AI-powered screen time analysis and recommendations for children",
    version="1.0.0",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files for charts
CHARTS_DIR = os.path.join(os.path.dirname(__file__), '..', 'analysis', 'charts')
if os.path.exists(CHARTS_DIR):
    app.mount("/charts", StaticFiles(directory=CHARTS_DIR), name="charts")

# Load ML model and encoders
MODELS_DIR = os.path.join(os.path.dirname(__file__), '..', 'models')
model_data = None
encoders_data = None

try:
    model_data = joblib.load(os.path.join(MODELS_DIR, 'model.pkl'))
    encoders_data = joblib.load(os.path.join(MODELS_DIR, 'encoders.pkl'))
    print("ML model and encoders loaded successfully")
except Exception as e:
    print(f"Warning: Could not load ML model: {e}")

# Load research summary
SUMMARY_PATH = os.path.join(os.path.dirname(__file__), '..', 'analysis', 'reports', 'research_summary.txt')
research_summary = ""
try:
    with open(SUMMARY_PATH, 'r', encoding='utf-8') as f:
        research_summary = f.read()
except Exception as e:
    print(f"Warning: Could not load research summary: {e}")

# Load cleaned dataset for insights
CLEANED_DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'cleaned', 'cleaned_dataset.csv')
insights_cache = None


def compute_insights():
    """Compute dataset insights."""
    global insights_cache
    if insights_cache:
        return insights_cache
    try:
        df = pd.read_csv(CLEANED_DATA_PATH)
        # Coerce numeric columns
        for col in df.columns:
            if any(col.endswith(s) for s in ['_Numeric', '_Hours', '_Score']) or col in ['Child_Age']:
                df[col] = pd.to_numeric(df[col], errors='coerce')

        insights_cache = {
            "total_records": int(len(df)),
            "avg_screen_time": round(float(df['Daily_Screen_Time_Hours'].mean()), 2),
            "median_screen_time": round(float(df['Daily_Screen_Time_Hours'].median()), 2),
            "avg_impact_score": round(float(df['Behavioral_Impact_Score'].mean()), 2),
            "impact_distribution": {k: int(v) for k, v in df['Impact_Level'].value_counts().to_dict().items()},
            "screen_time_distribution": {k: int(v) for k, v in df['Daily_Screen_Time'].value_counts().to_dict().items()},
            "screen_time_by_age": {str(k): round(float(v), 2) for k, v in df.groupby('Child_Age')['Daily_Screen_Time_Hours'].mean().to_dict().items()},
            "screen_time_by_area": {str(k): round(float(v), 2) for k, v in df.groupby('Area_Residence')['Daily_Screen_Time_Hours'].mean().to_dict().items()},
            "high_risk_pct": round(float(len(df[df['Impact_Level'] == 'High']) / len(df) * 100), 1),
            "low_risk_pct": round(float(len(df[df['Impact_Level'] == 'Low']) / len(df) * 100), 1),
            "moderate_risk_pct": round(float(len(df[df['Impact_Level'] == 'Moderate']) / len(df) * 100), 1),
            "gender_distribution": {k: int(v) for k, v in df['Child_Gender'].value_counts().to_dict().items()},
            "area_distribution": {k: int(v) for k, v in df['Area_Residence'].value_counts().to_dict().items()},
            "avg_impact_by_supervision": {str(k): round(float(v), 2) for k, v in df.groupby('Primary_Supervisor')['Behavioral_Impact_Score'].mean().to_dict().items()},
            "charts": [f for f in os.listdir(CHARTS_DIR) if f.endswith('.png')] if os.path.exists(CHARTS_DIR) else [],
        }
        return insights_cache
    except Exception as e:
        return {"error": str(e)}


# --- Pydantic Models ---
class PredictRequest(BaseModel):
    child_age: int = Field(..., ge=6, le=12, description="Child's age (6-12)")
    daily_screen_time: str = Field(..., description="Daily screen time category")
    gaming_frequency: str = Field(..., description="Gaming frequency")
    bedtime_usage: str = Field(..., description="Bedtime screen usage")
    content_type: str = Field(default="Mixed", description="Primary content type")
    primary_supervisor: str = Field(default="Mother", description="Primary supervisor")
    area_residence: str = Field(default="Urban", description="Area of residence")
    child_gender: str = Field(default="Male", description="Child gender")
    short_form_videos: str = Field(default="Sometimes", description="Short form video usage")
    weekend_screen_time: str = Field(default="More than weekdays", description="Weekend screen time")
    time_limit_set: str = Field(default="Yes, but not strictly", description="Time limit setting")


class PredictResponse(BaseModel):
    risk_level: str
    confidence: float
    behavioral_score: float
    recommendations: dict


# --- Endpoints ---
@app.get("/")
async def root():
    return {
        "message": "Child-Saver API",
        "version": "1.0.0",
        "endpoints": ["/predict", "/insights", "/summary", "/age-rules"],
    }


@app.post("/predict", response_model=PredictResponse)
async def predict(request: PredictRequest):
    """Predict impact level and generate recommendations."""
    if not model_data:
        raise HTTPException(status_code=503, detail="ML model not loaded")

    try:
        rf = model_data['model']
        feature_cols = model_data['feature_cols']
        le_supervisor = encoders_data['le_supervisor']
        le_bedtime = encoders_data['le_bedtime']

        # Screen time mapping
        screen_time_map = {
            'Less than 1 hour': 0.5, '1-2 hours': 1.5, '2-3 hours': 2.5,
            '3-4 hours': 3.5, 'More than 4 hours': 5.0,
        }
        screen_hours = screen_time_map.get(request.daily_screen_time, 2.5)

        # Frequency mapping
        freq_map = {
            'Never': 0, 'Rarely': 1, 'Occasionally': 2, 'Sometimes': 3,
            'Often': 4, 'Few times a week': 4, 'Very often': 5, 'Daily': 6, 'Always': 6,
        }

        # Area mapping
        area_map = {'Rural': 0, 'Semi-Urban': 1, 'Urban': 2}

        # Awareness mapping
        awareness_map = {
            'Not aware at all': 1, 'Rarely aware': 2, 'Occasionally': 3,
            'Somewhat aware': 4, 'Completely aware': 5,
        }

        # Encode supervisor
        try:
            supervisor_encoded = le_supervisor.transform([request.primary_supervisor])[0]
        except ValueError:
            supervisor_encoded = 0

        # Encode bedtime
        try:
            bedtime_encoded = le_bedtime.transform([request.bedtime_usage])[0]
        except ValueError:
            bedtime_encoded = 0

        # Build feature vector matching training columns
        feature_dict = {
            'Child_Age': request.child_age,
            'Gender_Numeric': 1 if request.child_gender == 'Male' else 0,
            'Area_Numeric': area_map.get(request.area_residence, 2),
            'Daily_Screen_Time_Hours': screen_hours,
            'Weekend_More': 1 if request.weekend_screen_time == 'More than weekdays' else 0,
            'Has_Time_Limit': 1 if 'yes' in request.time_limit_set.lower() else 0,
            'Strict_Time_Limit': 1 if 'strictly' in request.time_limit_set.lower() and 'not' not in request.time_limit_set.lower() else 0,
            'Bedtime_Usage_Numeric': freq_map.get(request.bedtime_usage, 3),
            'Frequency_Gaming_Numeric': freq_map.get(request.gaming_frequency, 3),
            'Short_Form_Videos_Numeric': freq_map.get(request.short_form_videos, 3),
            'Parental_Awareness_Numeric': 4,
            'Content_Educational': 1 if 'educational' in request.content_type.lower() else 0,
            'Content_Entertainment': 1 if 'entertainment' in request.content_type.lower() else 0,
            'Supervisor_Encoded': supervisor_encoded,
            'Bedtime_Category_Encoded': bedtime_encoded,
        }

        # Add device columns (default to 1 for Mobile phone)
        for col in feature_cols:
            if col.startswith('Device_') and col not in feature_dict:
                feature_dict[col] = 1 if 'Mobile' in col else 0

        # Create feature array in correct order
        features = []
        for col in feature_cols:
            features.append(feature_dict.get(col, 0))

        features_array = np.array([features])

        # Predict
        prediction = rf.predict(features_array)[0]
        probabilities = rf.predict_proba(features_array)[0]
        confidence = float(max(probabilities))

        # Compute behavioral score estimate
        behavioral_score = 0
        if prediction == 'High':
            behavioral_score = 4.0 + (confidence - 0.5)
        elif prediction == 'Moderate':
            behavioral_score = 3.0 + (confidence - 0.5) * 0.5
        else:
            behavioral_score = 2.0 + (confidence - 0.5) * 0.3

        behavioral_score = round(min(5.0, max(1.0, behavioral_score)), 2)

        # Get recommendations
        recs = get_recommendations(
            risk_level=prediction,
            age=request.child_age,
            screen_time_hours=screen_hours,
            gaming_freq=request.gaming_frequency,
            bedtime_usage=request.bedtime_usage,
            content_type=request.content_type,
        )

        return PredictResponse(
            risk_level=prediction,
            confidence=round(confidence, 3),
            behavioral_score=behavioral_score,
            recommendations=recs,
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")


@app.get("/insights")
async def get_insights():
    """Return EDA insights and statistics."""
    return compute_insights()


@app.get("/summary")
async def get_summary():
    """Return research findings summary."""
    return {
        "summary": research_summary,
        "sections": parse_summary_sections(research_summary),
    }


@app.get("/age-rules")
async def get_age_rules():
    """Return age-based screen time rules."""
    return get_age_based_rules()


def parse_summary_sections(text):
    """Parse research summary into structured sections."""
    sections = []
    current = None
    for line in text.split('\n'):
        stripped = line.strip()
        if stripped and stripped[0].isdigit() and '.' in stripped[:3]:
            if current:
                sections.append(current)
            current = {"title": stripped, "content": []}
        elif current and stripped and not stripped.startswith('=') and not stripped.startswith('-' * 10):
            current["content"].append(stripped)
    if current:
        sections.append(current)
    return sections


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
