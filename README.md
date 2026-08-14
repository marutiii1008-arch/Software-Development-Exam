# Python Programming — Take-Home Exam (Variant 1)

**Author:** Pratham Kirit Makwana
**Matriculation Number:** 100004863
**Handed out:** 31 July 2026 · **Due:** 14 August 2026

This repository contains my solutions to all five questions of the take-home exam, plus the accompanying report.

## Repository Contents

| File | Description |
|---|---|
| `q1.py` | **Movie Ratings** — parsing a raw ratings string, computing averages, finding the best-rated movie, and counting ratings per title. |
| `q2.py` | **Gradebook** — dictionary/set operations over a nested subject → student → grade structure (`subjects_of`, `takes_all`, `student_average`, `honor_roll`). |
| `q3.py` | **Recipe Scaler** — a function using `*args`, a keyword-only default, and `**kwargs` to scale ingredient lists and print a shopping list. |
| `q4.py` | **Library** — a small class hierarchy (`Book`, `EBook`, `Library`) covering `__init__`, `__str__`, `__eq__`, inheritance, and `__len__`. |
| `q5.py` | **Movie Review Extraction Pipeline** — sends messy movie reviews to a locally hosted LLM (via LM Studio) and validates/repairs the JSON it returns, with a retry-and-feedback loop and a bonus temperature comparison. |
| `report.pdf` | Full written report: approach, function design, demo output, and problems encountered for every question. |

## Requirements

- **Python 3.11+**
- Standard library only for `q1.py`–`q4.py` — no installation needed.
- `q5.py` additionally needs a local LLM server. It talks to it over plain `urllib.request`, so no extra packages are required either, **but** you do need [LM Studio](https://lmstudio.ai/) (or a compatible OpenAI-style server) running locally with a model loaded — I used `qwen3-0.6b`, listening on `http://localhost:1234/v1`, exactly as set up in the course's `AI_agent/rag.py` example.

## How to Run

Each file is self-contained and runs its own demo block at the bottom:

```bash
python q1.py
python q2.py
python q3.py
python q4.py

# q5.py requires LM Studio (or another OpenAI-compatible server)
# running locally on http://localhost:1234/v1 before you run it:
python q5.py
```

No command-line arguments or config files are needed — every demo prints straight to the console.

## Notes on Question 5

- `ask_llm()` reads only `message.content` from the server's reply and deliberately ignores `reasoning_content`, since `qwen3-0.6b` is a reasoning model that separates its internal thinking from the final answer.
- `extract_with_retry()` re-prompts the model up to 3 times, quoting back the exact validation error from `check_review()` each time, rather than just repeating the original prompt.
- The real prompt/reply transcript and the bonus temperature-comparison results (temperature `0.0` vs `1.5`) are included as a comment at the bottom of `q5.py`, and discussed further in `report.pdf`.
- If you don't have LM Studio running, everything except `q5.py` will still run normally; `q5.py` will print connection errors for each review and return `None` for all of them, since `ask_llm()` catches the failure instead of crashing.

## Academic Integrity

This work was completed individually, using only the official Python documentation and the course materials, in line with the exam's rules.
