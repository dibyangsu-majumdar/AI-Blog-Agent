from ai_client import generate_text

def create_plan(topic, audience, tone):
    """
    Generates a structured blog plan including title, sections, and bullet points.
    """
    prompt = (
        f"Create a detailed blog plan for a {tone.lower()} blog post about '{topic}' "
        f"specifically for {audience}.\n\n"
        "Please return the plan in the following structure:\n"
        "1. Blog Title\n"
        "2. 5 Section Headings\n"
        "3. 3 Bullet points of key ideas under each section\n\n"
        "Format the output clearly using Markdown."
    )
    
    plan = generate_text(prompt)
    return plan
