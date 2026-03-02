from ai_client import generate_text
import datetime

def needs_research(topic: str) -> bool:
    """
    Intelligently determines if a topic requires real-time research using an LLM.
    """
    current_year = datetime.datetime.now().year
    
    prompt = (
        f"You are a Research Router for an AI Blog Agent. Today's year is {current_year}.\n"
        f"Topic: '{topic}'\n\n"
        "Decision Criteria:\n"
        "1. Does this topic involve recent news, trends, or specific future dates (e.g., 2025, 2026)?\n"
        "2. Is this a fast-moving field (AI, Tech, Crypto) where data from 1-2 years ago might be outdated?\n"
        "3. Does the topic require specific factual evidence beyond general common knowledge?\n\n"
        "Respond with EXACTLY one word: 'YES' if research is required, or 'NO' if general knowledge is sufficient."
    )
    
    response = generate_text(prompt).strip().upper()
    
    # Return True if LLM says YES
    return "YES" in response
