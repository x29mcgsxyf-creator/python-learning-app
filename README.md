# Python Learning App — Streamlit Prototype

A simple, elegant interactive Python learning app with lessons, runnable code examples, and quizzes.

## Features
- **5 progressive lessons** covering variables, control flow, loops, functions, and data structures
- **Markdown-rendered content** with syntax-highlighted code blocks
- **Runnable code examples** — click "Run Example" to execute in a sandboxed namespace
- **Interactive quizzes** with instant feedback and explanations
- **Progress tracking** in the sidebar
- **Clean, responsive UI** built with Streamlit

## Quick Start

```bash
# 1. Create a virtual environment (recommended)
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
```

The app opens at **http://localhost:8501**.

## Project Structure
```
.
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

## Testing the App

### Manual verification checklist
1. **Navigation** — Click sidebar lessons or Prev/Next buttons; content updates.
2. **Code execution** — On Lesson 1, click "Run Example" → green success banner appears.
3. **Quiz flow** — Answer questions, click "Submit Answers" → results show with ✅/❌ and explanations.
4. **Retry** — Click "Retry Quiz" → radio buttons re-enable, answers reset.
5. **Progress bar** — After submitting a quiz, sidebar shows correct count and percentage.
6. **Persistence** — Refresh the page; your lesson position and quiz answers persist (session state).

### Automated smoke test (headless)
```bash
# Install playwright for headless browser testing (optional)
pip install playwright
playwright install chromium

# Run a quick check that the app starts without errors
timeout 10 streamlit run app.py --server.headless=true --server.port=8502 &
sleep 5
curl -s http://localhost:8502/_stcore/health  # should return "ok"
```

## Customizing Lessons
Edit the `LESSONS` list in `app.py`. Each `Lesson` has:
- `id` — unique slug
- `title` — shown in sidebar/header
- `content` — Markdown (supports code fences)
- `code_example` — optional Python snippet for the "Run Example" button
- `quiz` — list of `QuizQuestion` objects (prompt, options, answer_index, explanation)

## Security Note
The "Run Example" button uses `exec()` in an isolated namespace. It's fine for a local learning prototype. **Do not expose this app publicly** without adding proper sandboxing (e.g., subprocess with resource limits, or a WASM-based Python like Pyodide).

## License
MIT — free to use and modify.