# Problem 3: Build Your Own ChatGPT with Python

## Student Details
- **Student Name**: Tanveer Hassan
- **Student ID**: CSC-22F-142

## Overview
This problem implements a stateful AI Chatbot interface built with Chainlit and `openai-agents` connected to Gemini API. Conversation history is preserved across turns inside `cl.user_session.set("chat_history", result.to_input_list())`.

## Files Included
- `main.py`: Main Chainlit application storing history in `cl.user_session`.
- `test_stateful.py`: Verification script testing stateful memory retention over multi-turn conversations.
- `pyproject.toml`: Dependency configuration managed by `uv`.
- `.env.example`: Template environment file.

## Execution Command
```bash
# To run the Chainlit Web App:
uv run chainlit run main.py

# To run the automated stateful memory test:
uv run test_stateful.py
```

## Actual Output Evidence
```
Turn 1 User: Hello! My name is Tanveer Hassan and my Student ID is CSC-22F-142.
Turn 1 Assistant Output: Hello Tanveer! It's great to meet you. I've noted down your name and Student ID (CSC-22F-142). How can I assist you today?

Turn 2 User: What is my name and student ID?
Turn 2 Assistant Output: Your name is Tanveer Hassan and your Student ID is CSC-22F-142.

==================================================
PROBLEM 3 STATEFUL CONVERSATION TEST SUCCESSFUL
Student Name: Tanveer Hassan
Student ID: CSC-22F-142
==================================================
```
