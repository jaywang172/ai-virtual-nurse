# robot_core/ai/chatbot.py
import os
import google.generativeai as genai
from .prompts import SYSTEM_PROMPT

class Chatbot:
    def __init__(self, api_key: str, model_name='gemini-1.5-flash'):
        if not api_key:
            raise ValueError("Gemini API Key is not set!")
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(model_name)
        print(f"Chatbot initialized successfully, using model: {model_name}")

    async def get_response(self, user_query: str) -> str:
        print(f"User query: '{user_query}'")
        full_prompt = f"{SYSTEM_PROMPT}\n\n使用者: \"{user_query}\"\n你:"

        try:
            response = await self.model.generate_content_async(full_prompt)

            if not response.candidates:
                print("Warning: LLM response blocked by safety settings.")
                return "抱歉,我無法回答這個問題。為了您的安全,請諮詢您的護理師或醫生。"

            return response.text.strip()
        except Exception as e:
            print(f"Error calling LLM API: {e}")
            return "抱歉,我的大腦暫時離線了,請稍後再試。"
