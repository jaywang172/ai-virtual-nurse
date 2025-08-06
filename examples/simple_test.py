#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TTS Manager - Simple Test Example
簡單測試範例

This is a simple example to test the TTS Manager functionality.
用於測試 TTS Manager 功能的簡單範例。
"""

import asyncio
import sys
from pathlib import Path

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent.parent))

try:
    from tts_manager import TTSManager
except ImportError as e:
    print(f"❌ 無法匯入 TTSManager: {e}")
    print("請確保您在正確的目錄中運行此腳本")
    sys.exit(1)


async def simple_tts_test():
    """Simple TTS test function"""
    print("🤖 TTS Manager 簡單測試")
    print("=" * 40)
    
    # Initialize TTS Manager
    print("📂 初始化 TTS Manager...")
    tts_manager = TTSManager(model_path="zh_TW-huilin-medium.onnx")
    
    if not tts_manager.is_initialized:
        print("❌ TTS 初始化失敗")
        print("請確保模型檔案存在: zh_TW-huilin-medium.onnx")
        print("\n💡 解決方案:")
        print("1. 下載模型檔案到 models/ 目錄")
        print("2. 或運行安裝腳本: ./install.sh")
        return
    
    print("✅ TTS Manager 初始化成功")
    
    # Test phrases
    test_phrases = [
        "您好，這是 TTS 系統測試",
        "我是虛擬護士小藥師",
        "語音合成功能正常運作",
        "測試完成，謝謝您"
    ]
    
    print(f"\n🗣️ 開始語音測試 ({len(test_phrases)} 個短語)...")
    
    for i, phrase in enumerate(test_phrases, 1):
        print(f"\n[{i}/{len(test_phrases)}] 正在說: '{phrase}'")
        
        try:
            await tts_manager.speak(phrase)
            print(f"✅ 短語 {i} 播放完成")
        except Exception as e:
            print(f"❌ 短語 {i} 播放失敗: {e}")
    
    print("\n🎉 測試完成！")


def interactive_test():
    """Interactive test mode"""
    print("🎤 互動測試模式")
    print("=" * 40)
    print("輸入文字進行語音合成測試")
    print("輸入 'quit' 或 'exit' 結束測試")
    print()
    
    async def interactive_loop():
        tts_manager = TTSManager(model_path="zh_TW-huilin-medium.onnx")
        
        if not tts_manager.is_initialized:
            print("❌ TTS 未初始化，無法進行互動測試")
            return
        
        print("✅ TTS 已準備就緒，開始互動測試...")
        
        while True:
            try:
                user_input = input("\n請輸入要合成的文字: ")
                
                if user_input.lower() in ['quit', 'exit', '退出']:
                    print("👋 測試結束")
                    break
                
                if not user_input.strip():
                    continue
                
                print(f"🗣️ 正在合成: '{user_input}'")
                await tts_manager.speak(user_input)
                print("✅ 播放完成")
                
            except KeyboardInterrupt:
                print("\n👋 測試被中斷")
                break
            except Exception as e:
                print(f"❌ 錯誤: {e}")
    
    asyncio.run(interactive_loop())


def performance_test():
    """Performance test"""
    print("⚡ 效能測試")
    print("=" * 40)
    
    import time
    
    async def perf_test():
        tts_manager = TTSManager(model_path="zh_TW-huilin-medium.onnx")
        
        if not tts_manager.is_initialized:
            print("❌ TTS 未初始化，無法進行效能測試")
            return
        
        test_texts = [
            "短",
            "中等長度的測試文字",
            "這是一個較長的測試文字，用來評估語音合成系統在處理較長文本時的效能表現"
        ]
        
        for i, text in enumerate(test_texts):
            print(f"\n📊 測試 {i+1}: {len(text)} 個字符")
            print(f"文字: '{text}'")
            
            start_time = time.time()
            await tts_manager.speak(text)
            end_time = time.time()
            
            duration = end_time - start_time
            chars_per_sec = len(text) / duration if duration > 0 else 0
            
            print(f"⏱️ 處理時間: {duration:.2f} 秒")
            print(f"🏃 處理速度: {chars_per_sec:.1f} 字符/秒")
    
    asyncio.run(perf_test())


def main():
    """Main function with command line options"""
    import argparse
    
    parser = argparse.ArgumentParser(description="TTS Manager 測試工具")
    parser.add_argument("--mode", choices=["simple", "interactive", "performance"], 
                        default="simple", help="測試模式")
    parser.add_argument("--model", default="zh_TW-huilin-medium.onnx", 
                        help="TTS 模型路徑")
    
    args = parser.parse_args()
    
    print(f"🚀 啟動 TTS 測試 (模式: {args.mode})")
    print(f"📁 使用模型: {args.model}")
    print()
    
    if args.mode == "simple":
        asyncio.run(simple_tts_test())
    elif args.mode == "interactive":
        interactive_test()
    elif args.mode == "performance":
        performance_test()


if __name__ == "__main__":
    main()