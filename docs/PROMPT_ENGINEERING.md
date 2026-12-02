# Prompt Engineering in ActionPilot

## Pattern 1: Persona + Constraint Pattern
**Purpose:** Give the model a stable role and clearly define what it may and may not do.

ActionPilot's system prompt tells the model to act as a careful task/workspace assistant, limits it to eight named actions, forbids invented task IDs, and requires it to ask when information is ambiguous. It also states that it must not claim success before the application returns a result.

**Why it helps:** The role creates consistent behavior, while constraints reduce unsupported operations and clarify when the model should ask a question.

## Pattern 2: Few-Shot + Structured Output Pattern
**Purpose:** Demonstrate the expected mapping from natural language to an executable JSON action.

The prompt includes two examples: creating a high-priority task and listing tasks. The API is also asked to return JSON with a `message` and optional `action` object.

**Why it helps:** Examples show the desired input-to-action format. Structured output makes the result easier for the Python application to parse.

## End-to-end flow
1. User describes a task in ordinary language.
2. The app supplies the system prompt, examples, and current task IDs.
3. The LLM returns JSON proposing either a response or a supported action.
4. Python checks the action against an allow-list and executes it.
5. The UI displays the result. Deletion pauses for explicit confirmation.

## Important limitation
Prompt instructions alone are not a security boundary. Action allow-lists, input validation, workspace path restrictions, and confirmation controls are implemented in Python.
