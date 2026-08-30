import asyncio
import sys
import re
from agents import Agent, Runner, handoff
from connection import config

sys.stdout.reconfigure(encoding='utf-8')

async def run_with_smart_retry(agent_fn, max_retries=6):
    last_error = None
    for attempt in range(max_retries):
        try:
            return await agent_fn()
        except Exception as e:
            last_error = e
            err_str = str(e)
            if any(k in err_str for k in ["429", "503", "RESOURCE_EXHAUSTED", "Quota exceeded", "high demand"]):
                match = re.search(r"retry in ([\d\.]+)s", err_str, re.IGNORECASE)
                delay = int(float(match.group(1))) + 2 if match else 15
                if attempt < max_retries - 1:
                    print(f"\n[GEMINI API RATE LIMIT] Quota limit reached. Auto-waiting {delay}s for API reset (Attempt {attempt+1}/{max_retries})...")
                    await asyncio.sleep(delay)
                else:
                    print(f"\n[GEMINI API DAILY QUOTA EXHAUSTED] All {max_retries} retries failed.")
                    print("The Gemini free tier allows only 20 requests/day. Please try again tomorrow,")
                    print("or use a paid Gemini API key for unlimited access.")
                    raise e
            else:
                raise e
    if last_error:
        raise last_error

# Refund agent handles all refund-related requests
refund_agent = Agent(
    name="Refund Agent",
    instructions=(
        "You are the Refund Agent responsible for handling all refund requests. "
        "Guide student Tanveer Hassan (ID: CSC-22F-142) through the refund process "
        "whether the reason is a damaged item, late delivery, or any other issue."
    )
)

# Billing agent handles billing questions only
billing_agent = Agent(
    name="Billing Agent",
    instructions="You only answer questions related to billing and payment."
)

# Triage agent routes requests to the right specialist
triage_agent = Agent(
    name="Triage Agent",
    instructions=(
        "You are the triage agent. Analyze the user request carefully:\n"
        "- If the user asks about a REFUND (damaged item, late delivery, wrong item, etc.) "
        "— use the 'damage_refund_tool' or 'late_delivery_refund_tool' handoff to route to the Refund Agent.\n"
        "- If the user asks about BILLING — route to the Billing Agent.\n"
        "Always choose the most appropriate handoff tool based on the request."
    ),
    handoffs=[
        billing_agent,
        handoff(
            agent=refund_agent,
            tool_name_override="damage_refund_tool",
            tool_description_override="Handle a refund request caused by a damaged item."
        ),
        handoff(
            agent=refund_agent,
            tool_name_override="late_delivery_refund_tool",
            tool_description_override="Handle a refund request caused by late delivery."
        ),
    ]
)

async def main():
    print("==================================================")
    print("PRACTICAL WORK DEMONSTRATION - PROBLEM 5")
    print("Student Name: Tanveer Hassan")
    print("Student ID: CSC-22F-142")
    print("==================================================")

    user_query = (
        "Hello, I am student Tanveer Hassan (ID: CSC-22F-142). "
        "My order arrived 10 days late and was also damaged. I need a refund."
    )
    print("User Request:", user_query)
    print()

    try:
        result = await run_with_smart_retry(lambda: Runner.run(
            triage_agent,
            input=user_query,
            run_config=config
        ))
        print("Handoff Execution Output:")
        if result and result.final_output:
            print(result.final_output)
        else:
            print("[No output returned — the agent may have exhausted its daily API quota.]")
    except Exception as e:
        print(f"\n[ERROR] Could not complete handoff: {e}")
    print("==================================================")

if __name__ == "__main__":
    asyncio.run(main())
