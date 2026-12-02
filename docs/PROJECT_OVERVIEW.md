# Project Overview

## Problem
People often need a lightweight way to capture tasks and notes without navigating several forms or menus. ActionPilot provides a conversational interface for a small personal workspace.

## Target users
Students and individuals who want a simple task list and notes workspace.

## MVP functionality
- Natural-language task creation and management
- Note creation and file browsing within a sandboxed workspace
- AI-generated action plans using a hosted LLM
- Confirmation for destructive operations
- Local persistence and activity history

## Architecture
- Streamlit: user interface
- OpenAI API: natural-language interpretation and response generation
- Python action layer: validates and executes allow-listed actions
- SQLite: tasks and activity log
- Local workspace folder: Markdown notes

## Future improvements
- User accounts and authentication
- Due dates, reminders, and recurring tasks
- Search and filtering
- More robust schema validation and rate limiting
- Cloud database and encrypted secret management
