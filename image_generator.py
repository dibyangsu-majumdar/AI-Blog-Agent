import re
import base64
from hf_client import generate_image

def get_base64_image(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

def process_images(blog_content):
    """
    Detects {{IMAGE: description}} patterns and replaces them with base64 encoded images.
    Returns the updated markdown content and a list of generated image paths.
    """
    pattern = r"\{\{IMAGE:\s*(.*?)\}\}"
    markers = re.findall(pattern, blog_content)
    
    generated_images = []
    
    for description in markers:
        # Generate the image
        img_path = generate_image(description)
        
        if img_path.startswith("Error"):
            blog_content = blog_content.replace(f"{{{{IMAGE: {description}}}}}", f"*(Image generation failed: {description})*")
        else:
            # Encode image to base64 for Streamlit markdown rendering
            try:
                b64_str = get_base64_image(img_path)
                markdown_img = f"![{description}](data:image/png;base64,{b64_str})"
                blog_content = blog_content.replace(f"{{{{IMAGE: {description}}}}}", markdown_img)
                generated_images.append(img_path)
            except Exception as e:
                blog_content = blog_content.replace(f"{{{{IMAGE: {description}}}}}", f"*(Error rendering image: {e})*")
            
    return blog_content, generated_images
