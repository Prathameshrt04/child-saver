"use client";
import Link from "next/link";

const stats = [
  { label: "Children Studied", value: "213+", icon: "👶" },
  { label: "Avg Screen Time", value: "2.3h", icon: "📱" },
  { label: "High Risk Cases", value: "27%", icon: "⚠️" },
  { label: "ML Accuracy", value: "95%+", icon: "🤖" },
];

const features = [
  {
    title: "AI Risk Assessment",
    desc: "Machine learning model trained on real data to predict screen time impact on your child",
    icon: "🧠",
    href: "/analyzer",
  },
  {
    title: "Research Insights",
    desc: "Data-driven analysis of how screen time affects sleep, concentration, and behavior",
    icon: "📊",
    href: "/insights",
  },
  {
    title: "Smart Recommendations",
    desc: "Personalized screen time limits, app restrictions, and activity suggestions",
    icon: "💡",
    href: "/analyzer",
  },
  {
    title: "Parental Guide",
    desc: "Age-appropriate rules, best practices, and expert-backed guidelines",
    icon: "📖",
    href: "/guide",
  },
];

export default function HomePage() {
  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="relative overflow-hidden py-24 lg:py-32">
        <div className="absolute inset-0 bg-gradient-to-br from-indigo-900/20 via-transparent to-pink-900/20" />
        <div className="absolute top-20 left-10 w-72 h-72 bg-indigo-500/10 rounded-full blur-3xl animate-float" />
        <div className="absolute bottom-20 right-10 w-96 h-96 bg-pink-500/10 rounded-full blur-3xl animate-float delay-200" />

        <div className="relative max-w-7xl mx-auto px-6 text-center">
          <div className="animate-fade-in-up">
            <div className="inline-flex items-center gap-2 px-4 py-2 rounded-full glass text-sm text-violet-300 mb-6">
              <span className="w-2 h-2 rounded-full bg-green-400 animate-pulse" />
              AI-Powered Research Platform
            </div>
            <h1 className="text-5xl lg:text-7xl font-extrabold leading-tight mb-6">
              Protect Your Child&apos;s
              <br />
              <span className="gradient-text">Digital Wellbeing</span>
            </h1>
            <p className="text-xl text-slate-400 max-w-2xl mx-auto mb-10">
              AI-powered screen time analysis for children aged 6-12. Get personalized
              risk assessments, smart recommendations, and data-driven insights to ensure
              healthy screen habits.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Link
                href="/analyzer"
                className="px-8 py-4 rounded-xl bg-gradient-to-r from-indigo-500 to-violet-500 text-white font-semibold text-lg hover:shadow-lg hover:shadow-violet-500/25 transition-all duration-300 hover:scale-105"
              >
                Analyze Screen Time →
              </Link>
              <Link
                href="/insights"
                className="px-8 py-4 rounded-xl glass text-white font-semibold text-lg hover:bg-white/10 transition-all duration-300"
              >
                View Research
              </Link>
            </div>
          </div>
        </div>
      </section>

      {/* Stats */}
      <section className="py-16">
        <div className="max-w-7xl mx-auto px-6">
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
            {stats.map((stat, i) => (
              <div
                key={stat.label}
                className={`stat-card text-center animate-fade-in-up delay-${(i + 1) * 100}`}
              >
                <div className="text-3xl mb-2">{stat.icon}</div>
                <div className="text-3xl font-bold gradient-text">{stat.value}</div>
                <div className="text-sm text-slate-500 mt-1">{stat.label}</div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Problem Statement */}
      <section className="py-16">
        <div className="max-w-7xl mx-auto px-6">
          <div className="glass rounded-2xl p-8 lg:p-12">
            <h2 className="text-3xl font-bold mb-6 gradient-text">The Problem</h2>
            <div className="grid lg:grid-cols-2 gap-8">
              <div>
                <p className="text-slate-300 text-lg leading-relaxed mb-4">
                  Children aged 6-12 are spending an average of <strong className="text-white">2.3 hours daily</strong> on
                  screens, with some exceeding 4 hours. Our research shows that excessive screen time
                  is strongly correlated with:
                </p>
                <ul className="space-y-3">
                  {[
                    "Reduced concentration and academic performance",
                    "Sleep disturbances and irregular bedtime routines",
                    "Increased irritability and behavioral issues",
                    "Decreased social interaction and outdoor activity",
                    "Eye strain and physical discomfort",
                  ].map((item) => (
                    <li key={item} className="flex items-start gap-3">
                      <span className="text-red-400 mt-1">●</span>
                      <span className="text-slate-400">{item}</span>
                    </li>
                  ))}
                </ul>
              </div>
              <div>
                <p className="text-slate-300 text-lg leading-relaxed mb-4">
                  Our AI-powered platform analyzes real survey data from <strong className="text-white">213+ families</strong> to
                  identify risk patterns and provide personalized recommendations.
                </p>
                <div className="space-y-4 mt-6">
                  <div className="flex items-center gap-4">
                    <div className="w-16 h-2 rounded-full bg-gradient-to-r from-green-500 to-green-400" style={{ width: "35%" }} />
                    <span className="text-sm text-slate-400">35% Low Risk</span>
                  </div>
                  <div className="flex items-center gap-4">
                    <div className="w-16 h-2 rounded-full bg-gradient-to-r from-yellow-500 to-yellow-400" style={{ width: "38%" }} />
                    <span className="text-sm text-slate-400">38% Moderate Risk</span>
                  </div>
                  <div className="flex items-center gap-4">
                    <div className="w-16 h-2 rounded-full bg-gradient-to-r from-red-500 to-red-400" style={{ width: "27%" }} />
                    <span className="text-sm text-slate-400">27% High Risk</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Features */}
      <section className="py-16">
        <div className="max-w-7xl mx-auto px-6">
          <h2 className="text-3xl font-bold text-center mb-12 gradient-text">
            What We Offer
          </h2>
          <div className="grid md:grid-cols-2 gap-6">
            {features.map((feature) => (
              <Link key={feature.title} href={feature.href}>
                <div className="stat-card h-full cursor-pointer">
                  <div className="text-4xl mb-4">{feature.icon}</div>
                  <h3 className="text-xl font-semibold text-white mb-2">{feature.title}</h3>
                  <p className="text-slate-400">{feature.desc}</p>
                </div>
              </Link>
            ))}
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="py-20">
        <div className="max-w-4xl mx-auto px-6 text-center">
          <div className="glass rounded-2xl p-12 animate-pulse-glow">
            <h2 className="text-3xl font-bold mb-4">
              Ready to protect your child&apos;s
              <span className="gradient-text"> digital future</span>?
            </h2>
            <p className="text-slate-400 mb-8 text-lg">
              Get a free AI-powered screen time assessment in under 2 minutes.
            </p>
            <Link
              href="/analyzer"
              className="inline-block px-10 py-4 rounded-xl bg-gradient-to-r from-indigo-500 to-pink-500 text-white font-bold text-lg hover:shadow-lg hover:shadow-violet-500/25 transition-all duration-300 hover:scale-105"
            >
              Start Free Analysis →
            </Link>
          </div>
        </div>
      </section>
    </div>
  );
}
