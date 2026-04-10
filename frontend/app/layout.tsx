import type { Metadata } from "next";
import "./globals.css";
import Navbar from "@/components/Navbar";

export const metadata: Metadata = {
  title: "Child-Saver | AI-Powered Screen Time Guardian",
  description: "Protect your child's digital wellbeing with AI-powered screen time analysis, risk assessment, and personalized recommendations.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <head>
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet" />
      </head>
      <body className="antialiased min-h-screen">
        <Navbar />
        <main className="pt-16">
          {children}
        </main>
        <footer className="glass border-t border-white/5 mt-20 py-8">
          <div className="max-w-7xl mx-auto px-6 text-center text-sm text-slate-500">
            <p className="gradient-text font-semibold text-lg mb-2">Child-Saver</p>
            <p>AI-Powered Screen Time Research & Control Platform</p>
            <p className="mt-1">&copy; 2026 Child-Saver. Protecting digital childhoods.</p>
          </div>
        </footer>
      </body>
    </html>
  );
}
