
def health_bot_reply(user_message):
    """
    Simple health assistant chatbot.
    Provides general health information, not medical diagnosis.
    """

    message = user_message.lower()

    if any(word in message for word in ["hello", "hi", "hey"]):
        return "Hello! Welcome to your AI Health Tracker. How can I help you today?"

    elif "water" in message or "hydration" in message:
        return "Staying hydrated is important. Drink water regularly throughout the day."

    elif "sleep" in message:
        return "Getting enough sleep supports your overall health and wellbeing."

    elif "exercise" in message or "fitness" in message:
        return "Regular, age-appropriate physical activity can support your health."

    elif "food" in message or "diet" in message or "nutrition" in message:
        return "Try to eat a balanced variety of fruits, vegetables, grains and protein-rich foods."

    elif "stress" in message:
        return "Taking breaks, getting enough rest and talking to someone you trust may help with stress."

    elif "fever" in message or "pain" in message:
        return "I cannot diagnose symptoms. Please tell a parent or trusted adult and consult a healthcare professional."

    else:
        return "I am your AI Health Assistant. Ask me about sleep, hydration, exercise or general wellness."
