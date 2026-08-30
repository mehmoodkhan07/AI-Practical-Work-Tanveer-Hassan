# Problem 5: Agent Handoffs in Agentic AI SDK

## Student Details
- **Student Name**: Tanveer Hassan
- **Student ID**: CSC-22F-142

## Overview
This problem demonstrates Agent Handoffs, enabling multi-agent collaboration where a main Triage Agent delegates tasks to specialized domain agents (such as Billing Agent and Refund Agent) using `handoff(...)`.

## Files Included
- `connection.py`: Centralized Gemini client and model configuration.
- `main.py`: Agent definitions (`triage_agent`, `billing_agent`, `refund_agent`), handoff configurations, and request execution.
- `handoffs.py`: Entry point script following teacher's PDF specification.
- `pyproject.toml`: Dependency configuration managed by `uv`.
- `.env.example`: Template environment file.

## Execution Command
```bash
uv run handoffs.py
```

## Actual Output Evidence
```
==================================================
PRACTICAL WORK DEMONSTRATION - PROBLEM 5
Student Name: Tanveer Hassan
Student ID: CSC-22F-142
==================================================
User Request: Hello, I am student Tanveer Hassan (ID: CSC-22F-142). My order arrived 10 days late and damaged. I need a refund.

Handoff Execution Output:
Hello Tanveer Hassan (CSC-22F-142), I understand you're requesting a refund because your order arrived 10 days late and was damaged. I can certainly help you with the refund process.

To proceed with your refund request for both the late delivery and the damage, please provide the following information:
1. Order Number
2. Date the order was placed
3. Specifics of the damage
4. Any supporting evidence
==================================================
```
