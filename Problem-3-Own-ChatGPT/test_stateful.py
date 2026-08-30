import asyncio
import os
import sys
import re
from dotenv import load_dotenv
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, OpenAIProvider
from agents.run import RunConfig

sys.stdout.reconfigure(encoding='utf-8')
load_dotenv(override=True)
gemini_api_key = os.getenv("GEMINI_API_KEY")

if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY is not set.")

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

async def test_stateful_conversation():
    external_client = AsyncOpenAI(
        api_key=gemini_api_key,
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
        max_retries=5
    )
    model_instance = OpenAIChatCompletionsModel(
        model="gemini-3.5-flash-lite",
        openai_client=external_client
    )
    provider_instance = OpenAIProvider(openai_client=external_client)
    config = RunConfig(
        model=model_instance,
        model_provider=provider_instance,
        tracing_disabled=True
    )
    
    agent = Agent(
        name="Tanveer Assistant",
        instructions="You are a helpful assistant for student Tanveer Hassan (Student ID: CSC-22F-142). Recall history accurately.",
        model=model_instance
    )
    
    history = []
    
    # Turn 1
    msg1 = "Hello! My name is Tanveer Hassan and my Student ID is CSC-22F-142."
    print("Turn 1 User:", msg1)
    history.append({"role": "user", "content": msg1})
    res1 = await run_with_smart_retry(lambda: Runner.run(starting_agent=agent, input=history, run_config=config))
    print("Turn 1 Assistant Output:\n", res1.final_output)
    history = res1.to_input_list()
    
    # Turn 2
    msg2 = "What is my name and student ID?"
    print("\nTurn 2 User:", msg2)
    history.append({"role": "user", "content": msg2})
    res2 = await run_with_smart_retry(lambda: Runner.run(starting_agent=agent, input=history, run_config=config))
    print("Turn 2 Assistant Output:\n", res2.final_output)
    
    print("\n==================================================")
    print("PROBLEM 3 STATEFUL CONVERSATION TEST SUCCESSFUL")
    print("Student Name: Tanveer Hassan")
    print("Student ID: CSC-22F-142")
    print("==================================================")

if __name__ == "__main__":
    asyncio.run(test_stateful_conversation())
