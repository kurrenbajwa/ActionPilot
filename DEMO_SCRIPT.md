# ActionPilot — 90-second demo script

**0–10 seconds | Problem**
"Managing tasks and small notes across different places takes time. ActionPilot lets users manage a simple workspace using natural language."

**10–25 seconds | Interface**
"Here is the Streamlit interface. The user types a request, and the assistant interprets it."

**25–45 seconds | Live task demo**
Type: `Create a high priority task to finish my CS 4680 project.`
Then type: `Show me my tasks.`
Explain that the app stores tasks in SQLite and displays them in the workspace panel.

**45–60 seconds | Note demo**
Type: `Save a note named project-ideas with the text: Test the app and prepare the demo.`
Then type: `List my files.`

**60–75 seconds | Prompt engineering**
"ActionPilot uses a persona-and-constraint pattern to define the assistant's role and limits. It also uses few-shot examples and structured JSON output so natural-language requests map to supported actions."

**75–90 seconds | Safety and impact**
"Deleting a task requires confirmation, and file access is restricted to the app workspace. This MVP shows how an LLM can turn everyday language into useful productivity actions."

## Before recording
- Add a valid OpenAI API key.
- Run the app locally and test every demo request.
- Use your actual app output in the recording.
- Do not show your API key.
