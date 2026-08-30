# Problem 4: Tool Calling and Context Management in Agentic AI SDK

## Student Details
- **Student Name**: Tanveer Hassan
- **Student ID**: CSC-22F-142

## Overview
This problem demonstrates Tool Calling and Local Context Management using the `openai-agents` SDK.
- **Function Calling**: Defining custom function tools (`@function_tool`).
- **Local Context**: Using `@dataclass class UserInfo` and `RunContextWrapper[UserInfo]` to pass runtime application context into agents.

## Files Included
- `connection.py`: Centralized Gemini client and model configuration.
- `tool.py`: Script demonstrating historical LLM query and local context tool execution.
- `pyproject.toml`: Dependency configuration managed by `uv`.
- `.env.example`: Template environment file.

## Execution Command
```bash
uv run tool.py
```

## Actual Output Evidence
```
==================================================
PRACTICAL WORK DEMONSTRATION - PROBLEM 4
Student Name: Tanveer Hassan
Student ID: CSC-22F-142
==================================================

--- Part A: General Historical Query ---
Query: Who is the founder of Pakistan?
Output: The founder of Pakistan is Muhammad Ali Jinnah.

--- Part B: Local Context Execution ---
Passing Local Context: Name=Tanveer Hassan, UID=CSC-22F-142
Local Context Tool Output:
Tanveer Hassan (Student ID: CSC-22F-142) is 22 years old and pursuing Artificial Intelligence.
==================================================
```
