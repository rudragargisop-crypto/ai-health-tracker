
# ==========================================
# WELLNESS INSIGHTS MODULE
# ==========================================

def generate_insights(
    steps,
    sleep,
    water,
    activity
):

    insights = []

    # Sleep observations

    if sleep < 7:

        insights.append({

            "category": "Sleep",

            "message":
            "Consider maintaining a consistent "
            "sleep schedule."

        })

    elif sleep <= 9:

        insights.append({

            "category": "Sleep",

            "message":
            "Your entered sleep duration falls "
            "within a commonly recommended range "
            "for many teenagers and adults, "
            "depending on age."

        })

    else:

        insights.append({

            "category": "Sleep",

            "message":
            "Your entered sleep duration is "
            "relatively long. Sleep needs vary "
            "between individuals."

        })

    # Activity observations

    if activity < 30:

        insights.append({

            "category": "Activity",

            "message":
            "Consider suitable movement breaks "
            "during the day."

        })

    else:

        insights.append({

            "category": "Activity",

            "message":
            "Your activity entry has been "
            "successfully recorded."

        })

    # Hydration observations

    if water < 6:

        insights.append({

            "category": "Hydration",

            "message":
            "Remember to drink water regularly. "
            "Hydration needs vary with individual "
            "circumstances."

        })

    else:

        insights.append({

            "category": "Hydration",

            "message":
            "Your hydration entry has been "
            "recorded successfully."

        })

    # Steps observations

    if steps < 3000:

        insights.append({

            "category": "Movement",

            "message":
            "You may consider adding comfortable "
            "movement opportunities to your day."

        })

    else:

        insights.append({

            "category": "Movement",

            "message":
            "Your daily step entry has been "
            "recorded."

        })

    return insights


# ==========================================
# DISPLAY INSIGHTS
# ==========================================

def print_insights(insights):

    print("\nGENERAL WELLNESS INSIGHTS")

    for item in insights:

        print(
            item["category"],
            ":",
            item["message"]
        )
