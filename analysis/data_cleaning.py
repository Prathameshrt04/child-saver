"""
Data Cleaning Module for Child Screen Time Dataset
Handles encoding issues, normalization, missing values, and categorical conversion.
"""

import pandas as pd
import numpy as np
import os
import re
import warnings

warnings.filterwarnings('ignore')

# Paths
RAW_DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'raw', 'screntimedata.csv')
CLEANED_DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'cleaned', 'cleaned_dataset.csv')


def load_csv_robust(filepath):
    """Load CSV with robust handling of quoted fields containing commas."""
    import csv
    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        header = next(reader)
        rows = list(reader)
    return pd.DataFrame(rows, columns=header)


def fix_encoding(text):
    """Fix common encoding artifacts."""
    if not isinstance(text, str):
        return text
    import re
    # Remove common mojibake patterns
    text = re.sub(r'\xc3\xa2\xc2\x80\xc2\x93', '-', text)
    text = re.sub(r'\xe2\x80\x93', '-', text)
    text = re.sub(r'\xe2\x80\x94', '-', text)
    text = re.sub(r'\xe2\x80\x99', "'", text)
    text = re.sub(r'\xe2\x80\x9c', '"', text)
    text = re.sub(r'\xe2\x80\x9d', '"', text)
    # Normalize unicode dashes to ASCII
    text = text.replace('\u2013', '-')  # en-dash
    text = text.replace('\u2014', '-')  # em-dash
    text = text.replace('\u2018', "'")  # left single quote
    text = text.replace('\u2019', "'")  # right single quote
    text = text.replace('\u201c', '"')  # left double quote
    text = text.replace('\u201d', '"')  # right double quote
    text = text.replace('\u2026', '...')  # ellipsis
    text = text.replace('\xa0', ' ')  # non-breaking space
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    return text.strip()


def normalize_screen_time(val):
    """Normalize screen time values to consistent format."""
    if not isinstance(val, str):
        return val
    val = fix_encoding(val).strip()
    mapping = {
        'less than 1 hour': 'Less than 1 hour',
        '1-2 hours': '1-2 hours',
        '1–2 hours': '1-2 hours',
        '2-3 hours': '2-3 hours',
        '2–3 hours': '2-3 hours',
        '3-4 hours': '3-4 hours',
        '3–4 hours': '3-4 hours',
        'more than 4 hours': 'More than 4 hours',
    }
    return mapping.get(val.lower(), val)


def screen_time_to_numeric(val):
    """Convert screen time category to midpoint numeric value (hours)."""
    mapping = {
        'Less than 1 hour': 0.5,
        '1-2 hours': 1.5,
        '2-3 hours': 2.5,
        '3-4 hours': 3.5,
        'More than 4 hours': 5.0,
    }
    return mapping.get(val, np.nan)


def likert_to_numeric(val):
    """Convert Likert scale responses to numeric values."""
    if not isinstance(val, str):
        return val
    mapping = {
        'strongly disagree': 1,
        'disagree': 2,
        'neutral': 3,
        'agree': 4,
        'strongly agree': 5,
    }
    return mapping.get(val.strip().lower(), np.nan)


def frequency_to_numeric(val):
    """Convert frequency responses to numeric values."""
    if not isinstance(val, str):
        return val
    mapping = {
        'never': 0, 'rarely': 1, 'occasionally': 2,
        'sometimes': 3, 'often': 4, 'few times a week': 4,
        'very often': 5, 'daily': 6, 'always': 6,
    }
    return mapping.get(val.strip().lower(), np.nan)


def awareness_to_numeric(val):
    """Convert parental awareness to numeric."""
    if not isinstance(val, str):
        return val
    mapping = {
        'not aware at all': 1, 'rarely aware': 2,
        'occasionally': 3, 'few times a week': 3,
        'somewhat aware': 4, 'daily': 5,
        'completely aware': 5,
    }
    return mapping.get(val.strip().lower(), np.nan)


