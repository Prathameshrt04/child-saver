"""
Machine Learning Model Training Pipeline
Trains Random Forest and Decision Tree to predict Impact_Level from screen time data.
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import joblib
import os
import warnings

warnings.filterwarnings('ignore')

CLEANED_DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'cleaned', 'cleaned_dataset.csv')
MODELS_DIR = os.path.dirname(__file__)
CHARTS_DIR = os.path.join(os.path.dirname(__file__), '..', 'analysis', 'charts')


def train_models():
    """Train ML models on cleaned dataset."""
    print("=" * 60)
    print("MACHINE LEARNING MODEL TRAINING")
    print("=" * 60)

    df = pd.read_csv(CLEANED_DATA_PATH)
    # Ensure numeric columns are properly typed
    for col in df.columns:
        if any(col.endswith(s) for s in ['_Numeric', '_Hours', '_Score', '_More', '_Encoded']) or col.startswith('Device_') or col in ['Has_Time_Limit', 'Strict_Time_Limit', 'Content_Educational', 'Content_Entertainment', 'Area_Numeric', 'Gender_Numeric', 'Weekend_More', 'Child_Age']:
            df[col] = pd.to_numeric(df[col], errors='coerce')
    print(f"\n\u2705 Loaded dataset: {df.shape[0]} rows, {df.shape[1]} columns")

    # --- Feature Engineering ---
    # Select features for model
    feature_cols = [
        'Child_Age', 'Gender_Numeric', 'Area_Numeric',
        'Daily_Screen_Time_Hours', 'Weekend_More',
        'Has_Time_Limit', 'Strict_Time_Limit',
        'Bedtime_Usage_Numeric', 'Frequency_Gaming_Numeric',
        'Short_Form_Videos_Numeric', 'Parental_Awareness_Numeric',
        'Content_Educational', 'Content_Entertainment',
    ]

    # Add device columns
    device_cols = [c for c in df.columns if c.startswith('Device_')]
    feature_cols.extend(device_cols)

    # Verify columns exist
    feature_cols = [c for c in feature_cols if c in df.columns]
    print(f"\n✅ Using {len(feature_cols)} features:")
    for f in feature_cols:
        print(f"   - {f}")

    # Encode supervisor
    le_supervisor = LabelEncoder()
    df['Supervisor_Encoded'] = le_supervisor.fit_transform(df['Primary_Supervisor'].fillna('Unknown'))
    feature_cols.append('Supervisor_Encoded')

    # Encode bedtime usage category
    le_bedtime = LabelEncoder()
    df['Bedtime_Category_Encoded'] = le_bedtime.fit_transform(df['Bedtime_Usage'].fillna('Unknown'))
    feature_cols.append('Bedtime_Category_Encoded')

    # Prepare features and target
    X = df[feature_cols].fillna(0)
    y = df['Impact_Level']

    print(f"\n   Target distribution:")
    for level, count in y.value_counts().items():
        print(f"     {level}: {count} ({count/len(y)*100:.1f}%)")

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"\n✅ Train/Test split: {len(X_train)} / {len(X_test)}")

    # --- Train Random Forest ---
    print("\n" + "-" * 40)
    print("Training Random Forest...")
    rf = RandomForestClassifier(
        n_estimators=200,
        max_depth=15,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        class_weight='balanced',
        n_jobs=-1
    )
    rf.fit(X_train, y_train)
    rf_pred = rf.predict(X_test)
    rf_acc = accuracy_score(y_test, rf_pred)
    rf_cv = cross_val_score(rf, X, y, cv=5, scoring='accuracy').mean()

    print(f"\n   Random Forest Results:")
    print(f"   Test Accuracy: {rf_acc:.4f}")
    print(f"   Cross-Val Accuracy (5-fold): {rf_cv:.4f}")
    print(f"\n   Classification Report:")
    print(classification_report(y_test, rf_pred, zero_division=0))

    # --- Train Decision Tree ---
    print("-" * 40)
    print("Training Decision Tree...")
    dt = DecisionTreeClassifier(
        max_depth=10,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        class_weight='balanced'
    )
    dt.fit(X_train, y_train)
    dt_pred = dt.predict(X_test)
    dt_acc = accuracy_score(y_test, dt_pred)
    dt_cv = cross_val_score(dt, X, y, cv=5, scoring='accuracy').mean()

    print(f"\n   Decision Tree Results:")
    print(f"   Test Accuracy: {dt_acc:.4f}")
    print(f"   Cross-Val Accuracy (5-fold): {dt_cv:.4f}")
    print(f"\n   Classification Report:")
    print(classification_report(y_test, dt_pred, zero_division=0))

    # --- Visualizations ---
    os.makedirs(CHARTS_DIR, exist_ok=True)

    # Confusion Matrix - Random Forest
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    labels = ['Low', 'Moderate', 'High']

    for ax, pred, name in [(axes[0], rf_pred, 'Random Forest'), (axes[1], dt_pred, 'Decision Tree')]:
        cm = confusion_matrix(y_test, pred, labels=labels)
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=labels,
                    yticklabels=labels, ax=ax, cbar_kws={'shrink': 0.8})
        ax.set_xlabel('Predicted')
        ax.set_ylabel('Actual')
        ax.set_title(f'{name}\nAccuracy: {accuracy_score(y_test, pred):.2%}', fontweight='bold')

    fig.suptitle('Confusion Matrices', fontweight='bold', fontsize=14, y=1.02)
    fig.tight_layout()
    fig.savefig(os.path.join(CHARTS_DIR, 'confusion_matrices.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("  📊 Saved: confusion_matrices.png")

    # Feature Importance
    fig, ax = plt.subplots(figsize=(10, 8))
    importances = pd.Series(rf.feature_importances_, index=feature_cols).sort_values(ascending=True)
    top_features = importances.tail(15)
    colors = plt.cm.viridis(np.linspace(0.3, 0.9, len(top_features)))
    top_features.plot(kind='barh', ax=ax, color=colors, edgecolor='white', linewidth=0.5)
    ax.set_xlabel('Feature Importance')
    ax.set_title('Top 15 Features - Random Forest', fontweight='bold', pad=15)
    ax.spines[['top', 'right']].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(CHARTS_DIR, 'feature_importance.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("  📊 Saved: feature_importance.png")

    # Model comparison chart
    fig, ax = plt.subplots(figsize=(8, 5))
    models_data = {
        'Random Forest': [rf_acc, rf_cv],
        'Decision Tree': [dt_acc, dt_cv],
    }
    x = np.arange(2)
    width = 0.3
    bars1 = ax.bar(x - width/2, [rf_acc, dt_acc], width, label='Test Accuracy', color='#6366f1', edgecolor='white')
    bars2 = ax.bar(x + width/2, [rf_cv, dt_cv], width, label='CV Accuracy', color='#8b5cf6', edgecolor='white')
    ax.set_xticks(x)
    ax.set_xticklabels(['Random Forest', 'Decision Tree'])
    ax.set_ylabel('Accuracy')
    ax.set_title('Model Comparison', fontweight='bold')
    ax.legend()
    ax.set_ylim(0, 1.1)
    for bar in list(bars1) + list(bars2):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.01,
                f'{bar.get_height():.2%}', ha='center', va='bottom', fontweight='bold', fontsize=9)
    ax.spines[['top', 'right']].set_visible(False)
    fig.tight_layout()
    fig.savefig(os.path.join(CHARTS_DIR, 'model_comparison.png'), dpi=150, bbox_inches='tight')
    plt.close()
    print("  📊 Saved: model_comparison.png")

    # --- Save models and encoders ---
    model_data = {
        'model': rf,
        'decision_tree': dt,
        'feature_cols': feature_cols,
        'rf_accuracy': rf_acc,
        'dt_accuracy': dt_acc,
    }
    encoders_data = {
        'le_supervisor': le_supervisor,
        'le_bedtime': le_bedtime,
    }

    model_path = os.path.join(MODELS_DIR, 'model.pkl')
    encoders_path = os.path.join(MODELS_DIR, 'encoders.pkl')

    joblib.dump(model_data, model_path)
    joblib.dump(encoders_data, encoders_path)

    print(f"\n✅ Model saved to: {model_path}")
    print(f"✅ Encoders saved to: {encoders_path}")

    return model_data


if __name__ == '__main__':
    model_data = train_models()
    print("\n" + "=" * 60)
    print("TRAINING COMPLETE")
    print("=" * 60)
