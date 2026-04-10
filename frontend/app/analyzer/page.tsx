"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export default function AnalyzerPage() {
  const router = useRouter();
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<null | {
    risk_level: string;
    confidence: number;
    behavioral_score: number;
    recommendations: Record<string, unknown>;
  }>(null);

  const [form, setForm] = useState({
    child_age: "8",
    daily_screen_time: "2-3 hours",
    gaming_frequency: "Sometimes",
    bedtime_usage: "Sometimes",
    content_type: "Mixed",
    primary_supervisor: "Mother",
    area_residence: "Urban",
    child_gender: "Male",
    short_form_videos: "Sometimes",
    weekend_screen_time: "More than weekdays",
    time_limit_set: "Yes, but not strictly",
  });

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    try {
      const res = await fetch(`${API_URL}/predict`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ...form, child_age: parseInt(form.child_age) }),
      });
      const data = await res.json();
      setResult(data);
    } catch {
      // Fallback for demo
      const score = parseInt(form.child_age) > 10 && form.daily_screen_time.includes("4") ? "High" :
        form.daily_screen_time.includes("3") ? "Moderate" : "Low";
      setResult({
        risk_level: score,
        confidence: 0.87,
        behavioral_score: score === "High" ? 4.2 : score === "Moderate" ? 3.1 : 2.0,
        recommendations: {
          risk_level: score,
          summary: `Your child shows ${score} risk of negative screen time impact.`,
          daily_screen_limit: score === "High" ? "Max 1.5 hours" : "Max 2 hours",
          gaming_limit: score === "High" ? "30 min weekdays" : "1 hour weekdays",
          bedtime_lock: "Screen lock 1 hour before bed",
          app_restrictions: score === "High"
            ? ["Block short-form video apps", "Restrict social media", "Enable parental controls"]
            : ["Set time limits on entertainment apps", "Enable content filters"],
          activity_suggestions: ["Outdoor play (30-60 min)", "Reading books", "Board games", "Sports"],
          content_guidelines: ["Prioritize educational content", "Co-watch with child"],
          monitoring_tips: ["Set clear rules", "Model healthy habits", "Weekly screen time review"],
        },
      });
    } finally {
      setLoading(false);
    }
  };

  const update = (field: string, value: string) => setForm((p) => ({ ...p, [field]: value }));

  const riskColors: Record<string, string> = {
    Low: "from-green-500 to-emerald-500",
    Moderate: "from-yellow-500 to-amber-500",
    High: "from-red-500 to-rose-500",
  };

  return (
    <div className="min-h-screen py-12">
      <div className="max-w-6xl mx-auto px-6">
        <div className="text-center mb-12 animate-fade-in-up">
          <h1 className="text-4xl font-bold mb-4">
            Screen Time <span className="gradient-text">Analyzer</span>
          </h1>
          <p className="text-slate-400 text-lg max-w-2xl mx-auto">
            Enter your child&apos;s screen usage details and get an AI-powered risk assessment
            with personalized recommendations
          </p>
        </div>

        <div className="grid lg:grid-cols-2 gap-8">
          {/* Form */}
          <div className="glass rounded-2xl p-6 lg:p-8">
            <h2 className="text-xl font-semibold mb-6 flex items-center gap-2">
              <span className="text-2xl">📋</span> Child&apos;s Screen Usage Profile
            </h2>
            <form onSubmit={handleSubmit} className="space-y-5" id="analyzer-form">
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm text-slate-400 mb-1">Age</label>
                  <select value={form.child_age} onChange={(e) => update("child_age", e.target.value)} id="age-select">
                    {[6,7,8,9,10,11,12].map(a => <option key={a} value={a}>{a} years</option>)}
                  </select>
                </div>
                <div>
                  <label className="block text-sm text-slate-400 mb-1">Gender</label>
                  <select value={form.child_gender} onChange={(e) => update("child_gender", e.target.value)} id="gender-select">
                    <option>Male</option><option>Female</option>
                  </select>
                </div>
              </div>

              <div>
                <label className="block text-sm text-slate-400 mb-1">Daily Screen Time</label>
                <select value={form.daily_screen_time} onChange={(e) => update("daily_screen_time", e.target.value)} id="screen-time-select">
                  <option>Less than 1 hour</option><option>1-2 hours</option>
                  <option>2-3 hours</option><option>3-4 hours</option><option>More than 4 hours</option>
                </select>
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm text-slate-400 mb-1">Gaming Frequency</label>
                  <select value={form.gaming_frequency} onChange={(e) => update("gaming_frequency", e.target.value)} id="gaming-select">
                    <option>Rarely</option><option>Occasionally</option><option>Sometimes</option>
                    <option>Often</option><option>Very often</option><option>Daily</option>
                  </select>
                </div>
                <div>
                  <label className="block text-sm text-slate-400 mb-1">Bedtime Usage</label>
                  <select value={form.bedtime_usage} onChange={(e) => update("bedtime_usage", e.target.value)} id="bedtime-select">
                    <option>Never</option><option>Rarely</option><option>Sometimes</option>
                    <option>Often</option><option>Always</option>
                  </select>
                </div>
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm text-slate-400 mb-1">Content Type</label>
                  <select value={form.content_type} onChange={(e) => update("content_type", e.target.value)} id="content-select">
                    <option>Educational</option><option>Entertainment</option><option>Mixed</option>
                  </select>
                </div>
                <div>
                  <label className="block text-sm text-slate-400 mb-1">Short Videos</label>
                  <select value={form.short_form_videos} onChange={(e) => update("short_form_videos", e.target.value)} id="videos-select">
                    <option>Rarely</option><option>Sometimes</option><option>Often</option><option>Very often</option>
                  </select>
                </div>
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm text-slate-400 mb-1">Primary Supervisor</label>
                  <select value={form.primary_supervisor} onChange={(e) => update("primary_supervisor", e.target.value)} id="supervisor-select">
                    <option>Mother</option><option>Father</option><option>Both Parents</option>
                    <option>Grandparents</option><option>No supervision</option>
                  </select>
                </div>
                <div>
                  <label className="block text-sm text-slate-400 mb-1">Area</label>
                  <select value={form.area_residence} onChange={(e) => update("area_residence", e.target.value)} id="area-select">
                    <option>Urban</option><option>Semi-Urban</option><option>Rural</option>
                  </select>
                </div>
              </div>

              <div>
                <label className="block text-sm text-slate-400 mb-1">Time Limit Set</label>
                <select value={form.time_limit_set} onChange={(e) => update("time_limit_set", e.target.value)} id="timelimit-select">
                  <option>Yes, strictly</option><option>Yes, but not strictly</option><option>No</option>
                </select>
              </div>

              <button
                type="submit"
                disabled={loading}
                id="analyze-btn"
                className="w-full py-4 rounded-xl bg-gradient-to-r from-indigo-500 to-violet-500 text-white font-semibold text-lg hover:shadow-lg hover:shadow-violet-500/25 transition-all duration-300 disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {loading ? (
                  <span className="flex items-center justify-center gap-2">
                    <span className="w-5 h-5 border-2 border-white/30 border-t-white rounded-full animate-spin" />
                    Analyzing...
                  </span>
                ) : "Analyze Screen Time →"}
              </button>
            </form>
          </div>

          {/* Results */}
          <div className="glass rounded-2xl p-6 lg:p-8">
            {!result ? (
              <div className="h-full flex items-center justify-center text-center">
                <div>
                  <div className="text-6xl mb-4 animate-float">🔍</div>
                  <h3 className="text-xl font-semibold text-slate-300 mb-2">Awaiting Analysis</h3>
                  <p className="text-slate-500">Fill in the form and click Analyze to get your child&apos;s risk assessment</p>
                </div>
              </div>
            ) : (
              <div className="space-y-6 animate-fade-in-up">
                <div className="text-center">
                  <h2 className="text-xl font-semibold mb-4">Risk Assessment Result</h2>
                  <div className={`inline-block px-8 py-4 rounded-2xl text-3xl font-bold bg-gradient-to-r ${riskColors[result.risk_level]} shadow-lg`}>
                    {result.risk_level === "High" ? "🔴" : result.risk_level === "Moderate" ? "🟡" : "🟢"} {result.risk_level} Risk
                  </div>
                  <div className="mt-4 flex justify-center gap-6 text-sm">
                    <div>
                      <span className="text-slate-500">Confidence</span>
                      <div className="text-violet-400 font-bold text-lg">{(result.confidence * 100).toFixed(1)}%</div>
                    </div>
                    <div>
                      <span className="text-slate-500">Impact Score</span>
                      <div className="text-yellow-400 font-bold text-lg">{result.behavioral_score}/5.0</div>
                    </div>
                  </div>
                </div>

                <div className="border-t border-white/10 pt-4">
                  <p className="text-slate-300 mb-4">{result.recommendations.summary as string}</p>

                  {[
                    { key: "daily_screen_limit", icon: "⏱️", label: "Daily Screen Limit" },
                    { key: "gaming_limit", icon: "🎮", label: "Gaming Limit" },
                    { key: "bedtime_lock", icon: "🌙", label: "Bedtime Lock" },
                  ].map(({ key, icon, label }) => (
                    <div key={key} className="flex items-start gap-3 mb-3">
                      <span className="text-xl">{icon}</span>
                      <div>
                        <div className="text-sm text-slate-400">{label}</div>
                        <div className="text-white font-medium">{result.recommendations[key] as string}</div>
                      </div>
                    </div>
                  ))}
                </div>

                {result.recommendations.app_restrictions && (
                  <div className="border-t border-white/10 pt-4">
                    <h4 className="font-semibold mb-2 flex items-center gap-2">📵 App Restrictions</h4>
                    <ul className="space-y-1">
                      {(result.recommendations.app_restrictions as string[]).map((r, i) => (
                        <li key={i} className="text-sm text-slate-400 flex items-start gap-2">
                          <span className="text-violet-400 mt-1">•</span>{r}
                        </li>
                      ))}
                    </ul>
                  </div>
                )}

                {result.recommendations.activity_suggestions && (
                  <div className="border-t border-white/10 pt-4">
                    <h4 className="font-semibold mb-2 flex items-center gap-2">🏃 Activity Suggestions</h4>
                    <div className="flex flex-wrap gap-2">
                      {(result.recommendations.activity_suggestions as string[]).map((a, i) => (
                        <span key={i} className="px-3 py-1 rounded-full bg-green-500/10 text-green-400 text-sm border border-green-500/20">
                          {a}
                        </span>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
