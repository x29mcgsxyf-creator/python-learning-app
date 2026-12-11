"""
Python Learning App — Streamlit Prototype
Run: streamlit run app.py
"""
import streamlit as st
from dataclasses import dataclass, field
from typing import List, Optional
import json

# ──────────────────────────────────────────────
# Data models
# ──────────────────────────────────────────────
@dataclass
class QuizQuestion:
    id: str
    prompt: str
    options: List[str]
    answer_index: int
    explanation: str

@dataclass
class Lesson:
    id: str
    title: str
    content: str  # Markdown
    code_example: Optional[str] = None
    quiz: List[QuizQuestion] = field(default_factory=list)

# ──────────────────────────────────────────────
# Curriculum
# ──────────────────────────────────────────────
LESSONS: List[Lesson] = [
    Lesson(
        id="01-variables",
        title="1. Variables & Data Types",
        content="""
Python is dynamically typed — you don't declare types explicitly.
```python
name = "Ada"        # str
age = 36            # int
pi = 3.14159        # float
is_student = True   # bool
```
**Naming rules**: snake_case, start with letter/underscore, no keywords.
""",
        code_example="""name = "Ada"
age = 36
pi = 3.14159
is_student = True

print(f"{name} is {age} years old. Pi ≈ {pi}. Student? {is_student}")""",
        quiz=[
            QuizQuestion(
                id="q1",
                prompt="Which of these is a valid variable name in Python?",
                options=["2cool", "my_var", "class", "my-var"],
                answer_index=1,
                explanation="Variable names must start with a letter or underscore, cannot be keywords, and cannot contain hyphens."
            ),
            QuizQuestion(
                id="q2",
                prompt="What type is `3.14` in Python?",
                options=["int", "float", "str", "bool"],
                answer_index=1,
                explanation="Numbers with a decimal point are floats."
            ),
        ],
    ),
    Lesson(
        id="02-control-flow",
        title="2. Control Flow: if / elif / else",
        content="""
Use indentation (4 spaces) to define blocks — no braces.
```python
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C"
```
`elif` chains multiple conditions; `else` catches the rest.
""",
        code_example="""score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C"
print(f"Grade: {grade}")""",
        quiz=[
            QuizQuestion(
                id="q3",
                prompt="What does this print?\n```python\nx = 10\nif x > 5:\n    print('big')\nelif x > 8:\n    print('bigger')\nelse:\n    print('small')\n```",
                options=["big", "bigger", "small", "Error"],
                answer_index=0,
                explanation="The first matching branch runs; `elif` is not evaluated after `if` succeeds."
            ),
            QuizQuestion(
                id="q3b",
                prompt="In `if score >= 90: ... elif score >= 80: ...`, what grade does `score = 85` get?",
                options=["A", "B", "C", "Error"],
                answer_index=1,
                explanation="85 fails the first test (>= 90), so the `elif` branch (>= 80) runs and grade = 'B'."
            ),
        ],
    ),
    Lesson(
        id="03-loops",
        title="3. Loops: for & while",
        content="""
**for** iterates over any iterable (list, range, string…).
```python
for i in range(3):
    print(i)  # 0, 1, 2
```
**while** repeats until a condition becomes false.
```python
n = 3
while n > 0:
    print(n)
    n -= 1
```
Use `break` to exit early, `continue` to skip to next iteration.
""",
        code_example="""# for loop
for i in range(3):
    print(f"for: {i}")

# while loop
n = 3
while n > 0:
    print(f"while: {n}")
    n -= 1""",
        quiz=[
            QuizQuestion(
                id="q4",
                prompt="How many times does `for _ in range(5):` iterate?",
                options=["4", "5", "6", "Depends"],
                answer_index=1,
                explanation="`range(5)` produces 0,1,2,3,4 — five values."
            ),
            QuizQuestion(
                id="q5",
                prompt="What does this print?\n```python\nfor i in range(3):\n    if i == 1:\n        continue\n    print(i)\n```",
                options=["0 1 2", "0 2", "1 2", "0 1"],
                answer_index=1,
                explanation="`continue` skips the rest of the iteration when `i == 1`."
            ),
        ],
    ),
    Lesson(
        id="04-functions",
        title="4. Functions",
        content="""
Define with `def`, return with `return`. Default args go last.
```python
def greet(name: str, excited: bool = False) -> str:
    suffix = "!" if excited else "."
    return f"Hello, {name}{suffix}"

print(greet("Ada"))           # Hello, Ada.
print(greet("Ada", True))     # Hello, Ada!
```
Type hints (optional) improve readability and tooling support.
""",
        code_example="""def greet(name: str, excited: bool = False) -> str:
    suffix = "!" if excited else "."
    return f"Hello, {name}{suffix}"

print(greet("Ada"))
print(greet("Ada", True))""",
        quiz=[
            QuizQuestion(
                id="q6",
                prompt="What does `def f(x=1): return x*2; f()` return?",
                options=["1", "2", "Error", "None"],
                answer_index=1,
                explanation="Default argument `x=1` is used; `1*2 == 2`."
            ),
            QuizQuestion(
                id="q6b",
                prompt="What happens if you call `greet()` with no arguments?",
                options=["Returns 'Hello, !'", "Returns 'Hello, .'", "Raises a TypeError", "Returns None"],
                answer_index=2,
                explanation="`name` has no default value, so calling `greet()` is missing a required argument and raises TypeError."
            ),
        ],
    ),
    Lesson(
        id="05-data-structures",
        title="5. Core Data Structures",
        content="""
**List** — ordered, mutable: `[1, 2, 3]`
**Tuple** — ordered, immutable: `(1, 2, 3)`
**Set** — unique, unordered: `{1, 2, 3}`
**Dict** — key→value: `{"a": 1, "b": 2}`
```python
nums = [3, 1, 2]
nums.append(4)      # [3, 1, 2, 4]
nums.sort()         # [1, 2, 3, 4]
```
""",
        code_example="""# List
nums = [3, 1, 2]
nums.append(4)
nums.sort()
print(f"List: {nums}")

# Dict
person = {"name": "Ada", "age": 36}
person["city"] = "London"
print(f"Dict: {person}")""",
        quiz=[
            QuizQuestion(
                id="q7",
                prompt="Which is mutable: tuple or list?",
                options=["tuple", "list", "both", "neither"],
                answer_index=1,
                explanation="Lists can be modified after creation; tuples cannot."
            ),
            QuizQuestion(
                id="q8",
                prompt="How do you add a key 'z' with value 26 to dict `d`?",
                options=["d.add('z', 26)", "d['z'] = 26", "d.insert('z', 26)", "d.append('z', 26)"],
                answer_index=1,
                explanation="Dicts use square-bracket assignment for insert/update."
            ),
        ],
    ),
]

