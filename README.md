# Prompt-to-Storyboard

Automate turning a short video idea into a structured storyboard JSON for generative video models using Google Gemini and Pydantic.

## Pipeline Architecture

1. **User Input (`main.py`)**: Interactively collects a short video concept and aspect ratio preference (`16:9`, `9:16`, etc.).
2. **Strict Schema Definition (`storyboard_schema.py`)**: Defines Pydantic models (`Storyboard`, `Scene`) ensuring type safety and enforcing required fields (`scene_number`, `duration_seconds`, `visual_prompt`, `camera_motion`, `lighting_and_mood`, `negative_prompt`).
3. **Gemini Integration (`generator.py`)**: Uses the official `google-genai` Python SDK (`client.models.generate_content`) with `response_mime_type="application/json"` and `response_schema=Storyboard` to guarantee 100% valid structured outputs matching our schema.
4. **CLI Summary & Export (`main.py`)**: Displays a nicely formatted summary table using `rich` and saves the result to `output/storyboard.json`.

---

## Project Structure

```
prompt-to-storyboard/
├── .env                  # Environment variables (GEMINI_API_KEY)
├── requirements.txt      # Python dependencies
├── storyboard_schema.py  # Pydantic schema definition
├── generator.py          # Gemini API client & generation logic
├── main.py               # CLI runner and file exporter
├── output/
│   └── storyboard.json   # Generated storyboard output
└── README.md             # Documentation
```

---

## Setup & Installation

1. Clone the repository and navigate into the project directory.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Ensure your `.env` file contains your Gemini API key:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

---

## Usage

Run the CLI script:
```bash
python main.py
```

Follow the prompts to enter your video idea and aspect ratio. The script will generate the storyboard, display the summary table, and export the JSON to `output/storyboard.json`.
