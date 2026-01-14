def detect_intent(user_message: str) -> str:
    msg = user_message.lower()
    if any(word in msg for word in [
        "sign up",
        "try",
        "subscribe",
        "start",
        "pro plan",
        "want to use",
        "want to try"
    ]):
        return "HIGH_INTENT"
    if any(word in msg for word in [
        "price",
        "pricing",
        "cost",
        "plan",
        "features"
    ]):
        return "INFO_QUERY"
    if any(word in msg for word in ["hi", "hello", "hey"]):
        return "GREETING"
    return "UNKNOWN"