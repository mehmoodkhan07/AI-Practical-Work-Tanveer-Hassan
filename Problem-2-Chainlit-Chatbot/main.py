import chainlit as cl

# Student Information: Tanveer Hassan (Student ID: CSC-22F-142)

@cl.on_chat_start
async def on_chat_start():
    welcome_msg = (
        "==================================================\n"
        "Welcome to Tanveer Hassan's AI Chatbot (Chainlit)!\n"
        "Student Name: Tanveer Hassan\n"
        "Student ID: CSC-22F-142\n"
        "==================================================\n"
        "Type any message to interact with the chatbot."
    )
    await cl.Message(content=welcome_msg).send()

@cl.on_message
async def main(message: cl.Message):
    # Demonstrating user message processing with personalized student identification
    response = (
        f"Hello! I am Tanveer Hassan's Chainlit Chatbot.\n"
        f"Student Name: Tanveer Hassan | ID: CSC-22F-142\n"
        f"Received Message: '{message.content}'"
    )
    await cl.Message(content=response).send()

@cl.on_stop
def on_stop():
    print("Session stopped by Tanveer Hassan (CSC-22F-142).")

@cl.on_chat_end
def on_chat_end():
    print("Chat session ended for Tanveer Hassan (CSC-22F-142).")
