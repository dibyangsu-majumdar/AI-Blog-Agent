from ai_client import generate_text

def write_section(section_title, topic, tone, research, word_limit=300):
    """
    Writes a detailed section for the blog post.
    """
    prompt = (
        f"Write a {tone.lower()} blog section about '{section_title}' for a post about '{topic}'.\n\n"
        f"Research context (if available): {research}\n\n"
        "Requirements:\n"
        f"1. Length: Approximately {word_limit} words.\n"
        "2. Include EXACTLY one image marker in the format: {{IMAGE: A high-quality, professional illustration or diagram. If there is text in the image, strictly specify it in English using quotes. Example: A modern chart with the text 'Market Growth' in clean, bold sans-serif letters.}}\n"
        "3. Focus specifically on this section's topic and maintain consistency with the tone.\n"
        "4. DO NOT include the section heading or title in your response, just the body content.\n"
        "5. IMPORTANT: Do NOT wrap your response in markdown code blocks (e.g., ```markdown) or use triple backticks anywhere."
    )
    
    section_content = generate_text(prompt)
    return section_content