# ──────────────────────────────────────────────
# Session state helpers
# ──────────────────────────────────────────────
def init_state():
    if "lesson_index" not in st.session_state:
        st.session_state.lesson_index = 0
    if "quiz_answers" not in st.session_state:
        st.session_state.quiz_answers = {}  # lesson_id -> {q_id: chosen_index}
    if "quiz_submitted" not in st.session_state:
        st.session_state.quiz_submitted = {}  # lesson_id -> bool

def current_lesson() -> Lesson:
    return LESSONS[st.session_state.lesson_index]

def go_to_lesson(idx: int):
    st.session_state.lesson_index = idx
    st.rerun()

def prev_lesson():
    if st.session_state.lesson_index > 0:
        go_to_lesson(st.session_state.lesson_index - 1)

def next_lesson():
    if st.session_state.lesson_index < len(LESSONS) - 1:
        go_to_lesson(st.session_state.lesson_index + 1)

# ──────────────────────────────────────────────
# UI Components
# ──────────────────────────────────────────────
def render_sidebar():
    st.sidebar.title("📚 Python Basics")
    for i, lesson in enumerate(LESSONS):
        is_current = i == st.session_state.lesson_index
        label = f"{'▶ ' if is_current else '  '}{lesson.title}"
        if st.sidebar.button(label, key=f"nav_{i}", use_container_width=True):
            go_to_lesson(i)
    st.sidebar.divider()
    st.sidebar.caption(f"Lesson {st.session_state.lesson_index + 1} of {len(LESSONS)}")

