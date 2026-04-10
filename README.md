# 🛡️ Child-Saver: AI-Powered Screen Time Guardian

> An AI-powered research + product system that analyzes children's screen time behavior, predicts behavioral impact, and provides personalized recommendations.

## 🏗️ Architecture

```
child-saver/
├── backend/             # FastAPI Python Backend
│   ├── main.py          # API server (endpoints: /predict, /insights, /summary, /age-rules)
│   ├── requirements.txt # Python dependencies
│   └── utils/
│       └── recommender.py  # Recommendation engine
├── frontend/            # Next.js App (TypeScript + Tailwind CSS)
│   └── app/
│       ├── page.tsx          # Home page
│       ├── analyzer/page.tsx # Screen Time Analyzer (main feature)
│       ├── insights/page.tsx # Dataset Insights & Charts
│       ├── guide/page.tsx    # Parental Control Guide
│       └── research/page.tsx # Research Summary
├── data/
│   ├── raw/             # Original CSV dataset
│   └── cleaned/         # Processed dataset
├── analysis/
│   ├── data_cleaning.py    # Data cleaning pipeline
│   ├── eda.py              # EDA & chart generation
│   ├── research_summary.py # Research findings generator
│   ├── charts/             # Generated PNG charts
│   └── reports/            # Research summary text
└── models/
    ├── train_model.py   # ML training pipeline
    ├── model.pkl        # Trained Random Forest model
    └── encoders.pkl     # Label encoders
```

## 🚀 Quick Start

### 1. Install Python Dependencies

```bash
pip install pandas numpy scikit-learn matplotlib seaborn joblib fastapi uvicorn pymongo python-multipart pydantic
```

### 2. Run Data Pipeline (First Time Only)

```bash
python -X utf8 analysis/data_cleaning.py
python -X utf8 analysis/eda.py
python -X utf8 analysis/research_summary.py
python -X utf8 models/train_model.py
```

### 3. Start Backend

```bash
cd child-saver
python -X utf8 -m uvicorn backend.main:app --reload --port 8000
```

API will be available at `http://localhost:8000`

### 4. Start Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend will be available at `http://localhost:3000`

## 📊 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/predict` | Predict risk level from child data |
| GET | `/insights` | Get EDA results and statistics |
| GET | `/summary` | Get research findings |
| GET | `/age-rules` | Get age-based screen time rules |

### Example: POST /predict

```json
{
  "child_age": 9,
  "daily_screen_time": "3-4 hours",
  "gaming_frequency": "Daily",
  "bedtime_usage": "Always",
  "content_type": "Entertainment"
}
```

**Response:**
```json
{
  "risk_level": "High",
  "confidence": 0.92,
  "behavioral_score": 4.2,
  "recommendations": {
    "daily_screen_limit": "Maximum 1 hour per day",
    "gaming_limit": "30 minutes on weekdays",
    "bedtime_lock": "Screen lock at 8:30 PM",
    "app_restrictions": ["Block short-form video apps", "..."],
    "activity_suggestions": ["Outdoor play", "Reading", "..."]
  }
}
```

## 🧠 ML Model

- **Primary**: Random Forest Classifier (200 trees)
- **Baseline**: Decision Tree
- **Target**: Impact_Level (Low / Moderate / High)
- **Features**: 17+ features including age, screen time, gaming frequency, bedtime usage, supervision type
- **Validation**: 5-fold cross-validation

## 📈 Key Research Findings

- **Average screen time**: 2.3 hours/day across ages 6-12
- **27% of children** show high behavioral impact
- **Unsupervised children** score 4.5/5 on impact (vs 3.0 supervised)
- **Strong correlations**: Screen time ↔ Sleep disturbance (r=0.85)
- **Short-form videos** are the strongest predictor of reduced concentration
- **Strict time limits** reduce behavioral impact by ~40%
