# chatbot_main.py
import asyncio
import os
from pathlib import Path
from dotenv import load_dotenv

# Configure Python path to find robot_core
import sys
sys.path.append(str(Path(__file__).parent))

from robot_core.ai.chatbot import Chatbot
from robot_core.interaction.tts_manager import TTSManager

async def main():
    """Main execution function: Initialize and enter interactive chat loop"""
    print("--- Starting Virtual Nurse Interactive Chat System ---")

    # 1. Load environment variables (.env)
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")

    # 2. Initialize Chatbot and TTSManager
    # Ensure you have a working Chinese model
    tts_manager = TTSManager(model_path="zh_TW-huilin-medium.onnx")
    chatbot = Chatbot(api_key=api_key)

    if not tts_manager.is_initialized:
        print("TTS initialization failed, program terminated.")
        return

    # 3. Play welcome message
    await tts_manager.speak("您好,我是小藥師,有什麼可以協助您的嗎？")

    # 4. Enter interactive chat loop
    print("\n--- Conversation Ready ---")
    print("Please enter your question below. Type 'quit' or 'exit' to end the conversation.")

    while True:
        try:
            user_input = await asyncio.to_thread(input, "您: ")

            if user_input.lower() in ['quit', 'exit']:
                break

            if not user_input:
                continue

            # Get response from LLM
            response_text = await chatbot.get_response(user_input)

            # Speak the response via TTS
            await tts_manager.speak(response_text)

        except (KeyboardInterrupt, EOFError):
            break

    # End program
    await tts_manager.speak("很高興為您服務,再見。")
    print("\n--- Conversation Ended ---")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")
