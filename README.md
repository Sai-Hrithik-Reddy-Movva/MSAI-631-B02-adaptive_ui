# Adaptive UI Demo (Tkinter)

This is a small, classroom-friendly example of an **AI-inspired adaptive user interface**.

## Features
- **Theme adaptation** — switches to dark mode during evening/night (auto), or choose manually.
- **Typography adaptation** — gradually increases font size over long sessions to reduce strain.
- **Layout adaptation** — reorders navigation buttons to surface the most-used features.

> No heavy dependencies. Data is saved locally to `usage_data.json`.

## Run
```bash
python3 main.py
```

## How it works
- A lightweight rules engine simulates **AI-driven adaptation**:
  - **Context model**: time-of-day → theme (light/dark).
  - **Behavior model**: click frequency → reorder navigation.
  - **Comfort model**: session length → scale font size.

This mirrors real AI systems that learn user behavior, but is intentionally simple so it runs everywhere.

## Ethical & Privacy Notes
- This demo stores only local, non-identifying usage metadata.
- No network calls or external data collection.

## Attribution / Disclosure
This sample was authored with assistance from ChatGPT (GPT-5 Thinking) to plan structure, comments, and documentation.
# MSAI-631-B02-adaptive_ui
