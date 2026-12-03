import os
import streamlit as st
from actionpilot.agent import ActionPilot
from actionpilot.db import init_db

st.set_page_config(page_title="ActionPilot", page_icon="🧭", layout="wide")
import tempfile
from pathlib import Path

if "workspace_dir" not in st.session_state:
    st.session_state.workspace_dir = tempfile.TemporaryDirectory()

workspace = Path(st.session_state.workspace_dir.name)
init_db()

st.markdown("""
<style>
.block-container {max-width: 1180px; padding-top: 2rem;}
.hero {padding: 1.5rem 1.7rem; border: 1px solid rgba(128,128,128,.25); border-radius: 18px; margin-bottom: 1rem;}
.hero h1 {margin: 0 0 .25rem 0;}
.small-muted {color: #8b929e; font-size: .92rem;}
div[data-testid="stChatMessage"] {border-radius: 14px;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <h1>🧭 ActionPilot</h1>
  <div class="small-muted">Your AI-powered task and workspace assistant. Describe what you need in plain English.</div>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("Settings")
    default_key = os.getenv("OPENAI_API_KEY", "")
    try:
        default_key = st.secrets.get("OPENAI_API_KEY", default_key)
    except Exception:
        pass
    api_key = st.text_input("OpenAI API key", type="password",
        value=default_key, help="Used only for this app session. Set OPENAI_API_KEY in your environment or Streamlit secrets.")
    model = st.selectbox("Model", ["gpt-4o-mini", "gpt-4.1-mini"], index=0)
    st.divider()
    st.subheader("What ActionPilot can do")
    st.markdown("- Create, update, complete, and delete tasks\n- Save notes in your workspace\n- List and read workspace files\n- Keep a local activity log")
    st.caption("Destructive actions require confirmation. Files are restricted to the app's workspace.")

if "messages" not in st.session_state:
    st.session_state.messages = [{
        "role": "assistant",
        "content": "Hi! I'm ActionPilot. Try asking me to create a task, organize your to-do list, save a note, or find a file."
    }]
if "pending_delete" not in st.session_state:
    st.session_state.pending_delete = None

left, right = st.columns([1.7, 1])
with left:
    st.subheader("Assistant")
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if st.session_state.pending_delete:
        task_id, task_title = st.session_state.pending_delete
        st.warning(f"Confirm deletion of task **{task_title}**?")
        c1, c2 = st.columns(2)
        if c1.button("Confirm delete", type="primary"):
            agent = ActionPilot(api_key=api_key, model=model)
            result = agent.execute({"action":"delete_task","arguments":{"task_id":task_id}})
            st.session_state.messages.append({"role":"assistant","content":result})
            st.session_state.pending_delete = None
            st.rerun()
        if c2.button("Cancel"):
            st.session_state.pending_delete = None
            st.session_state.messages.append({"role":"assistant","content":"Deletion cancelled. Your task was not changed."})
            st.rerun()

    prompt = st.chat_input("What would you like me to do?")
    if prompt:
        st.session_state.messages.append({"role":"user","content":prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        with st.chat_message("assistant"):
            if not api_key:
                answer = "Add your OpenAI API key in the sidebar to enable the AI assistant. You can still review the project setup and documentation."
                st.markdown(answer)
            else:
                agent = ActionPilot(api_key=api_key, model=model)
                with st.spinner("Thinking..."):
                    answer, pending = agent.respond(prompt)
                st.markdown(answer)
                if pending:
                    st.session_state.pending_delete = pending
            st.session_state.messages.append({"role":"assistant","content":answer})
        st.rerun()

with right:
    st.subheader("Workspace")
    from actionpilot.db import get_tasks, get_recent_activity
    tasks = get_tasks()
    open_tasks = [t for t in tasks if t["status"] != "completed"]
    completed = [t for t in tasks if t["status"] == "completed"]
    m1, m2 = st.columns(2)
    m1.metric("Open tasks", len(open_tasks))
    m2.metric("Completed", len(completed))
    if open_tasks:
        st.markdown("**Your tasks**")
        for task in open_tasks[:12]:
            st.markdown(f"- **{task['title']}**  \n  <span class='small-muted'>#{task['id']} · {task['priority']} · {task['status']}</span>", unsafe_allow_html=True)
    else:
        st.info("No open tasks yet. Ask ActionPilot to create one.")
    with st.expander("Recent activity"):
        for item in get_recent_activity(10):
            st.caption(f"{item['created_at']} · {item['action']} · {item['details']}")
