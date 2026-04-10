"use client";
import { useEffect, useState } from "react";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

const chartDescriptions: Record<string, string> = {
  "screen_time_distribution": "Distribution of daily screen time among surveyed children",
  "age_vs_screen_time": "How average screen time changes with age",
  "screen_time_vs_behavior": "Impact of screen time on sleep, concentration, and irritability",
  "gaming_vs_irritability": "Correlation between gaming frequency and irritability levels",
  "short_videos_vs_attention": "How short-form video usage affects attention span",
  "residence_vs_screen_time": "Screen time patterns across Rural, Semi-Urban, and Urban areas",
  "correlation_heatmap": "Full correlation matrix of all behavioral and usage features",
  "impact_level_distribution": "Distribution of Low, Moderate, and High impact levels",
  "supervision_vs_impact": "How different supervision types affect behavioral impact",
  "confusion_matrices": "ML model performance — Random Forest vs Decision Tree",
  "feature_importance": "Top features driving the ML model predictions",
  "model_comparison": "Accuracy comparison between trained models",
};

interface Insights {
  total_records: number;
  avg_screen_time: number;
  avg_impact_score: number;
  high_risk_pct: number;
  low_risk_pct: number;
  moderate_risk_pct: number;
  screen_time_by_age: Record<string, number>;
  screen_time_by_area: Record<string, number>;
  charts: string[];
  impact_distribution: Record<string, number>;
  [key: string]: unknown;
}

export default function InsightsPage() {
  const [insights, setInsights] = useState<Insights | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch(`${API_URL}/insights`)
      .then((r) => r.json())
      .then((data) => { setInsights(data); setLoading(false); })
      .catch(() => {
        // Fallback static data
        setInsights({
          total_records: 213, avg_screen_time: 2.31, avg_impact_score: 3.30,
          high_risk_pct: 27.2, low_risk_pct: 35.2, moderate_risk_pct: 37.6,
          screen_time_by_age: { "6": 0.93, "7": 2.07, "8": 1.65, "9": 2.50, "10": 2.02, "11": 3.21, "12": 4.11 },
          screen_time_by_area: { "Rural": 0.97, "Semi-Urban": 2.18, "Urban": 2.73 },
          charts: ["screen_time_distribution.png", "age_vs_screen_time.png", "screen_time_vs_behavior.png",
            "gaming_vs_irritability.png", "short_videos_vs_attention.png", "residence_vs_screen_time.png",
            "correlation_heatmap.png", "impact_level_distribution.png", "supervision_vs_impact.png",
            "confusion_matrices.png", "feature_importance.png", "model_comparison.png"],
          impact_distribution: { "Low": 75, "Moderate": 80, "High": 58 },
        });
        setLoading(false);
      });
  }, []);

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="w-12 h-12 rounded-full border-4 border-violet-500 border-t-transparent animate-spin mx-auto mb-4" />
          <p className="text-slate-400">Loading insights...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen py-12">
      <div className="max-w-7xl mx-auto px-6">
        <div className="text-center mb-12 animate-fade-in-up">
          <h1 className="text-4xl font-bold mb-4">
            Dataset <span className="gradient-text">Insights</span>
          </h1>
          <p className="text-slate-400 text-lg max-w-2xl mx-auto">
            Interactive visualizations from our analysis of {insights?.total_records}+ children&apos;s screen time data
          </p>
        </div>

        {/* Quick Stats */}
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-12">
          {[
            { label: "Avg Screen Time", value: `${insights?.avg_screen_time}h`, color: "text-violet-400" },
            { label: "Avg Impact Score", value: `${insights?.avg_impact_score}/5`, color: "text-yellow-400" },
            { label: "High Risk", value: `${insights?.high_risk_pct}%`, color: "text-red-400" },
            { label: "Low Risk", value: `${insights?.low_risk_pct}%`, color: "text-green-400" },
          ].map((stat) => (
            <div key={stat.label} className="stat-card text-center">
              <div className={`text-2xl font-bold ${stat.color}`}>{stat.value}</div>
              <div className="text-sm text-slate-500 mt-1">{stat.label}</div>
            </div>
          ))}
        </div>

        {/* Charts Grid */}
        <div className="grid md:grid-cols-2 gap-6">
          {insights?.charts?.map((chart) => {
            const name = chart.replace('.png', '');
            return (
              <div key={chart} className="glass rounded-2xl p-4 glass-hover transition-all">
                <h3 className="text-lg font-semibold text-white mb-2 capitalize">
                  {name.replace(/_/g, ' ')}
                </h3>
                <p className="text-sm text-slate-500 mb-3">
                  {chartDescriptions[name] || "Analysis visualization"}
                </p>
                <div className="bg-white/5 rounded-xl p-2">
                  <img
                    src={`${API_URL}/charts/${chart}`}
                    alt={name}
                    className="w-full rounded-lg"
                    onError={(e) => {
                      (e.target as HTMLImageElement).style.display = 'none';
                      (e.target as HTMLImageElement).parentElement!.innerHTML = `<div class="h-48 flex items-center justify-center text-slate-500 text-sm">Chart available when backend is running</div>`;
                    }}
                  />
                </div>
              </div>
            );
          })}
        </div>

        {/* Screen Time by Age Table */}
        {insights?.screen_time_by_age && (
          <div className="glass rounded-2xl p-6 mt-8">
            <h3 className="text-xl font-semibold text-white mb-4">Screen Time by Age</h3>
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead>
                  <tr className="border-b border-white/10">
                    <th className="py-3 px-4 text-left text-slate-400 text-sm">Age</th>
                    <th className="py-3 px-4 text-left text-slate-400 text-sm">Avg Hours/Day</th>
                    <th className="py-3 px-4 text-left text-slate-400 text-sm">Visual</th>
                  </tr>
                </thead>
                <tbody>
                  {Object.entries(insights.screen_time_by_age).sort().map(([age, hours]) => (
                    <tr key={age} className="border-b border-white/5">
                      <td className="py-3 px-4 font-medium">{age} years</td>
                      <td className="py-3 px-4 text-violet-400 font-semibold">{hours}h</td>
                      <td className="py-3 px-4">
                        <div className="w-full bg-white/5 rounded-full h-3">
                          <div
                            className="h-3 rounded-full bg-gradient-to-r from-indigo-500 to-violet-500"
                            style={{ width: `${(hours / 5) * 100}%` }}
                          />
                        </div>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
