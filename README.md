# Calendar Agent

Chat with your Google Calendar to view events, check for conflicts, and make changes.

## Run locally

Use Python 3.12 and `uv`. Set `OPENAI_API_KEY` in `.env`, enable the Google Calendar API, and save your desktop OAuth client as `credentials.json` in the repo root.

Run `uv run python -m app.agent` for the terminal app. For the web app, run each command in its own terminal.

```sh
uv run uvicorn app.main:app
uv run streamlit run app/ui/streamlit.py
```
