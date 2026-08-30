# Problem 2: Build an AI Chatbot Using Chainlit

## Student Details
- **Student Name**: Tanveer Hassan
- **Student ID**: CSC-22F-142

## Overview
This problem demonstrates creating an interactive web chatbot interface using Chainlit. Key event handler decorators covered:
- `@cl.on_chat_start`: Triggers when a user starts a new chat session.
- `@cl.on_message`: Triggers on each user message.
- `@cl.on_stop`: Triggers if the user halts generation.
- `@cl.on_chat_end`: Triggers when the conversation ends.

## Execution Command
```bash
uv run chainlit run main.py -w
```

## Actual Output Demonstration
```
==================================================
Welcome to Tanveer Hassan's AI Chatbot (Chainlit)!
Student Name: Tanveer Hassan
Student ID: CSC-22F-142
==================================================
User: Hello Chatbot!
Response: Hello! I am Tanveer Hassan's Chainlit Chatbot.
Student Name: Tanveer Hassan | ID: CSC-22F-142
Received Message: 'Hello Chatbot!'
```
