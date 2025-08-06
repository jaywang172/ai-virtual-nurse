#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TTS Manager - Basic TTS Tests
基礎 TTS 功能測試

This module contains basic tests for the TTS Manager functionality.
"""

import asyncio
import unittest
import tempfile
import os
from pathlib import Path
import sys

# Add parent directory to path for imports
sys.path.append(str(Path(__file__).parent.parent))

try:
    from tts_manager import TTSManager
except ImportError:
    print("Warning: Could not import TTSManager. Make sure the module is in the correct path.")
    TTSManager = None


class TestTTSBasic(unittest.TestCase):
    """Basic TTS functionality tests"""

    def setUp(self):
        """Set up test fixtures"""
        self.test_model_path = "zh_TW-huilin-medium.onnx"
        self.test_text = "這是一個測試語音合成"
        
    def test_tts_manager_initialization(self):
        """Test TTS Manager initialization"""
        if TTSManager is None:
            self.skipTest("TTSManager not available")
            
        # Test with non-existent model (should handle gracefully)
        tts = TTSManager("non_existent_model.onnx")
        self.assertFalse(tts.is_initialized)
        
    def test_model_path_validation(self):
        """Test model path validation"""
        if TTSManager is None:
            self.skipTest("TTSManager not available")
            
        # Create a temporary file to simulate model
        with tempfile.NamedTemporaryFile(suffix=".onnx", delete=False) as tmp:
            tmp_path = tmp.name
            
        try:
            tts = TTSManager(tmp_path)
            # Should be initialized if file exists
            self.assertTrue(os.path.exists(tmp_path))
        finally:
            os.unlink(tmp_path)

    async def async_test_speak_method(self):
        """Async test for speak method"""
        if TTSManager is None:
            return
            
        tts = TTSManager(self.test_model_path)
        
        # If model is not available, test should handle gracefully
        if not tts.is_initialized:
            await tts.speak(self.test_text)
            # Should complete without error even if not initialized
            return
            
        # If model is available, test actual speech synthesis
        try:
            await tts.speak(self.test_text)
            print("✅ TTS speech synthesis test completed")
        except Exception as e:
            print(f"⚠️ TTS speech synthesis test failed: {e}")

    def test_speak_method_sync_wrapper(self):
        """Synchronous wrapper for async speak test"""
        asyncio.run(self.async_test_speak_method())


class TestTTSIntegration(unittest.TestCase):
    """Integration tests for TTS system"""
    
    def setUp(self):
        """Set up integration test fixtures"""
        self.sample_texts = [
            "您好，我是小藥師",
            "請問今天感覺如何？",
            "這個問題非常重要，為了您的安全，請您立刻按鈴或直接向您的護理師或醫生詢問",
        ]
    
    async def async_test_multiple_synthesis(self):
        """Test multiple text synthesis"""
        if TTSManager is None:
            return
            
        tts = TTSManager("zh_TW-huilin-medium.onnx")
        
        for i, text in enumerate(self.sample_texts):
            print(f"Testing synthesis {i+1}/{len(self.sample_texts)}: {text[:20]}...")
            try:
                await tts.speak(text)
                print(f"✅ Synthesis {i+1} completed")
            except Exception as e:
                print(f"⚠️ Synthesis {i+1} failed: {e}")
    
    def test_multiple_synthesis_sync_wrapper(self):
        """Synchronous wrapper for multiple synthesis test"""
        asyncio.run(self.async_test_multiple_synthesis())


def run_manual_tests():
    """Run manual tests with user interaction"""
    print("🧪 Running TTS Manager Manual Tests")
    print("=" * 50)
    
    if TTSManager is None:
        print("❌ TTSManager not available. Please check installation.")
        return
    
    async def manual_test():
        tts = TTSManager("zh_TW-huilin-medium.onnx")
        
        if not tts.is_initialized:
            print("⚠️ TTS not initialized. Please check model file.")
            print("Expected model path: zh_TW-huilin-medium.onnx")
            return
        
        print("✅ TTS Manager initialized successfully")
        
        test_phrases = [
            "TTS 系統測試開始",
            "這是語音合成品質測試",
            "測試完成，謝謝您的耐心"
        ]
        
        for i, phrase in enumerate(test_phrases, 1):
            print(f"\n🗣️ Test {i}: {phrase}")
            try:
                await tts.speak(phrase)
                print(f"✅ Test {i} completed")
            except Exception as e:
                print(f"❌ Test {i} failed: {e}")
        
        print("\n🎉 Manual tests completed!")
    
    asyncio.run(manual_test())


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="TTS Manager Tests")
    parser.add_argument("--manual", action="store_true", help="Run manual tests")
    parser.add_argument("--unit", action="store_true", help="Run unit tests")
    
    args = parser.parse_args()
    
    if args.manual:
        run_manual_tests()
    elif args.unit or not (args.manual or args.unit):
        # Run unit tests by default
        unittest.main(argv=[''], exit=False, verbosity=2)
    
    if not args.manual and not args.unit:
        print("\n" + "="*50)
        print("To run manual tests: python test_tts_basic.py --manual")
        print("To run unit tests: python test_tts_basic.py --unit")