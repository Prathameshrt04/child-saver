"use client";
import { useEffect, useState } from "react";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

interface AgeRules {
  [key: string]: {
    max_daily: string;
    content: string;
    devices: string;
    social_media: string;
    gaming: string;
    bedtime: string;
    supervision: string;
  };
}

const bestPractices = [
  { icon: "🕐", title: "Set Consistent Time Limits", desc: "Create a daily schedule with clear screen windows. Use timers and stick to them, even on weekends." },
  { icon: "👀", title: "Co-View & Co-Play", desc: "Watch content together when possible. Discuss what they watch and play to build critical thinking." },
  { icon: "📱", title: "No Devices in Bedrooms", desc: "Keep all screens out of bedrooms. Charge devices in a common area overnight." },
  { icon: "🍽️", title: "Screen-Free Zones & Times", desc: "No screens during meals, homework time, and 1 hour before bed." },
  { icon: "🏃", title: "Prioritize Physical Activity", desc: "Ensure at least 60 minutes of physical activity daily before any screen time." },
  { icon: "📚", title: "Educational First", desc: "If screens are used, prioritize educational content. Limit passive consumption like short videos." },
  { icon: "🔒", title: "Use Parental Controls", desc: "Enable built-in parental controls on all devices. Use family-link apps for monitoring." },
  { icon: "💬", title: "Open Communication", desc: "Talk about online safety, cyberbullying, and responsible digital citizenship regularly." },
];

const educationalApps = [
  { name: "Khan Academy Kids", age: "6-8", type: "Learning", color: "bg-green-500/10 text-green-400 border-green-500/20" },
  { name: "PBS Kids Games", age: "6-9", type: "Educational Games", color: "bg-blue-500/10 text-blue-400 border-blue-500/20" },
  { name: "Duolingo", age: "8-12", type: "Language", color: "bg-emerald-500/10 text-emerald-400 border-emerald-500/20" },
  { name: "National Geographic Kids", age: "8-12", type: "Science", color: "bg-yellow-500/10 text-yellow-400 border-yellow-500/20" },
  { name: "Scratch", age: "8-12", type: "Coding", color: "bg-violet-500/10 text-violet-400 border-violet-500/20" },
  { name: "Epic! Reading", age: "6-12", type: "Reading", color: "bg-pink-500/10 text-pink-400 border-pink-500/20" },
];

const harmfulContent = [
  "Unfiltered social media (Instagram, TikTok, Snapchat)",
  "Short-form video feeds with autoplay (YouTube Shorts, Reels)",
  "Online multiplayer games with chat features",
  "Apps with in-app purchases targeting children",
  "Violent or age-inappropriate gaming content",
  "Unmonitored YouTube browsing",
];

export default function GuidePage() {
  const [ageRules, setAgeRules] = useState<AgeRules | null>(null);
  const [activeAge, setActiveAge] = useState("6-7");

  useEffect(() => {
    fetch(`${API_URL}/age-rules`)
      .then((r) => r.json())
      .then(setAgeRules)
      .catch(() => {
        setAgeRules({
          "6-7": { max_daily: "1-1.5 hours", content: "Educational content", devices: "Shared family tablet/TV", social_media: "Not recommended", gaming: "Educational only, 30 min", bedtime: "No screens after 7:30 PM", supervision: "Always co-view" },
          "8-9": { max_daily: "1.5-2 hours", content: "Mix educational/entertainment", devices: "Shared with parental controls", social_media: "Not recommended", gaming: "Age-appropriate, 45 min", bedtime: "No screens after 8:00 PM", supervision: "Regular check-ins" },
          "10-12": { max_daily: "2-2.5 hours", content: "Educational, creative, controlled", devices: "Personal with strict controls", social_media: "Limited (12+) with monitoring", gaming: "Age-rated, 1 hour", bedtime: "No screens after 9:00 PM", supervision: "Open dialogue, periodic monitoring" },
        });
      });
  }, []);

  return (
    <div className="min-h-screen py-12">
      <div className="max-w-7xl mx-auto px-6">
        <div className="text-center mb-12 animate-fade-in-up">
          <h1 className="text-4xl font-bold mb-4">
            Parental Control <span className="gradient-text">Guide</span>
          </h1>
          <p className="text-slate-400 text-lg max-w-2xl mx-auto">
            Evidence-based guidelines for healthy screen habits at every age
          </p>
        </div>

        {/* Age-Based Rules */}
        <div className="glass rounded-2xl p-6 lg:p-8 mb-8">
          <h2 className="text-2xl font-bold mb-6 flex items-center gap-2">📏 Age-Based Screen Time Rules</h2>
          <div className="flex gap-2 mb-6">
            {["6-7", "8-9", "10-12"].map((age) => (
              <button
                key={age}
                onClick={() => setActiveAge(age)}
                className={`px-6 py-3 rounded-xl font-medium transition-all ${
                  activeAge === age
                    ? "bg-gradient-to-r from-indigo-500 to-violet-500 text-white"
                    : "glass text-slate-400 hover:text-white"
                }`}
              >
                Ages {age}
              </button>
            ))}
          </div>
          {ageRules && ageRules[activeAge] && (
            <div className="grid md:grid-cols-2 gap-4 animate-fade-in-up">
              {Object.entries(ageRules[activeAge]).map(([key, value]) => (
                <div key={key} className="stat-card">
                  <div className="text-sm text-slate-500 capitalize mb-1">{key.replace(/_/g, ' ')}</div>
                  <div className="text-white font-medium">{value}</div>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Best Practices */}
        <div className="glass rounded-2xl p-6 lg:p-8 mb-8">
          <h2 className="text-2xl font-bold mb-6 flex items-center gap-2">✅ Best Practices</h2>
          <div className="grid md:grid-cols-2 gap-4">
            {bestPractices.map((p) => (
              <div key={p.title} className="stat-card flex gap-4">
                <div className="text-3xl">{p.icon}</div>
                <div>
                  <h3 className="font-semibold text-white mb-1">{p.title}</h3>
                  <p className="text-sm text-slate-400">{p.desc}</p>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Educational vs Harmful */}
        <div className="grid md:grid-cols-2 gap-6">
          <div className="glass rounded-2xl p-6">
            <h2 className="text-xl font-bold mb-4 flex items-center gap-2">
              <span className="text-green-400">✅</span> Recommended Educational Content
            </h2>
            <div className="space-y-3">
              {educationalApps.map((app) => (
                <div key={app.name} className="flex items-center justify-between p-3 rounded-lg bg-white/5">
                  <div>
                    <div className="font-medium text-white">{app.name}</div>
                    <div className="text-xs text-slate-500">Ages {app.age}</div>
                  </div>
                  <span className={`px-3 py-1 rounded-full text-xs border ${app.color}`}>{app.type}</span>
                </div>
              ))}
            </div>
          </div>
          <div className="glass rounded-2xl p-6">
            <h2 className="text-xl font-bold mb-4 flex items-center gap-2">
              <span className="text-red-400">⚠️</span> Content to Restrict or Monitor
            </h2>
            <div className="space-y-3">
              {harmfulContent.map((item, i) => (
                <div key={i} className="flex items-start gap-3 p-3 rounded-lg bg-red-500/5 border border-red-500/10">
                  <span className="text-red-400 mt-0.5">✕</span>
                  <span className="text-slate-300 text-sm">{item}</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
