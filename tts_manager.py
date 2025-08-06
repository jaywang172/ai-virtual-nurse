# robot_core/interaction/tts_manager.py
import asyncio
import subprocess
import wave
import numpy as np
import sounddevice as sd
from pathlib import Path

class TTSManager:
    """
    TTS 管理器 (subprocess 穩定版)
    - 透過直接呼叫 piper 命令列工具來合成語音，以獲得最佳穩定性。
    """
    def __init__(self, model_path: str):
        self.root_dir = Path(__file__).parent.parent.parent # 專案根目錄 (super-octo-robot)
        self.model_path = str(self.root_dir / model_path)
        
        self.is_initialized = Path(self.model_path).exists()
        if not self.is_initialized:
            print(f"❌ 錯誤：TTS模型檔案不存在 '{self.model_path}'")
        else:
            print(f"✅ TTS管理器已就緒，使用模型: '{self.model_path}'")

    async def speak(self, text: str):
        """合成語音並播放"""
        if not self.is_initialized:
            print("TTS 未初始化，無法說話。")
            return

        print(f"🗣️  小藥師正在說: '{text}'")
        output_filename = str(self.root_dir / "temp_tts_output.wav")
        
        command = [
            "piper",
            "--model", self.model_path,
            "--output_file", output_filename
        ]

        try:
            # 明確指定 subprocess 的工作目錄 (cwd) 為專案根目錄
            process = await asyncio.create_subprocess_exec(
                *command,
                stdin=asyncio.subprocess.PIPE,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
                cwd=self.root_dir
            )
            
            # 將要說的話，以 bytes 的形式寫入 stdin
            stdout, stderr = await process.communicate(input=text.encode('utf-8'))

            if process.returncode != 0:
                print(f"❌ Piper 命令列工具出錯 (返回碼: {process.returncode}):")
                print(f"   [Piper Stderr]:\n{stderr.decode()}")
                return

            # 讀取 piper 生成的檔案並播放
            with wave.open(output_filename, 'rb') as wf:
                samplerate = wf.getframerate()
                nframes = wf.getnframes()
                if nframes == 0:
                    print("⚠️ 警告: 合成的音訊檔案為空。")
                    return
                data = wf.readframes(nframes)
                audio_data = np.frombuffer(data, dtype=np.int16)
            
            loop = asyncio.get_event_loop()
            await loop.run_in_executor(None, self._play_audio, audio_data, samplerate)

        except Exception as e:
            print(f"❌ speak 函式執行出錯: {e}")

    def _play_audio(self, audio_data, samplerate):
        """使用 sounddevice 播放音訊數據"""
        print("🔊 正在播放...")
        sd.play(audio_data, samplerate)
        sd.wait()
        print("✅ 播放完畢。")