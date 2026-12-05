# TaleemAI

**Your Intelligent AI Learning Companion**

TaleemAI is a Streamlit education platform for Pakistani students preparing for CSS/PMS, university examinations, admission tests, and other competitive assessments. It combines CrewAI hierarchical orchestration, Gemini, four specialist agents, eight tools, SQLite persistence, and a clean dashboard.

## Features

- Hierarchical CrewAI Manager Agent that delegates and reviews work.
- Four specialist agents: Research, Subject Tutor, Quiz & Assessment, and Performance Analyst.
- Eight functional tools, at least two per worker.
- Gemini-powered learning workflows and MCQ generation.
- Optional Tavily web research.
- Interactive mock examinations with deterministic answer-key scoring.
- Performance analytics based on saved quiz attempts.
- Personalized rotating study plans.
- PDF, DOCX, TXT, and CSV document extraction.
- SQLite persistence for quiz results, study plans, and activity.
- Modern Streamlit interface.

## Architecture

```text
Student
  |
TaleemAI Manager Agent (explicit Gemini LLM)
  |
  +-- Research Agent
  |     +-- Tavily Educational Web Search
  |     +-- Educational Research Organizer
  |
  +-- Subject Tutor Agent
  |     +-- Concept Explanation Framework
  |     +-- Study Notes Generator
  |
  +-- Quiz & Assessment Agent
  |     +-- MCQ Generator
  |     +-- Deterministic Quiz Evaluation
  |
  +-- Performance Analyst Agent
        +-- Student Performance Analyzer
        +-- Personalized Study Plan Builder
  |
Manager review and consolidated response
  |
Streamlit UI + SQLite
```

The learning assistant and exam-preparation workflows run through `Process.hierarchical` with an explicitly configured `manager_agent`. The Manager delegates only relevant tasks. Mock quiz scoring is performed by deterministic Python code against the answer key returned with the quiz, rather than asking an LLM to grade answers.

## Requirements

- Python 3.10 or newer (Python 3.11 recommended).
- Gemini API key.
- Tavily API key is optional.

## Setup

### 1. Extract the ZIP

Open a terminal in the extracted `TaleemAI` folder.

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Windows CMD:

```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure your API key

Copy `.env.example` to `.env` and add your Gemini key:

```env
GEMINI_API_KEY=your_actual_gemini_api_key
TAVILY_API_KEY=
GEMINI_MODEL=gemini/gemini-2.5-flash
```

Tavily is optional. Without it, live web search is disabled and the research agent is instructed not to claim it performed live research.

### 5. Run the application

```bash
streamlit run app.py
```

Open the local URL shown by Streamlit, usually `http://localhost:8501`.

## API notes

- CrewAI's `LLM` wrapper is configured with the Gemini model and `GEMINI_API_KEY`.
- The MCQ generation service calls Gemini's `generateContent` endpoint and validates the returned JSON.
- Tavily is called only when `TAVILY_API_KEY` is present.
- Never commit `.env` or publish API keys.

If your Google account does not have access to the configured model, set `GEMINI_MODEL` to a Gemini model available to your API key, using the CrewAI/LiteLLM `gemini/` prefix.

## Data

SQLite database is created automatically at `data/taleemai.db`. It stores quiz scores, answer reviews, study plans, and activity history. API keys are not stored in SQLite.

## Testing

Run basic import and utility checks:

```bash
python -m compileall .
python -m unittest discover -s tests -v
```

Live CrewAI delegation, Gemini calls, and Tavily search require valid API credentials and internet access. The project does not claim those external calls have been tested without credentials.

## Important limitations

- PDF text extraction does not perform OCR on scanned image-only PDFs.
- Web search is optional and should be enabled for current examination rules and official syllabus verification.
- Study plans are scheduling suggestions, not guarantees of exam coverage.
- Verify important examination requirements directly with the relevant official commission or university.
