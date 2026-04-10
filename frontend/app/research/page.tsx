"use client";
import { useEffect, useState } from "react";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

interface SummarySection {
  title: string;
  content: string[];
}

const keyFindings = [
  { stat: "2.3h", label: "Average daily screen time", detail: "Children spend an average of 2.3 hours daily on screens", icon: "📱" },
  { stat: "27%", label: "High risk", detail: "27% of children show high behavioral impact from screen usage", icon: "🔴" },
  { stat: "4.1h", label: "Age 12 avg", detail: "12-year-olds have the highest average screen time at 4.1 hours", icon: "📈" },
  { stat: "0.9h", label: "Rural avg", detail: "Rural children average only 0.9 hours — 3x less than urban", icon: "🌳" },
  { stat: "4.5/5", label: "Unsupervised impact", detail: "Children without supervision score 4.5/5 on behavioral impact", icon: "⚠️" },
  { stat: "r=0.85", label: "Screen→Sleep", detail: "Strong correlation between screen time and sleep disturbance", icon: "😴" },
];

const conclusions = [
  "Screen time increases proportionally with age, peaking in pre-teens (11-12 years)",
  "Urban children have significantly higher screen time than rural counterparts",
  "Short-form video consumption is the strongest predictor of reduced concentration",
  "Parental supervision has the most significant protective effect against negative outcomes",
  "Strict and consistent time limits correlate with lower behavioral impact scores",
  "Gaming frequency strongly correlates with irritability when screen time is restricted",
  "Bedtime screen usage is the primary driver of sleep disturbance",
  "Educational content users show measurably lower negative behavioral indicators",
];

export default function ResearchPage() {
  const [summary, setSummary] = useState<{ summary: string; sections: SummarySection[] } | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch(`${API_URL}/summary`)
      .then((r) => r.json())
      .then((data) => { setSummary(data); setLoading(false); })
      .catch(() => setLoading(false));
  }, []);

  return (
    <div className="min-h-screen py-12">
      <div className="max-w-7xl mx-auto px-6">
        <div className="text-center mb-12 animate-fade-in-up">
          <h1 className="text-4xl font-bold mb-4">
            Research <span className="gradient-text">Summary</span>
          </h1>
          <p className="text-slate-400 text-lg max-w-2xl mx-auto">
            Key findings from our analysis of 213+ children&apos;s screen time data
          </p>
        </div>

        {/* Key Findings Grid */}
        <div className="grid md:grid-cols-3 gap-4 mb-12">
          {keyFindings.map((f, i) => (
            <div key={i} className="stat-card">
              <div className="flex items-start justify-between mb-3">
                <div className="text-3xl">{f.icon}</div>
                <div className="text-right">
                  <div className="text-2xl font-bold gradient-text">{f.stat}</div>
                  <div className="text-xs text-slate-500">{f.label}</div>
                </div>
              </div>
              <p className="text-sm text-slate-400">{f.detail}</p>
            </div>
          ))}
        </div>

        {/* Correlation Highlights */}
        <div className="glass rounded-2xl p-6 lg:p-8 mb-8">
          <h2 className="text-2xl font-bold mb-6 flex items-center gap-2">🔗 Key Correlations</h2>
          <div className="space-y-4">
            {[
              { from: "Screen Time", to: "Sleep Disturbance", strength: 85, label: "Strong positive" },
              { from: "Screen Time", to: "Reduced Concentration", strength: 82, label: "Strong positive" },
              { from: "Gaming Frequency", to: "Irritability", strength: 78, label: "Strong positive" },
              { from: "Short Videos", to: "Attention Issues", strength: 75, label: "Strong positive" },
              { from: "Parental Supervision", to: "Impact Score", strength: 70, label: "Strong negative (protective)" },
              { from: "Time Limits", to: "Behavioral Impact", strength: 65, label: "Moderate negative (protective)" },
            ].map((c, i) => (
              <div key={i} className="flex items-center gap-4">
                <div className="min-w-[140px] text-right text-sm text-slate-400">{c.from}</div>
                <div className="flex-1">
                  <div className="relative h-6 bg-white/5 rounded-full overflow-hidden">
                    <div
                      className={`absolute inset-y-0 left-0 rounded-full ${
                        c.label.includes("negative") ? "bg-gradient-to-r from-green-600 to-green-400" : "bg-gradient-to-r from-red-600 to-red-400"
                      }`}
                      style={{ width: `${c.strength}%` }}
                    />
                    <span className="absolute inset-0 flex items-center justify-center text-xs font-medium text-white">
                      {c.label}
                    </span>
                  </div>
                </div>
                <div className="min-w-[140px] text-sm text-slate-400">{c.to}</div>
              </div>
            ))}
          </div>
        </div>

        {/* Key Charts from EDA */}
        <div className="grid md:grid-cols-2 gap-6 mb-8">
          {["screen_time_vs_behavior", "impact_level_distribution", "feature_importance", "correlation_heatmap"].map((chart) => (
            <div key={chart} className="glass rounded-2xl p-4 glass-hover transition-all">
              <h3 className="text-lg font-semibold text-white mb-2 capitalize">{chart.replace(/_/g, ' ')}</h3>
              <div className="bg-white/5 rounded-xl p-2">
                <img
                  src={`${API_URL}/charts/${chart}.png`}
                  alt={chart}
                  className="w-full rounded-lg"
                  onError={(e) => {
                    (e.target as HTMLImageElement).style.display = 'none';
                    (e.target as HTMLImageElement).parentElement!.innerHTML = `<div class="h-48 flex items-center justify-center text-slate-500 text-sm">Chart available when backend is running</div>`;
                  }}
                />
              </div>
            </div>
          ))}
        </div>

        {/* Conclusions */}
        <div className="glass rounded-2xl p-6 lg:p-8 mb-8">
          <h2 className="text-2xl font-bold mb-6 flex items-center gap-2">📋 Conclusions</h2>
          <div className="grid md:grid-cols-2 gap-3">
            {conclusions.map((c, i) => (
              <div key={i} className="flex items-start gap-3 p-3 rounded-lg bg-white/5">
                <span className="flex-shrink-0 w-6 h-6 rounded-full bg-gradient-to-r from-indigo-500 to-violet-500 flex items-center justify-center text-xs font-bold">
                  {i + 1}
                </span>
                <span className="text-sm text-slate-300">{c}</span>
              </div>
            ))}
          </div>
        </div>

        {/* Full Summary (from API) */}
        {summary?.sections && summary.sections.length > 0 && (
          <div className="glass rounded-2xl p-6 lg:p-8">
            <h2 className="text-2xl font-bold mb-6 flex items-center gap-2">📄 Full Research Report</h2>
            <div className="space-y-6">
              {summary.sections.map((section, i) => (
                <div key={i}>
                  <h3 className="text-lg font-semibold text-violet-400 mb-2">{section.title}</h3>
                  <div className="space-y-1">
                    {section.content.map((line, j) => (
                      <p key={j} className="text-sm text-slate-400 pl-4">{line}</p>
                    ))}
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
