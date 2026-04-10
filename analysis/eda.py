"""
Exploratory Data Analysis (EDA) Module
Generates visualizations and insights from the cleaned dataset.
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns
import os
import warnings

warnings.filterwarnings('ignore')

# Paths
CLEANED_DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'cleaned', 'cleaned_dataset.csv')
CHARTS_DIR = os.path.join(os.path.dirname(__file__), 'charts')

# Style config
sns.set_theme(style="whitegrid", palette="husl")
plt.rcParams.update({
    'figure.figsize': (10, 6),
    'font.size': 12,
    'axes.titlesize': 14,
    'axes.labelsize': 12,
})

COLORS = {
    'primary': '#6366f1',
    'secondary': '#8b5cf6',
    'accent': '#ec4899',
    'success': '#10b981',
    'warning': '#f59e0b',
    'danger': '#ef4444',
    'gradient': ['#6366f1', '#8b5cf6', '#a78bfa', '#c4b5fd', '#ddd6fe'],
    'risk': {'Low': '#10b981', 'Moderate': '#f59e0b', 'High': '#ef4444'},
}


def save_chart(fig, name):
    """Save chart as PNG."""
    os.makedirs(CHARTS_DIR, exist_ok=True)
    path = os.path.join(CHARTS_DIR, f'{name}.png')
    fig.savefig(path, dpi=150, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print(f"  📊 Saved: {name}.png")
    return path


def plot_screen_time_distribution(df):
    """Distribution of daily screen time."""
    fig, ax = plt.subplots(figsize=(10, 6))
    order = ['Less than 1 hour', '1-2 hours', '2-3 hours', '3-4 hours', 'More than 4 hours']
    counts = df['Daily_Screen_Time'].value_counts().reindex(order).fillna(0)
    bars = ax.bar(range(len(counts)), counts.values, color=COLORS['gradient'], edgecolor='white', linewidth=1.5)
    ax.set_xticks(range(len(counts)))
    ax.set_xticklabels(counts.index, rotation=15, ha='right')
    ax.set_ylabel('Number of Children')
    ax.set_title('Distribution of Daily Screen Time', fontweight='bold', pad=15)
    for bar, val in zip(bars, counts.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                str(int(val)), ha='center', va='bottom', fontweight='bold')
    ax.spines[['top', 'right']].set_visible(False)
    return save_chart(fig, 'screen_time_distribution')


def plot_age_vs_screen_time(df):
    """Age vs average screen time."""
    fig, ax = plt.subplots(figsize=(10, 6))
    age_screen = df.groupby('Child_Age')['Daily_Screen_Time_Hours'].mean()
    bars = ax.bar(age_screen.index, age_screen.values, color=COLORS['gradient'][:len(age_screen)],
                  edgecolor='white', linewidth=1.5, width=0.6)
    ax.plot(age_screen.index, age_screen.values, 'o-', color=COLORS['accent'], linewidth=2, markersize=8)
    ax.set_xlabel('Child Age')
    ax.set_ylabel('Average Daily Screen Time (hours)')
    ax.set_title('Average Screen Time by Age', fontweight='bold', pad=15)
    ax.set_xticks(age_screen.index)
    for bar, val in zip(bars, age_screen.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
                f'{val:.1f}h', ha='center', va='bottom', fontweight='bold', fontsize=10)
    ax.spines[['top', 'right']].set_visible(False)
    return save_chart(fig, 'age_vs_screen_time')


def plot_screen_time_vs_behavior(df):
    """Screen time vs behavioral impacts (grouped bar chart)."""
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))

    behaviors = [
        ('Sleep_Disturbance_Numeric', 'Sleep Disturbance', axes[0]),
        ('Reduced_Concentration_Numeric', 'Reduced Concentration', axes[1]),
        ('Irritable_When_Restricted_Numeric', 'Irritability', axes[2]),
    ]

    order = ['Less than 1 hour', '1-2 hours', '2-3 hours', '3-4 hours', 'More than 4 hours']

    for col, title, ax in behaviors:
        grouped = df.groupby('Daily_Screen_Time')[col].mean().reindex(order).fillna(0)
        colors_map = plt.cm.RdYlGn_r(np.linspace(0.2, 0.8, len(grouped)))
        bars = ax.bar(range(len(grouped)), grouped.values, color=colors_map, edgecolor='white', linewidth=1.5)
        ax.set_xticks(range(len(grouped)))
        ax.set_xticklabels(['<1h', '1-2h', '2-3h', '3-4h', '>4h'], fontsize=10)
        ax.set_ylabel('Average Score (1-5)')
        ax.set_title(title, fontweight='bold')
        ax.set_ylim(0, 5.5)
        ax.spines[['top', 'right']].set_visible(False)

    fig.suptitle('Screen Time vs Behavioral Impacts', fontweight='bold', fontsize=16, y=1.02)
    fig.tight_layout()
    return save_chart(fig, 'screen_time_vs_behavior')


def plot_gaming_vs_irritability(df):
    """Gaming frequency vs irritability."""
    fig, ax = plt.subplots(figsize=(10, 6))
    gaming_irr = df.groupby('Frequency_Gaming')['Irritable_When_Restricted_Numeric'].mean().sort_values()
    colors_map = plt.cm.YlOrRd(np.linspace(0.2, 0.8, len(gaming_irr)))
    bars = ax.barh(range(len(gaming_irr)), gaming_irr.values, color=colors_map, edgecolor='white', linewidth=1.5)
    ax.set_yticks(range(len(gaming_irr)))
    ax.set_yticklabels(gaming_irr.index)
    ax.set_xlabel('Average Irritability Score (1-5)')
    ax.set_title('Gaming Frequency vs Irritability', fontweight='bold', pad=15)
    for bar, val in zip(bars, gaming_irr.values):
        ax.text(val + 0.05, bar.get_y() + bar.get_height()/2,
                f'{val:.2f}', va='center', fontweight='bold')
    ax.spines[['top', 'right']].set_visible(False)
    return save_chart(fig, 'gaming_vs_irritability')


def plot_short_videos_vs_attention(df):
    """Short-form video usage vs concentration."""
    fig, ax = plt.subplots(figsize=(10, 6))
    vid_conc = df.groupby('Short_Form_Videos')['Reduced_Concentration_Numeric'].mean().sort_values()
    colors_map = plt.cm.PuRd(np.linspace(0.2, 0.8, len(vid_conc)))
    bars = ax.barh(range(len(vid_conc)), vid_conc.values, color=colors_map, edgecolor='white', linewidth=1.5)
    ax.set_yticks(range(len(vid_conc)))
    ax.set_yticklabels(vid_conc.index)
    ax.set_xlabel('Average Concentration Impact Score (1-5)')
    ax.set_title('Short-Form Video Usage vs Attention Issues', fontweight='bold', pad=15)
    for bar, val in zip(bars, vid_conc.values):
        ax.text(val + 0.05, bar.get_y() + bar.get_height()/2,
                f'{val:.2f}', va='center', fontweight='bold')
    ax.spines[['top', 'right']].set_visible(False)
    return save_chart(fig, 'short_videos_vs_attention')


def plot_residence_vs_screen_time(df):
    """Area of residence vs screen time."""
    fig, ax = plt.subplots(figsize=(10, 6))
    area_screen = df.groupby('Area_Residence')['Daily_Screen_Time_Hours'].agg(['mean', 'std']).reindex(['Rural', 'Semi-Urban', 'Urban'])
    colors = [COLORS['success'], COLORS['warning'], COLORS['danger']]
    bars = ax.bar(range(len(area_screen)), area_screen['mean'].values, color=colors,
                  yerr=area_screen['std'].values, capsize=5, edgecolor='white', linewidth=1.5)
    ax.set_xticks(range(len(area_screen)))
    ax.set_xticklabels(area_screen.index, fontsize=12)
    ax.set_ylabel('Average Daily Screen Time (hours)')
    ax.set_title('Screen Time by Area of Residence', fontweight='bold', pad=15)
    for bar, val in zip(bars, area_screen['mean'].values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                f'{val:.1f}h', ha='center', va='bottom', fontweight='bold', fontsize=12)
    ax.spines[['top', 'right']].set_visible(False)
    return save_chart(fig, 'residence_vs_screen_time')


def plot_correlation_heatmap(df):
    """Correlation heatmap of numeric feature columns."""
    fig, ax = plt.subplots(figsize=(14, 10))
    numeric_cols = [
        'Child_Age', 'Daily_Screen_Time_Hours', 'Bedtime_Usage_Numeric',
        'Frequency_Gaming_Numeric', 'Short_Form_Videos_Numeric',
        'Parental_Awareness_Numeric',
        'Reduced_Concentration_Numeric', 'Irritable_When_Restricted_Numeric',
        'Sleep_Disturbance_Numeric', 'Academic_Performance_Affected_Numeric',
        'Eye_Strain_Numeric', 'Social_Interaction_Reduced_Numeric',
        'Behavioral_Impact_Score'
    ]
    available_cols = [c for c in numeric_cols if c in df.columns]
    numeric_df = df[available_cols].apply(pd.to_numeric, errors='coerce')
    corr = numeric_df.corr()

    # Rename for display
    rename_map = {c: c.replace('_Numeric', '').replace('_', ' ') for c in available_cols}
    corr = corr.rename(columns=rename_map, index=rename_map)

    mask = np.triu(np.ones_like(corr, dtype=bool), k=1)
    sns.heatmap(corr, mask=mask, annot=True, fmt='.2f', cmap='RdYlBu_r',
                center=0, square=True, linewidths=0.5, ax=ax,
                cbar_kws={'shrink': 0.8, 'label': 'Correlation'},
                annot_kws={'size': 9})
    ax.set_title('Feature Correlation Heatmap', fontweight='bold', fontsize=16, pad=15)
    fig.tight_layout()
    return save_chart(fig, 'correlation_heatmap')


def plot_impact_level_distribution(df):
    """Distribution of impact levels."""
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    # Pie chart
    counts = df['Impact_Level'].value_counts().reindex(['Low', 'Moderate', 'High']).fillna(0)
    colors = [COLORS['risk']['Low'], COLORS['risk']['Moderate'], COLORS['risk']['High']]
    wedges, texts, autotexts = axes[0].pie(counts.values, labels=counts.index, autopct='%1.1f%%',
                                            colors=colors, startangle=90, textprops={'fontsize': 12})
    for autotext in autotexts:
        autotext.set_fontweight('bold')
    axes[0].set_title('Impact Level Distribution', fontweight='bold', fontsize=14)

    # By age group
    impact_age = df.groupby(['Child_Age', 'Impact_Level']).size().unstack(fill_value=0)
    impact_age = impact_age.reindex(columns=['Low', 'Moderate', 'High'], fill_value=0)
    impact_age.plot(kind='bar', stacked=True, color=colors, ax=axes[1], edgecolor='white', linewidth=0.5)
    axes[1].set_xlabel('Child Age')
    axes[1].set_ylabel('Count')
    axes[1].set_title('Impact Level by Age', fontweight='bold', fontsize=14)
    axes[1].legend(title='Impact', loc='upper left')
    axes[1].tick_params(axis='x', rotation=0)
    axes[1].spines[['top', 'right']].set_visible(False)

    fig.tight_layout()
    return save_chart(fig, 'impact_level_distribution')


def plot_supervision_impact(df):
    """Supervisor type vs impact."""
    fig, ax = plt.subplots(figsize=(10, 6))
    sup_impact = df.groupby('Primary_Supervisor')['Behavioral_Impact_Score'].mean().sort_values(ascending=True)
    colors_map = plt.cm.RdYlGn_r(np.linspace(0.15, 0.85, len(sup_impact)))
    bars = ax.barh(range(len(sup_impact)), sup_impact.values, color=colors_map, edgecolor='white', linewidth=1.5)
    ax.set_yticks(range(len(sup_impact)))
    ax.set_yticklabels(sup_impact.index)
    ax.set_xlabel('Average Behavioral Impact Score')
    ax.set_title('Supervision Type vs Behavioral Impact', fontweight='bold', pad=15)
    for bar, val in zip(bars, sup_impact.values):
        ax.text(val + 0.03, bar.get_y() + bar.get_height()/2,
                f'{val:.2f}', va='center', fontweight='bold')
    ax.spines[['top', 'right']].set_visible(False)
    return save_chart(fig, 'supervision_vs_impact')


def run_eda():
    """Run complete EDA pipeline."""
    print("=" * 60)
    print("EXPLORATORY DATA ANALYSIS")
    print("=" * 60)

    df = pd.read_csv(CLEANED_DATA_PATH)
    print(f"\n✅ Loaded cleaned dataset: {df.shape[0]} rows, {df.shape[1]} columns")
    print("\nGenerating visualizations...")

    charts = []
    charts.append(plot_screen_time_distribution(df))
    charts.append(plot_age_vs_screen_time(df))
    charts.append(plot_screen_time_vs_behavior(df))
    charts.append(plot_gaming_vs_irritability(df))
    charts.append(plot_short_videos_vs_attention(df))
    charts.append(plot_residence_vs_screen_time(df))
    charts.append(plot_correlation_heatmap(df))
    charts.append(plot_impact_level_distribution(df))
    charts.append(plot_supervision_impact(df))

    print(f"\n✅ Generated {len(charts)} charts in: {CHARTS_DIR}")

    # Compute insights for API
    insights = {
        'total_records': len(df),
        'avg_screen_time': round(df['Daily_Screen_Time_Hours'].mean(), 2),
        'avg_impact_score': round(df['Behavioral_Impact_Score'].mean(), 2),
        'impact_distribution': df['Impact_Level'].value_counts().to_dict(),
        'screen_time_by_age': df.groupby('Child_Age')['Daily_Screen_Time_Hours'].mean().round(2).to_dict(),
        'screen_time_by_area': df.groupby('Area_Residence')['Daily_Screen_Time_Hours'].mean().round(2).to_dict(),
        'high_risk_pct': round(len(df[df['Impact_Level'] == 'High']) / len(df) * 100, 1),
        'charts': [os.path.basename(c) for c in charts],
    }

    return insights


if __name__ == '__main__':
    insights = run_eda()
    print("\n" + "=" * 60)
    print("EDA COMPLETE")
    print("=" * 60)
    print(f"\nKey Insights:")
    for k, v in insights.items():
        if k != 'charts':
            print(f"  {k}: {v}")
