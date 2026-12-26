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

## Demo (Streamlit UI)

### 1. Input Prompt
Enter a simple video idea into the text box, choose the aspect ratio, and click generate to trigger the structured LLM pipeline.

<img width="512" height="203" alt="Input prompt in Streamlit UI" src="https://github.com/user-attachments/assets/fbd90f5e-4813-4200-affe-03c334e85fb6" />

### 2. Generated Storyboard (Part 1)
The app converts the idea into a structured multi-scene storyboard with duration, visual prompt, camera motion, lighting/mood, and negative prompts.

<img width="512" height="328" alt="Generated storyboard output part 1" src="https://github.com/user-attachments/assets/6593d202-8ad9-4fd2-80d1-11bb24e83a7c" />

### 3. Generated Storyboard (Part 2) & JSON Export
Continuation of the generated scenes with a one-click option to **download the JSON file**. The output is also **automatically saved** to the `output/` folder in the repository.

<img width="512" height="342" alt="Generated storyboard output part 2 and JSON download" src="https://github.com/user-attachments/assets/b1d3908c-8fd8-4dd6-96a9-df6ebf23552c" />




