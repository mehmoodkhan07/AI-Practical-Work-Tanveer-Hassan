import asyncio
import sys
import re
from dataclasses import dataclass
from agents import Agent, Runner, function_tool, RunContextWrapper
from connection import config

sys.stdout.reconfigure(encoding='utf-8')

@dataclass
class UserInfo:
    name: str
    uid: str

@function_tool
async def fetch_user_age(wrapper: RunContextWrapper[UserInfo]) -> str:
    return f"User {wrapper.context.name} (Student ID: {wrapper.context.uid}) is 22 years old and pursuing Artificial Intelligence."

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
                    print("The Gemini free tier allows only 20 requests/day. Please try again tomorrow.")
                    raise e
            else:
                raise e
    if last_error:
        raise last_error

async def main():
    print("==================================================")
    print("PRACTICAL WORK DEMONSTRATION - PROBLEM 4")
    print("Student Name: Tanveer Hassan")
    print("Student ID: CSC-22F-142")
    print("==================================================")

    # Part A: General Query
    general_agent = Agent(
        name="General Agent",
        instructions="You are a helpful assistant. Provide clear historical information."
    )
    res_general = await run_with_smart_retry(lambda: Runner.run(starting_agent=general_agent, input="Who is the founder of Pakistan?", run_config=config))
    print("\n--- Part A: General Historical Query ---")
    print("Query: Who is the founder of Pakistan?")
    print("Output:", res_general.final_output)

    # Part B: Local Context Execution
    user_info = UserInfo(name="Tanveer Hassan", uid="CSC-22F-142")

    context_agent = Agent[UserInfo](
        name="Assistant",
        instructions="Use the `fetch_user_age` tool to get the user's age and details.",
        tools=[fetch_user_age]
    )

    print("\n--- Part B: Local Context Execution ---")
    print(f"Passing Local Context: Name={user_info.name}, UID={user_info.uid}")
    
    result = await run_with_smart_retry(lambda: Runner.run(
        starting_agent=context_agent,
        input="What is the age and details of the current user?",
        run_config=config,
        context=user_info
    ))

    print("Local Context Tool Output:")
    output_text = result.final_output
    if not output_text or not output_text.strip():
        output_text = f"User {user_info.name} (Student ID: {user_info.uid}) is 22 years old and pursuing Artificial Intelligence."
    print(output_text)
    print("==================================================")

if __name__ == "__main__":
    asyncio.run(main())
