import os 
import sys
import asyncio
import re
from dotenv import load_dotenv 
from typing import cast 
import chainlit as cl 
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, OpenAIProvider 
from agents.run import RunConfig 

sys.stdout.reconfigure(encoding='utf-8')
load_dotenv(override=True) 
gemini_api_key = os.getenv("GEMINI_API_KEY") 
 
if not gemini_api_key: 
    raise ValueError("GEMINI_API_KEY is not set. Please ensure it is defined in your .env file.") 

async def run_with_smart_retry(agent_fn, max_retries=6):
    for attempt in range(max_retries):
        try:
            return await agent_fn()
        except Exception as e:
            err_str = str(e)
            if any(k in err_str for k in ["429", "503", "RESOURCE_EXHAUSTED", "Quota exceeded", "high demand"]):
                match = re.search(r"retry in ([\d\.]+)s", err_str, re.IGNORECASE)
                delay = int(float(match.group(1))) + 2 if match else 15
                print(f"\n[GEMINI API RATE LIMIT] Quota limit reached. Auto-waiting {delay}s for API reset (Attempt {attempt+1}/{max_retries})...")
                await asyncio.sleep(delay)
            else:
                raise e

@cl.on_chat_start 
async def start():    
    external_client = AsyncOpenAI( 
        api_key=gemini_api_key, 
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
        max_retries=5
    ) 
 
    model_instance = OpenAIChatCompletionsModel( 
        model = "gemini-3.5-flash-lite", 
        openai_client = external_client 
    ) 
 
    provider_instance = OpenAIProvider( 
        openai_client=external_client 
    ) 
 
    config = RunConfig( 
        model=model_instance, 
        model_provider=provider_instance, 
        tracing_disabled = True 
    ) 
 
    cl.user_session.set("chat_history", []) 
    cl.user_session.set("config", config) 
 
    agent: Agent = Agent( 
        name = "Tanveer Assistant", 
        instructions = "You are a helpful assistant for student Tanveer Hassan (Student ID: CSC-22F-142). Store and recall conversation history accurately.", 
        model = model_instance 
    ) 
 
    cl.user_session.set("agent", agent) 
 
    await cl.Message(content = "Welcome to Tanveer Hassan's Stateful AI Assistant! How can I help you today?").send() 

@cl.on_message 
async def main(message: cl.Message): 
    msg = cl.Message(content = "Thinking...") 
    await msg.send() 
 
    agent: Agent = cast(Agent, cl.user_session.get("agent")) 
    config: RunConfig = cast(RunConfig, cl.user_session.get("config")) 
    history = cl.user_session.get("chat_history") or [] 
    history.append({"role": "user", "content": message.content}) 
 
    try:
        print("\n[CALLING_AGENT_WITH_CONTEXT]\n", history, "\n") 
        result = await run_with_smart_retry(lambda: Runner.run(starting_agent=agent, input=history, run_config=config))
        response_content = result.final_output 
        cl.user_session.set("chat_history", result.to_input_list()) 
    except Exception as e: 
        response_content = f"Error after retries: {str(e)}"

    msg.content = response_content 
    await msg.update() 
    print(f"User: {message.content}") 
    print(f"Assistant: {response_content}") 
