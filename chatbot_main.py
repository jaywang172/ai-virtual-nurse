# chatbot_main.py
import asyncio
import os
from pathlib import Path
from dotenv import load_dotenv

# 設定 Python 路徑，讓它可以找到 robot_core
import sys
sys.path.append(str(Path(__file__).parent))

from robot_core.ai.chatbot import Chatbot
from robot_core.interaction.tts_manager import TTSManager

async def main():
    """主執行函式：初始化並進入互動聊天迴圈"""
    print("--- 啟動虛擬護士互動聊天程式 ---")
    
    # 1. 載入環境變數 (.env)
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")

    # 2. 初始化 Chatbot 和 TTSManager
    # 確保您有一個可以正常運作的中文模型
    tts_manager = TTSManager(model_path="zh_TW-huilin-medium.onnx") 
    chatbot = Chatbot(api_key=api_key)

    if not tts_manager.is_initialized:
        print("TTS 初始化失敗，程式中止。")
        return

    # 3. 播放歡迎語
    await tts_manager.speak("您好，我是小藥師，有什麼可以協助您的嗎？")

    # 4. 進入互動聊天迴圈
    print("\n--- 對話已就緒 ---")
    print("請在下方輸入您的問題，輸入 'quit' 或 'exit' 即可結束對話。")
    
    while True:
        try:
            user_input = await asyncio.to_thread(input, "您: ")
            
            if user_input.lower() in ['quit', 'exit']:
                break
            
            if not user_input:
                continue
            
            # 從 LLM 獲取回覆
            response_text = await chatbot.get_response(user_input)
            
            # 透過 TTS 說出回覆
            await tts_manager.speak(response_text)

        except (KeyboardInterrupt, EOFError):
            break

    # 結束程式
    await tts_manager.speak("很高興為您服務，再見。")
    print("\n--- 對話結束 ---")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n程式被使用者中斷。")