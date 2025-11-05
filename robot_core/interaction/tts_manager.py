# robot_core/interaction/tts_manager.py
import asyncio
import subprocess
import wave
import numpy as np
import sounddevice as sd
from pathlib import Path

class TTSManager:
    """
    TTS Manager (subprocess stable version)
    - Uses direct piper command-line tool for speech synthesis to achieve optimal stability.
    """
    def __init__(self, model_path: str):
        self.root_dir = Path(__file__).parent.parent.parent # Project root directory
        self.model_path = str(self.root_dir / model_path)

        self.is_initialized = Path(self.model_path).exists()
        if not self.is_initialized:
            print(f"Error: TTS model file not found at '{self.model_path}'")
        else:
            print(f"TTS Manager initialized successfully, using model: '{self.model_path}'")

    async def speak(self, text: str):
        """Synthesize speech and play audio"""
        if not self.is_initialized:
            print("TTS not initialized, cannot speak.")
            return

        print(f"Synthesizing speech: '{text}'")
        output_filename = str(self.root_dir / "temp_tts_output.wav")

        command = [
            "piper",
            "--model", self.model_path,
            "--output_file", output_filename
        ]

        try:
            # Explicitly specify subprocess working directory (cwd) as project root
            process = await asyncio.create_subprocess_exec(
                *command,
                stdin=asyncio.subprocess.PIPE,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
                cwd=self.root_dir
            )

            # Write text to stdin as bytes
            stdout, stderr = await process.communicate(input=text.encode('utf-8'))

            if process.returncode != 0:
                print(f"Piper command-line tool error (return code: {process.returncode}):")
                print(f"   [Piper Stderr]:\n{stderr.decode()}")
                return

            # Read generated file and play
            with wave.open(output_filename, 'rb') as wf:
                samplerate = wf.getframerate()
                nframes = wf.getnframes()
                if nframes == 0:
                    print("Warning: Generated audio file is empty.")
                    return
                data = wf.readframes(nframes)
                audio_data = np.frombuffer(data, dtype=np.int16)

            loop = asyncio.get_event_loop()
            await loop.run_in_executor(None, self._play_audio, audio_data, samplerate)

        except Exception as e:
            print(f"Error in speak function: {e}")

    def _play_audio(self, audio_data, samplerate):
        """Play audio data using sounddevice"""
        print("Playing audio...")
        sd.play(audio_data, samplerate)
        sd.wait()
        print("Playback complete.")
