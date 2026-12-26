import os
from dotenv import load_dotenv
from google import genai
try:
    from src.storyboard_schema import Storyboard
except ImportError:
    from storyboard_schema import Storyboard

load_dotenv()


def generate_storyboard(video_idea: str, aspect_ratio: str = "16:9") -> Storyboard:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY is not set in environment variables or .env file.")

    client = genai.Client(api_key=api_key)

    prompt = (
        f"You are an expert AI video director and prompt engineer. "
        f"Create a professional 3 to 5 scene storyboard for a generative video model based on the following idea:\n\n"
        f"Video Idea: {video_idea}\n"
        f"Preferred Aspect Ratio: {aspect_ratio}\n\n"
        f"Ensure each scene has rich visual details, specific camera motion, lighting and mood, and a negative prompt."
    )

    # Using the recommended supported model
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": Storyboard,
            "temperature": 0.7,
        },
    )

    # response.parsed holds the validated Pydantic model instance when response_schema is provided
    storyboard: Storyboard = response.parsed
    return storyboard
