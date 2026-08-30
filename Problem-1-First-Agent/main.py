import asyncio
import os
import sys
import re
from dotenv import load_dotenv
from agents import Agent, AsyncOpenAI, OpenAIChatCompletionsModel, RunConfig, Runner

sys.stdout.reconfigure(encoding='utf-8')
load_dotenv(override=True)
gemini_api_key = os.getenv("GEMINI_API_KEY")

if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY is not set. Please ensure it is defined in your .env file.")

external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    max_retries=5
)

model = OpenAIChatCompletionsModel(
    model="gemini-3.5-flash-lite",
    openai_client=external_client
)

config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)

agent = Agent(
    name="Translator",
    instructions="You are a helpful translator. Always translate English Sentences into clear and simple urdu."
)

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
                    print("The Gemini free tier quota was exceeded. Please try again later.")
                    raise e
            else:
                raise e
    if last_error:
        raise last_error

async def main():
    user_input = "My name is Tanveer Hassan (Student ID: CSC-22F-142) and I am an Artificial Intelligence student."
    
    print("==================================================")
    print("PRACTICAL WORK DEMONSTRATION - PROBLEM 1")
    print("Student Name: Tanveer Hassan")
    print("Student ID: CSC-22F-142")
    print("==================================================")
    print("Input:", user_input)
    print("Agent Translation Output:")

    response = await run_with_smart_retry(lambda: Runner.run(starting_agent=agent, input=user_input, run_config=config))
    print(response.final_output)
    print("==================================================")

if __name__ == "__main__":
    asyncio.run(main())
