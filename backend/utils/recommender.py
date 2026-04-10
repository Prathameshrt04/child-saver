"""
Recommendation Engine
Converts ML model output into actionable parental control recommendations.
"""


def get_recommendations(risk_level, age, screen_time_hours, gaming_freq, bedtime_usage, content_type="Mixed"):
    """Generate personalized recommendations based on risk assessment."""

    recs = {
        "risk_level": risk_level,
        "summary": "",
        "daily_screen_limit": "",
        "gaming_limit": "",
        "app_restrictions": [],
        "bedtime_lock": "",
        "activity_suggestions": [],
        "content_guidelines": [],
        "monitoring_tips": [],
    }

    # --- Screen Time Limits ---
    if risk_level == "High":
        if age <= 8:
            recs["daily_screen_limit"] = "Maximum 1 hour per day"
        else:
            recs["daily_screen_limit"] = "Maximum 1.5 hours per day"
        recs["summary"] = "Your child shows HIGH risk of negative screen time impact. Immediate intervention is recommended."
    elif risk_level == "Moderate":
        if age <= 8:
            recs["daily_screen_limit"] = "Maximum 1.5 hours per day"
        else:
            recs["daily_screen_limit"] = "Maximum 2 hours per day"
        recs["summary"] = "Your child shows MODERATE risk. Some adjustments to screen habits are recommended."
    else:
        if age <= 8:
            recs["daily_screen_limit"] = "Maximum 2 hours per day"
        else:
            recs["daily_screen_limit"] = "Maximum 2.5 hours per day"
        recs["summary"] = "Your child shows LOW risk. Current screen habits are manageable, but maintain healthy limits."

    # --- Gaming Limits ---
    gaming_map = {
        "High": "30 minutes on weekdays, 1 hour on weekends",
        "Moderate": "45 minutes on weekdays, 1.5 hours on weekends",
        "Low": "1 hour on weekdays, 2 hours on weekends",
    }
    recs["gaming_limit"] = gaming_map.get(risk_level, "1 hour per day")

    # --- App Restrictions ---
    if risk_level == "High":
        recs["app_restrictions"] = [
            "Block short-form video apps (TikTok, Instagram Reels, YouTube Shorts)",
            "Restrict social media access",
            "Allow only educational gaming apps",
            "Enable parental controls on all devices",
            "Use app timers for all entertainment apps",
        ]
    elif risk_level == "Moderate":
        recs["app_restrictions"] = [
            "Set time limits on short-form video apps",
            "Monitor social media usage",
            "Limit gaming to educational or age-appropriate titles",
            "Enable content filters",
        ]
    else:
        recs["app_restrictions"] = [
            "Consider periodic monitoring of app usage",
            "Ensure content filters are enabled",
            "Review downloaded apps monthly",
        ]

    # --- Bedtime Lock ---
    bedtime_map = {
        "High": "Screen lock at 7:30 PM (ages 6-8) or 8:30 PM (ages 9-12). No devices in bedroom.",
        "Moderate": "Screen lock at 8:00 PM (ages 6-8) or 9:00 PM (ages 9-12). Devices out of bedroom 30 min before sleep.",
        "Low": "Screen lock 1 hour before bedtime. Keep devices outside bedroom.",
    }
    recs["bedtime_lock"] = bedtime_map.get(risk_level, "Screen off 1 hour before bed")

    # --- Activity Suggestions ---
    base_activities = [
        "Outdoor play (30-60 minutes daily)",
        "Reading physical books (20-30 minutes daily)",
        "Creative arts & crafts",
        "Board games with family",
        "Physical exercise or sports",
    ]

    if risk_level == "High":
        recs["activity_suggestions"] = base_activities + [
            "Structured after-school activities (music, dance, martial arts)",
            "Family outdoor time on weekends",
            "Gardening or nature exploration",
            "Join a local sports team or club",
        ]
    elif risk_level == "Moderate":
        recs["activity_suggestions"] = base_activities + [
            "Weekend outdoor activities",
            "Hobby classes (painting, music)",
        ]
    else:
        recs["activity_suggestions"] = base_activities

    # --- Content Guidelines ---
    if content_type in ["Entertainment", "Mixed"]:
        recs["content_guidelines"] = [
            "Prioritize educational content (70% educational, 30% entertainment)",
            "Use curated educational platforms (Khan Academy Kids, PBS Kids)",
            "Avoid auto-play features on streaming platforms",
            "Co-watch content with your child when possible",
            "Choose age-appropriate educational games",
        ]
    else:
        recs["content_guidelines"] = [
            "Continue prioritizing educational content",
            "Explore new educational apps and platforms",
            "Balance screen-based learning with hands-on activities",
        ]

    # --- Monitoring Tips ---
    recs["monitoring_tips"] = [
        "Set clear and consistent screen time rules",
        "Use screen time tracking apps for transparency",
        "Have regular conversations about online safety",
        "Model healthy screen habits yourself",
        f"Review screen time reports weekly",
    ]

    if risk_level == "High":
        recs["monitoring_tips"].extend([
            "Consider a digital detox weekend monthly",
            "Create a family media agreement",
            "Seek professional help if behavioral issues persist",
        ])

    return recs


def get_age_based_rules():
    """Return age-appropriate screen time guidelines."""
    return {
        "6-7": {
            "max_daily": "1-1.5 hours",
            "content": "Primarily educational (phonics, math games, educational videos)",
            "devices": "Shared family tablet or TV only",
            "social_media": "Not recommended",
            "gaming": "Educational games only, max 30 min",
            "bedtime": "No screens after 7:30 PM",
            "supervision": "Always co-view or co-play",
        },
        "8-9": {
            "max_daily": "1.5-2 hours",
            "content": "Mix of educational and age-appropriate entertainment",
            "devices": "Shared devices with parental controls",
            "social_media": "Not recommended",
            "gaming": "Age-appropriate games, max 45 min",
            "bedtime": "No screens after 8:00 PM",
            "supervision": "Regular check-ins, co-view when possible",
        },
        "10-12": {
            "max_daily": "2-2.5 hours",
            "content": "Educational, creative, and controlled entertainment",
            "devices": "Personal device with strict parental controls",
            "social_media": "Limited access with monitoring (age 12+)",
            "gaming": "Age-rated games, max 1 hour",
            "bedtime": "No screens after 9:00 PM",
            "supervision": "Open dialogue, periodic monitoring, trust-building",
        },
    }
