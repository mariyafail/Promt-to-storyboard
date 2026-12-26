from typing import List
from pydantic import BaseModel, Field

class Scene(BaseModel):
    scene_number: int = Field(..., description="Sequential scene number starting from 1.")
    duration_seconds: int = Field(..., description="Duration of the scene in seconds (e.g., 3 to 6 seconds).")
    visual_prompt: str = Field(..., description="Detailed prompt describing subject, action, clothing, environment, composition, and style for generative video models.")
    camera_motion: str = Field(..., description="Camera movement and framing description (e.g., tracking shot, slow pan, zoom in, close-up).")
    lighting_and_mood: str = Field(..., description="Lighting setup and emotional atmosphere (e.g., cinematic golden hour, moody neon glow).")
    negative_prompt: str = Field(..., description="Elements to avoid in generation (e.g., blur, low quality, distortion, jerky camera).")

class Storyboard(BaseModel):
    title: str = Field(..., description="Catchy title for the video project.")
    aspect_ratio: str = Field(..., description="Target aspect ratio for generative video model, e.g. '16:9' or '9:16'.")
    scenes: List[Scene] = Field(..., description="List of 3 to 5 structured scenes making up the storyboard.")
