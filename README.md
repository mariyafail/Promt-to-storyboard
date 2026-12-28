# Prompt-to-Storyboard

Automate turning a short video idea into a structured storyboard JSON for generative video models using Google Gemini and Pydantic.

## Pipeline Architecture

1. **User Input (`main.py` CLI or `app.py` Web UI)**: Collects a video concept and aspect ratio (`16:9` or `9:16`).
2. **Strict Schema Definition (`src/storyboard_schema.py`)**: Defines Pydantic models (`Storyboard`, `Scene`) ensuring type safety and enforcing required fields (`scene_number`, `duration_seconds`, `visual_prompt`, `camera_motion`, `lighting_and_mood`, `negative_prompt`).
3. **Gemini Integration (`src/generator.py`)**: Uses the official `google-genai` Python SDK with `response_mime_type="application/json"` and `response_schema=Storyboard` to guarantee 100% valid structured outputs matching our schema.
4. **Summary & Export (`output/`)**: Displays scene breakdowns (CLI summary table or Streamlit cards) and automatically saves the JSON using date & index nomenclature (e.g., `output/storyboard_2026-12-26_001.json`).

---

## Project Structure

```
prompt-to-storyboard/
├── .env                    # Environment variables (GEMINI_API_KEY)
├── requirements.txt        # Python dependencies
├── app.py                  # Streamlit Web UI application
├── main.py                 # Project entry point / CLI launcher
├── src/
│   ├── __init__.py
│   ├── storyboard_schema.py  # Pydantic schema definition
│   ├── generator.py          # Gemini API client & generation logic
│   └── main.py               # CLI runner and file exporter logic
├── output/                 # Generated storyboards output folder
└── README.md               # Documentation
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

### 💻 Command Line Interface (CLI)
Run the CLI script:
```bash
python main.py
```

### 🌐 Streamlit Web UI
Launch the interactive web UI:
```bash
streamlit run app.py
```
Open your browser at `http://localhost:8501` to use the web application.

---

## Roadmap & Next Improvements

- [ ] **Environment Anchor in Pydantic Schema:** Add a global `environment_anchor` field at the `Storyboard` level (alongside `character_anchor`) so immutable location details (e.g., *same dark wrought-iron railing, same terracotta building facade, same golden-hour lighting*) are automatically injected into every scene prompt.
- [ ] **Last-Frame-to-Start-Frame Chaining:** Move from loose image references to strict `Image-to-Video` chaining (feeding the final frame of Scene N as the starting frame of Scene N+1) to minimize background jumps.
- [ ] **One-Click Prompt Flattener:** Add a helper in `app.py` to generate ready-to-paste flattened prompt strings for Kling AI, Hailuo, Runway, and Seedance alongside the raw JSON export.


