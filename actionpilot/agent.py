import json
from openai import OpenAI
from .actions import execute_action
from .db import get_tasks

SYSTEM_PROMPT = """You are ActionPilot, a careful AI task and workspace assistant.
Help users manage tasks and simple text notes in their local ActionPilot workspace.
Use exactly one supported action when the user asks you to perform an operation.
If the user asks a general question, answer briefly without an action.
Never claim an action succeeded until its result is returned.
Do not invent task IDs. For updates, completions, or deletion, use an ID the user supplied
or one visible in the current task list. If ambiguous, ask a clarifying question.
For delete_task, return the proposed action only; the app will request confirmation.
Use the requested language and concise, friendly explanations.

Supported actions:
create_task(title, description?, priority: low|medium|high)
list_tasks()
complete_task(task_id)
update_task(task_id, title?, description?, priority?)
delete_task(task_id)
create_note(filename, content)
list_files()
read_file(filename)

Return ONLY valid JSON with keys:
{"message":"short explanation or clarification","action":null}
or
{"message":"short explanation","action":{"name":"action_name","arguments":{...}}}
"""

FEW_SHOT_EXAMPLES = [
    {"role":"user","content":"Add a high priority task to submit my lab report."},
    {"role":"assistant","content":json.dumps({"message":"I'll add that task.","action":{"name":"create_task","arguments":{"title":"Submit my lab report","priority":"high","description":""}}})},
    {"role":"user","content":"Show me my tasks."},
    {"role":"assistant","content":json.dumps({"message":"I'll retrieve your task list.","action":{"name":"list_tasks","arguments":{}}})}
]

class ActionPilot:
    def __init__(self, api_key, model="gpt-4o-mini"):
        self.client = OpenAI(api_key=api_key)
        self.model = model

    def plan(self, user_text):
        tasks = get_tasks()
        context = "Current tasks (use these IDs; do not invent IDs): " + json.dumps(
            [{"id":t["id"],"title":t["title"],"status":t["status"]} for t in tasks]
        )
        response = self.client.chat.completions.create(
            model=self.model,
            temperature=0.2,
            response_format={"type":"json_object"},
            messages=[{"role":"system","content":SYSTEM_PROMPT}] +
                     FEW_SHOT_EXAMPLES +
                     [{"role":"system","content":context},
                      {"role":"user","content":user_text}]
        )
        return json.loads(response.choices[0].message.content)

    def respond(self, user_text):
        try:
            result = self.plan(user_text)
            action = result.get("action")
            message = result.get("message","")
            if not action:
                return message or "What would you like me to help with?", None
            name = action.get("name")
            args = action.get("arguments",{})
            if name == "delete_task":
                task_id = int(args.get("task_id",0))
                from .db import get_task
                task = get_task(task_id)
                if not task:
                    return f"I couldn't find task #{task_id}. Nothing was deleted.", None
                return f"I found task **#{task_id}: {task['title']}**. Please confirm before I delete it.", (task_id, task["title"])
            result_text = execute_action(name, args)
            return result_text, None
        except Exception as exc:
            return f"I couldn't complete that request. Please check your API key and connection, then try again. (Details: {str(exc)[:220]})", None

    def execute(self, action):
        return execute_action(action.get("action"), action.get("arguments",{}))
