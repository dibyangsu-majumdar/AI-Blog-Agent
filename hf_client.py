import os
import requests
import io
import time
from PIL import Image
import streamlit as st
import uuid

def generate_image(prompt: str) -> str:
    """
    Generates an image using Hugging Face's Stable Diffusion XL.
    Saves the image locally and returns the relative path.
    """
    api_url = "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0"
    api_key = os.getenv("HF_API_KEY")

    if not api_key:
        return "Error: HF_API_KEY is not set."

    # Enhanced prompt for SDXL: Focus on high quality and English text
    enhanced_prompt = (
        f"{prompt}, high quality, highly detailed, professional masterpiece. "
        f"All text in the image must be in English language."
    )
    headers = {"Authorization": f"Bearer {api_key}"}
    payload = {"inputs": enhanced_prompt}

    max_retries = 3
    retry_delay = 10 # seconds

    for attempt in range(max_retries):
        try:
            response = requests.post(api_url, headers=headers, json=payload, timeout=60)
            
            if response.status_code == 503:
                # Model is loading, wait and retry
                error_data = response.json()
                st.info(f"🎨 Hugging Face: {error_data.get('error', 'Model is loading...')}. Waiting {retry_delay}s (Attempt {attempt + 1}/{max_retries})...")
                time.sleep(retry_delay)
                continue
                
            response.raise_for_status()
            
            # Open the image from the response
            image = Image.open(io.BytesIO(response.content))
            
            # Create an images directory if it doesn't exist
            if not os.path.exists("generated_images"):
                os.makedirs("generated_images")
                
            # Generate a unique filename
            filename = f"generated_images/img_{uuid.uuid4().hex[:8]}.png"
            image.save(filename)
            
            return filename

        except Exception as e:
            error_msg = str(e)
            try:
                if 'response' in locals() and response is not None:
                    error_msg += f" - Response: {response.text[:200]}"
            except:
                pass
                
            if attempt == max_retries - 1:
                return f"Error generating image: {error_msg}"
            st.warning(f"⚠️ Image generation attempt {attempt + 1} failed: {error_msg}. Retrying...")
            time.sleep(2)
            
    return "Error: Image generation timed out or failed after retries."
