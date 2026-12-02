# ActionPilot — AI Task & Workspace Assistant

ActionPilot is a small AI-powered productivity MVP built with Python, Streamlit, SQLite, and the OpenAI API. Users describe tasks in plain English; the LLM converts the request into a constrained JSON action, and the application executes only supported operations.

## Features
- Create, list, update, complete, and delete tasks
- Save Markdown notes
- List and read files inside a protected workspace
- SQLite task storage and activity log
- Confirmation before deleting a task
- Eight allow-listed actions; no arbitrary shell commands or unrestricted file access

## Run locally
1. Install Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set your API key:
   ```bash
   cp .env.example .env
   # Add your key to .env, then export it in your shell:
   export OPENAI_API_KEY="your_key"
   ```
   Alternatively, paste the key into the app's sidebar when it runs.
5. Start the app:
   ```bash
   streamlit run app.py
   ```

## Run tests
```bash
pytest -q
```
The tests exercise local task and workspace actions; they do not make live API calls.

## Prompt engineering patterns
1. **Persona + constraint pattern:** The system prompt defines ActionPilot's role, scope, safety rules, and exact action contract.
2. **Few-shot + structured output pattern:** Example interactions show the model how to map plain-language requests to supported JSON actions. JSON mode makes the response machine-readable; application-side validation and allow-listed execution remain essential.

See `docs/PROMPT_ENGINEERING.md` for details.

## Safety and limitations
- The model proposes an action; Python code performs it.
- Delete requests require an explicit in-app confirmation.
- File operations are limited to `workspace/` and use safe filenames.
- The app does not run shell commands, send emails, or access files outside its workspace.
- Do not commit API keys, `.env`, or `actionpilot.db`.
- The model can misunderstand requests. Review actions before confirming destructive changes.
- This is a class MVP, not a production security-reviewed service.

## Deployment (Streamlit Community Cloud)
1. Push this repository to GitHub.
2. Create a new app in Streamlit Community Cloud and select `app.py`.
3. Add `OPENAI_API_KEY` under the app's Secrets settings:
   ```toml
   OPENAI_API_KEY = "your_key"
   ```
4. Deploy and test a task creation, task listing, and note workflow.

## Suggested demo
See `DEMO_SCRIPT.md`.
