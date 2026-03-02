import os
import requests


def generate_text(prompt: str) -> str:
    """
    Sends a prompt to the Groq Cloud API using llama-3.3-70b-versatile.
    Reads the API key from the GROQ_API_KEY environment variable.
    """
    api_url = "https://api.groq.com/openai/v1/chat/completions"
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return "Error: GROQ_API_KEY environment variable is not set."

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {
                "role": "system",
                "content": "You are a professional blog writer. Generate high-quality, structured blog posts."
            },
            {
                "role": "user", 
                "content": prompt
            }
        ],
        "temperature": 0.7,
        "max_tokens": 1024
    }

    try:
        response = requests.post(api_url, headers=headers, json=payload)
        response.raise_for_status()
        result = response.json()

        if "choices" in result and len(result["choices"]) > 0:
            return result["choices"][0]["message"]["content"]
        return str(result)

    except requests.exceptions.RequestException as e:
        error_msg = f"Error during API call: {e}"
        if hasattr(e, 'response') and e.response is not None:
            try:
                error_details = e.response.json()
                error_msg += f" | Details: {error_details}"
            except:
                error_msg += f" | Raw Response: {e.response.text}"
        return error_msg