def clean_dataset():
    """Main cleaning pipeline."""
    print("=" * 60)
    print("CHILD SCREEN TIME DATA CLEANING")
    print("=" * 60)

    # Load data
    df = load_csv_robust(RAW_DATA_PATH)
    # Convert numeric columns that csv module reads as string
    df['Child_Age'] = pd.to_numeric(df['Child_Age'], errors='coerce')
    print(f"\n\u2705 Loaded dataset: {df.shape[0]} rows, {df.shape[1]} columns")

    # Fix encoding in all string columns
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].apply(fix_encoding)
    print("✅ Fixed encoding issues")

    # Handle missing values
    missing_before = df.isnull().sum().sum()
    for col in df.select_dtypes(include=['object']).columns:
        df[col] = df[col].fillna('Unknown')
    for col in df.select_dtypes(include=['number']).columns:
        df[col] = df[col].fillna(df[col].median())
    missing_after = df.isnull().sum().sum()
    print(f"✅ Handled missing values: {missing_before} → {missing_after}")

    # Normalize screen time columns
    df['Daily_Screen_Time'] = df['Daily_Screen_Time'].apply(normalize_screen_time)
    print("✅ Normalized screen time values")

    # Create numeric columns
    df['Daily_Screen_Time_Hours'] = df['Daily_Screen_Time'].apply(screen_time_to_numeric)

    # Convert Likert scale columns to numeric
    likert_cols = [
        'Reduced_Concentration', 'Irritable_When_Restricted',
        'Sleep_Disturbance', 'Prefers_Screens_Over_Outdoor',
        'Academic_Performance_Affected', 'Eye_Strain',
        'Social_Interaction_Reduced', 'Negative_Impact_Belief'
    ]
    for col in likert_cols:
        df[f'{col}_Numeric'] = df[col].apply(likert_to_numeric)

    # Convert frequency columns
    df['Bedtime_Usage_Numeric'] = df['Bedtime_Usage'].apply(frequency_to_numeric)
    df['Frequency_Gaming_Numeric'] = df['Frequency_Gaming'].apply(frequency_to_numeric)
    df['Short_Form_Videos_Numeric'] = df['Short_Form_Videos'].apply(frequency_to_numeric)
    df['Parental_Awareness_Numeric'] = df['Parental_Awareness'].apply(awareness_to_numeric)
    print("✅ Converted categorical to numeric")

    # Create behavioral impact score (sum of negative indicators)
    impact_cols_numeric = [f'{c}_Numeric' for c in likert_cols[:6]]  # First 6 behavioral cols
    df['Behavioral_Impact_Score'] = df[impact_cols_numeric].mean(axis=1)

    # Create Impact_Level target variable
    def classify_impact(score):
        if score <= 2.5:
            return 'Low'
        elif score <= 3.5:
            return 'Moderate'
        else:
            return 'High'

    df['Impact_Level'] = df['Behavioral_Impact_Score'].apply(classify_impact)
    print("✅ Created Impact_Level target variable")
    print(f"   Distribution: {df['Impact_Level'].value_counts().to_dict()}")

    # Create binary columns for multi-select fields
    # Devices used
    all_devices = set()
    for devices in df['Devices_Used'].dropna():
        for d in str(devices).split(','):
            all_devices.add(d.strip())
    for device in sorted(all_devices):
        safe_name = re.sub(r'[^a-zA-Z0-9]', '_', device)
        df[f'Device_{safe_name}'] = df['Devices_Used'].apply(
            lambda x: 1 if isinstance(x, str) and device.lower() in x.lower() else 0
        )
    print(f"✅ Split multi-select: {len(all_devices)} device categories")

    # Weekend screen time binary
    df['Weekend_More'] = (df['Weekend_Screen_Time'] == 'More than weekdays').astype(int)

    # Time limit binary
    df['Has_Time_Limit'] = df['Time_Limit_Set'].apply(
        lambda x: 1 if isinstance(x, str) and 'yes' in x.lower() else 0
    )
    df['Strict_Time_Limit'] = df['Time_Limit_Set'].apply(
        lambda x: 1 if isinstance(x, str) and 'strictly' in x.lower() and 'not' not in x.lower() else 0
    )

    # Content type
    df['Content_Educational'] = df['Content_Type'].apply(
        lambda x: 1 if isinstance(x, str) and 'educational' in x.lower() else 0
    )
    df['Content_Entertainment'] = df['Content_Type'].apply(
        lambda x: 1 if isinstance(x, str) and 'entertainment' in x.lower() else 0
    )

    # Area residence encoding
    area_map = {'Rural': 0, 'Semi-Urban': 1, 'Urban': 2}
    df['Area_Numeric'] = df['Area_Residence'].map(area_map)

    # Gender encoding
    df['Gender_Numeric'] = (df['Child_Gender'] == 'Male').astype(int)

    print(f"✅ Created {df.shape[1]} total columns")

    # Save cleaned dataset
    os.makedirs(os.path.dirname(CLEANED_DATA_PATH), exist_ok=True)
    df.to_csv(CLEANED_DATA_PATH, index=False)
    print(f"\n✅ Saved cleaned dataset to: {CLEANED_DATA_PATH}")
    print(f"   Shape: {df.shape}")

    return df


if __name__ == '__main__':
    df = clean_dataset()
    print("\n" + "=" * 60)
    print("CLEANING COMPLETE")
    print("=" * 60)
