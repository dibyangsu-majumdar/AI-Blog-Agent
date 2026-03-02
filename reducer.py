import re

def clean_content(text):
    """
    Strips triple backticks and markdown code block wrappers from the content
    to prevent Streamlit from rendering it as code.
    """
    # Remove ```markdown, ```html, or just ``` block wrappers
    text = re.sub(r"```(markdown|html|plaintext|txt)?\n", "", text)
    text = text.replace("```", "")
    return text.strip()

def combine_sections(sections_list):
    """
    Combines a list of section contents into a single markdown string.
    """
    # Clean each section before joining
    cleaned_sections = [clean_content(s) for s in sections_list]
    
    # Append all sections with proper spacing
    combined_content = "\n\n".join(cleaned_sections)
    return combined_content