def render_lesson_header(lesson: Lesson):
    col1, col2, col3 = st.columns([1, 6, 1])
    with col1:
        st.button("◀ Prev", on_click=prev_lesson, disabled=st.session_state.lesson_index == 0, use_container_width=True)
    with col2:
        st.markdown(f"## {lesson.title}")
    with col3:
        st.button("Next ▶", on_click=next_lesson, disabled=st.session_state.lesson_index == len(LESSONS) - 1, use_container_width=True)

def render_content(lesson: Lesson):
    st.markdown(lesson.content)
    if lesson.code_example:
        st.divider()
        st.subheader("💡 Try it yourself")
        st.code(lesson.code_example, language="python")
        if st.button("▶ Run Example", key=f"run_{lesson.id}"):
            # Execute in a safe namespace
            namespace = {}
            try:
                exec(lesson.code_example, namespace)
                st.success("Executed successfully!")
                # Show any printed output by capturing stdout would be ideal,
                # but for simplicity we just confirm execution.
            except Exception as e:
                st.error(f"Error: {e}")

def render_quiz(lesson: Lesson):
    if not lesson.quiz:
        return
    st.divider()
    st.subheader("🧠 Quick Quiz")
    answers = st.session_state.quiz_answers.setdefault(lesson.id, {})
    submitted = st.session_state.quiz_submitted.get(lesson.id, False)

    for q in lesson.quiz:
        st.markdown(f"**{q.prompt}**")
        choice = st.radio(
            "Select one:",
            q.options,
            index=answers.get(q.id, 0) if not submitted else answers.get(q.id, 0),
            key=f"radio_{lesson.id}_{q.id}",
            disabled=submitted,
            label_visibility="collapsed",
        )
        if not submitted:
            answers[q.id] = q.options.index(choice)

    if not submitted:
        if st.button("Submit Answers", key=f"submit_{lesson.id}", type="primary"):
            st.session_state.quiz_submitted[lesson.id] = True
            st.rerun()
    else:
        # Show results
        correct = 0
        for q in lesson.quiz:
            chosen = answers.get(q.id, -1)
            is_correct = chosen == q.answer_index
            if is_correct:
                correct += 1
            with st.container(border=True):
                st.markdown(f"**{q.prompt}**")
                for i, opt in enumerate(q.options):
                    prefix = "✅" if i == q.answer_index else ("❌" if i == chosen else "  ")
                    st.markdown(f"{prefix} {opt}")
                st.caption(q.explanation)
        st.info(f"Score: {correct}/{len(lesson.quiz)}")
        if st.button("Retry Quiz", key=f"retry_{lesson.id}"):
            st.session_state.quiz_submitted[lesson.id] = False
            st.session_state.quiz_answers[lesson.id] = {}
            st.rerun()

def render_progress():
    st.sidebar.divider()
    st.sidebar.subheader("📊 Progress")
    total_q = sum(len(l.quiz) for l in LESSONS)
    answered = 0
    correct = 0
    for lesson in LESSONS:
        submitted = st.session_state.quiz_submitted.get(lesson.id, False)
        answers = st.session_state.quiz_answers.get(lesson.id, {})
        if submitted:
            for q in lesson.quiz:
                answered += 1
                if answers.get(q.id, -1) == q.answer_index:
                    correct += 1
    if total_q:
        pct = int(correct / total_q * 100) if answered else 0
        st.sidebar.progress(pct / 100, text=f"{correct}/{total_q} correct ({pct}%)")
    else:
        st.sidebar.info("No quizzes yet.")

# ──────────────────────────────────────────────
# Main
# ──────────────────────────────────────────────
def main():
    st.set_page_config(page_title="Python Learning App", page_icon="🐍", layout="wide")
    init_state()
    render_sidebar()
    render_progress()

    lesson = current_lesson()
    render_lesson_header(lesson)
    render_content(lesson)
    render_quiz(lesson)

if __name__ == "__main__":
    main()