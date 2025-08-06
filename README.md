# 🤖 智慧醫療護士 TTS 系統 | AI Virtual Nurse with TTS

<div align="center">

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Raspberry Pi](https://img.shields.io/badge/Raspberry%20Pi-5-red.svg)
![TTS Engine](https://img.shields.io/badge/TTS-Piper-green.svg)
![Status](https://img.shields.io/badge/status-production%20ready-brightgreen.svg)

*基於樹莓派5的高品質、低延遲、離線中文語音合成系統*

[🚀 快速開始](#-快速開始) • [🏗️ 系統架構](#️-系統架構) • [🔧 故障排除](#-故障排除指南) • [📚 API文檔](#-api文檔)

</div>

---

## 📋 目錄

- [🎯 專案概述](#-專案概述)
- [✨ 核心特性](#-核心特性)
- [🏗️ 系統架構](#️-系統架構)
- [📋 系統需求](#-系統需求)
- [🚀 快速開始](#-快速開始)
- [🔧 詳細安裝指南](#-詳細安裝指南)
- [💡 使用指南](#-使用指南)
- [🔧 故障排除指南](#-故障排除指南)
- [📚 API文檔](#-api文檔)
- [🧪 測試](#-測試)
- [📖 最佳實踐](#-最佳實踐)
- [🤝 貢獻指南](#-貢獻指南)
- [📄 授權條款](#-授權條款)

---

## 🎯 專案概述

本專案為基於樹莓派5的「智慧醫療護士」系統，整合了高品質的離線中文TTS（文字轉語音）引擎。系統採用 **Piper-TTS** 作為核心語音合成引擎，配合 **Google Gemini** 大語言模型，打造出一個能夠提供自然對話體驗的虛擬護士助手。

### 🎯 設計目標

- **🏥 醫療場景專用**：專為醫院病房、居家照護等醫療環境設計
- **🔒 離線運作**：關鍵語音功能完全離線，保障病患隱私
- **⚡ 低延遲響應**：針對邊緣設備優化，響應時間 < 2秒
- **🎙️ 高品質語音**：接近真人的中文語音合成效果
- **🛡️ 安全可靠**：嚴格的醫療安全守則，絕不提供醫療建議

---

## ✨ 核心特性

### 🗣️ 語音合成引擎
- **離線 TTS**：基於 Piper-TTS，完全離線運作
- **多語言支援**：支援繁體中文、簡體中文模型
- **高品質音質**：48kHz採樣率，接近真人語音
- **低資源消耗**：適合樹莓派等邊緣設備

### 🤖 AI 對話系統
- **專業角色設定**：虛擬護士「小藥師」人格化設計
- **安全對話**：內建醫療安全守則，自動轉介機制
- **智慧回應**：基於 Google Gemini 的自然語言理解
- **情感關懷**：溫暖、耐心的對話風格

### 🔧 系統特性
- **異步架構**：基於 asyncio 的高效能並發處理
- **模組化設計**：清晰的程式碼結構，易於維護擴展
- **錯誤恢復**：完善的異常處理和自動恢復機制
- **詳細日誌**：完整的操作記錄和除錯資訊

---

## 🏗️ 系統架構

```mermaid
graph TD
    A[使用者輸入] --> B[Chatbot Main]
    B --> C[AI Chatbot]
    B --> D[TTS Manager]
    
    C --> E[Google Gemini API]
    C --> F[System Prompts]
    
    D --> G[Piper TTS Engine]
    D --> H[Audio Processing]
    
    G --> I[語音合成]
    H --> J[SoundDevice 播放]
    
    E --> K[生成回應]
    K --> D
    I --> J
    
    style A fill:#e1f5fe
    style B fill:#fff3e0
    style C fill:#f3e5f5
    style D fill:#e8f5e8
    style E fill:#fce4ec
    style G fill:#fff8e1
```

### 🧩 核心組件

| 組件 | 功能 | 技術棧 |
|------|------|--------|
| **Chatbot Main** | 主程式入口、對話協調 | asyncio, Python 3.8+ |
| **AI Chatbot** | 自然語言處理、回應生成 | Google Gemini API |
| **TTS Manager** | 語音合成管理、音訊播放 | Piper-TTS, SoundDevice |
| **Prompts** | 系統提示詞、角色設定 | 醫療安全守則 |

---

## 📋 系統需求

### 🖥️ 硬體需求

#### 最低需求
- **處理器**：ARM64 (樹莓派4) 或 x86_64
- **記憶體**：2GB RAM
- **儲存空間**：8GB 可用空間
- **音訊輸出**：3.5mm耳機孔或藍牙喇叭

#### 建議需求
- **處理器**：樹莓派5 (4核心)
- **記憶體**：4GB+ RAM
- **儲存空間**：16GB+ SSD
- **音訊輸出**：高品質藍牙喇叭

### 💻 軟體環境

- **作業系統**：Ubuntu 22.04+ / Raspberry Pi OS
- **Python**：3.8+
- **音訊系統**：ALSA + PulseAudio/PipeWire
- **網路連線**：用於 Gemini API（TTS 功能離線運作）

---

## 🚀 快速開始

### 1️⃣ 一鍵安裝腳本

```bash
# 下載安裝腳本
curl -sSL https://raw.githubusercontent.com/yourusername/tts_manager/main/install.sh | bash

# 或手動安裝
git clone https://github.com/yourusername/tts_manager.git
cd tts_manager
chmod +x install.sh
./install.sh
```

### 2️⃣ 設定環境變數

```bash
# 建立環境變數檔案
cp .env.example .env

# 編輯 API 金鑰
nano .env
```

```env
# .env 檔案內容
GEMINI_API_KEY=your_google_gemini_api_key_here
```

### 3️⃣ 啟動系統

```bash
# 啟動虛擬護士系統
python chatbot_main.py
```

🎉 **恭喜！** 您的虛擬護士「小藥師」已經準備就緒！

---

## 🔧 詳細安裝指南

### 🐍 Python 環境設置

```bash
# 1. 更新系統套件
sudo apt update && sudo apt upgrade -y

# 2. 安裝 Python 和必要套件
sudo apt install python3 python3-pip python3-venv git -y

# 3. 建立虛擬環境
python3 -m venv tts_env
source tts_env/bin/activate

# 4. 升級 pip
pip install --upgrade pip
```

### 📦 安裝依賴套件

```bash
# 安裝 Python 套件
pip install -r requirements.txt

# 或手動安裝核心套件
pip install google-generativeai python-dotenv numpy sounddevice asyncio
```

### 🎵 音訊系統設置

#### 安裝 Piper-TTS

```bash
# 方法1：使用 pip 安裝
pip install piper-tts

# 方法2：從官方下載預編譯版本
wget https://github.com/rhasspy/piper/releases/latest/download/piper_linux_aarch64.tar.gz
tar -xzf piper_linux_aarch64.tar.gz
sudo cp piper/piper /usr/local/bin/
```

#### 設置音訊輸出

```bash
# 安裝音訊工具
sudo apt install alsa-utils pulseaudio pavucontrol -y

# 建立 ALSA 設定檔案
cat > ~/.asoundrc << 'EOF'
pcm.!default {
    type pulse
}
ctl.!default {
    type pulse
}
EOF

# 重啟音訊服務
pulseaudio --kill
pulseaudio --start
```

### 🗣️ 下載語音模型

```bash
# 建立模型目錄
mkdir -p models

# 下載繁體中文模型
wget -O models/zh_TW-huilin-medium.onnx \
  https://huggingface.co/rhasspy/piper-voices/resolve/main/zh/zh_TW/huilin/medium/zh_TW-huilin-medium.onnx

wget -O models/zh_TW-huilin-medium.onnx.json \
  https://huggingface.co/rhasspy/piper-voices/resolve/main/zh/zh_TW/huilin/medium/zh_TW-huilin-medium.onnx.json

# 或下載簡體中文模型
wget -O models/zh_CN-huayan-medium.onnx \
  https://huggingface.co/rhasspy/piper-voices/resolve/main/zh/zh_CN/huayan/medium/zh_CN-huayan-medium.onnx
```

---

## 💡 使用指南

### 🏃‍♂️ 基本使用

```bash
# 啟動系統
python chatbot_main.py

# 系統會自動：
# 1. 初始化 TTS 引擎
# 2. 載入 AI 模型
# 3. 播放歡迎語音
# 4. 進入對話模式
```

### 💬 對話範例

```
您好，我是小藥師，有什麼可以協助您的嗎？

您: 我今天感覺有點不舒服
小藥師: 聽到您這麼說我很關心，不過關於身體不適的問題，為了您的安全，請您立刻按鈴或直接向您的護理師或醫生詢問，他們才能給您最專業、最即時的幫助。

您: 我今天心情不太好
小藥師: 聽到您這麼說，我能理解住院的日子有時候確實會讓人覺得沉悶。您願意跟我多說一些嗎？或許我可以幫您找一些讓心情放鬆的方法。
```

### 🛠️ 進階配置

#### 自訂語音模型

```python
# 在 chatbot_main.py 中修改模型路徑
tts_manager = TTSManager(model_path="你的模型路徑.onnx")
```

#### 調整 AI 設定

```python
# 在 chatbot.py 中更改模型
chatbot = Chatbot(api_key=api_key, model_name='gemini-1.5-pro')
```

#### 自訂系統提示

```python
# 編輯 prompts.py 中的 SYSTEM_PROMPT
SYSTEM_PROMPT = """
你的自訂護士角色設定...
"""
```

---

## 🔧 故障排除指南

> 📚 **參考文獻**：本章節基於實際除錯經驗撰寫，詳細記錄了從軟體到硬體的各種問題解決方案。

### 🚨 常見問題快速診斷

| 症狀 | 可能原因 | 快速檢查 |
|------|----------|----------|
| 🔇 無聲音輸出 | 音訊路由問題 | `aplay -l` 檢查設備 |
| 💥 EOFError | 音訊格式不匹配 | 檢查 wave 模組使用 |
| 🚫 JSONDecodeError | 模型相容性問題 | 嘗試其他模型檔案 |
| 🐌 回應緩慢 | 資源不足 | 檢查 CPU/記憶體使用率 |

### 🔧 問題一：EOFError - 音訊格式不匹配

#### 症狀描述
```
EOFError: 檔案結尾錯誤
- 使用 wave.open() 讀取 piper 輸出時發生
- 程式運行正常但無法播放音訊
```

#### 🔍 問題分析
Piper-TTS 的 `synthesize()` 方法產生的是純 PCM 音訊數據，缺少 WAV 檔案標頭，導致 Python `wave` 模組無法正確解析。

#### ✅ 解決方案

**方案 A：直接使用原始音訊數據**
```python
# ❌ 錯誤做法
with wave.open(buffer, 'rb') as wf:
    data = wf.readframes(wf.getnframes())

# ✅ 正確做法
audio_bytes = buffer.getvalue()
audio_data = np.frombuffer(audio_bytes, dtype=np.int16)
sd.play(audio_data, samplerate=22050)
```

**方案 B：使用命令列工具**
```python
# 透過 subprocess 呼叫 piper 命令列
command = ["piper", "--model", model_path, "--output_file", output_file]
process = await asyncio.create_subprocess_exec(*command, stdin=PIPE)
```

### 🔇 問題二：「無聲的成功」- 音訊路由問題

#### 症狀描述
```
✅ TTS 初始化成功
✅ 語音合成完成
✅ 播放指令執行完畢
🔇 但是沒有任何聲音輸出
```

#### 🔍 問題分析
GUI 應用程式（如瀏覽器）可以正常播放聲音，但命令列應用程式無聲，表示 **ALSA 與高階音訊服務器路由不一致**。

#### ✅ 解決方案

**步驟 1：診斷音訊設備**
```bash
# 檢查 ALSA 可見設備
aplay -l

# 測試不同設備
aplay -D hw:0,0 test.wav  # HDMI
aplay -D hw:1,0 test.wav  # 3.5mm 耳機孔
```

**步驟 2：設置 ALSA 橋接**
```bash
# 建立 ~/.asoundrc 設定檔
cat > ~/.asoundrc << 'EOF'
pcm.!default {
    type pulse
}
ctl.!default {
    type pulse
}
EOF

# 重啟音訊系統
pulseaudio --kill && pulseaudio --start
```

**步驟 3：圖形化音訊控制（最終手段）**
```bash
# 安裝 PulseAudio 控制器
sudo apt install pavucontrol

# 運行程式時開啟控制器
pavucontrol &
python chatbot_main.py

# 在 pavucontrol 的「播放」分頁中手動路由音訊
```

**步驟 4：藍牙音訊設置**
```bash
# 藍牙工具
sudo apt install bluez bluez-tools

# 連接藍牙設備
bluetoothctl
> scan on
> pair XX:XX:XX:XX:XX:XX
> connect XX:XX:XX:XX:XX:XX

# 設定為預設輸出
pactl set-default-sink bluez_sink.XX_XX_XX_XX_XX_XX.a2dp_sink
```

### 🚫 問題三：JSONDecodeError - 模型相容性問題

#### 症狀描述
```
JSONDecodeError: Expecting value: line 1 column 1
- 在 PiperVoice.load() 階段發生
- 英文模型正常，特定中文模型失敗
```

#### 🔍 問題分析
特定模型檔案與樹莓派5的 ARM64 架構或 ONNX Runtime 版本不相容。

#### ✅ 解決方案

**步驟 1：驗證模型檔案**
```bash
# 檢查檔案完整性
ls -la models/
file models/*.onnx
cat models/*.json | head -5
```

**步驟 2：測試不同模型**
```bash
# 測試模型載入
piper --model models/zh_TW-huilin-medium.onnx --output_file test.wav
echo "測試語音" | piper --model models/zh_TW-huilin-medium.onnx --output_file test.wav
```

**步驟 3：更換相容模型**
```python
# 嘗試不同的中文模型
compatible_models = [
    "zh_TW-huilin-medium.onnx",    # 繁體中文
    "zh_CN-xiaoxiao-medium.onnx",  # 簡體中文（女聲）
    "zh_CN-changyang-medium.onnx"  # 簡體中文（男聲）
]
```

### ⚡ 問題四：系統效能優化

#### 症狀描述
```
🐌 語音合成響應緩慢（>5秒）
💾 記憶體使用率過高
🔥 CPU 溫度過高
```

#### ✅ 解決方案

**記憶體優化**
```python
# 在 TTS Manager 中實現模型快取
class TTSManager:
    def __init__(self, model_path: str):
        self._model_cache = None
        self.model_path = model_path
    
    def _load_model(self):
        if self._model_cache is None:
            self._model_cache = PiperVoice.load(self.model_path)
        return self._model_cache
```

**CPU 優化**
```bash
# 設定 CPU 調速器
echo performance | sudo tee /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor

# 限制並發處理
export OMP_NUM_THREADS=2
```

**儲存優化**
```bash
# 使用 RAM 磁碟存放暫存檔案
sudo mkdir /mnt/ramdisk
sudo mount -t tmpfs -o size=100M tmpfs /mnt/ramdisk
```

### 🔄 問題五：異步處理錯誤

#### 症狀描述
```
RuntimeError: This event loop is already running
asyncio.InvalidStateError: Operation is not allowed in this state
```

#### ✅ 解決方案

```python
# 正確的異步模式
async def main():
    tts_manager = TTSManager(model_path)
    
    while True:
        user_input = await asyncio.to_thread(input, "您: ")
        response = await chatbot.get_response(user_input)
        await tts_manager.speak(response)

# 執行方式
if __name__ == "__main__":
    asyncio.run(main())
```

---

## 📚 API文檔

### 🤖 TTSManager 類別

#### 初始化
```python
tts_manager = TTSManager(model_path="zh_TW-huilin-medium.onnx")
```

**參數**
- `model_path` (str): TTS 模型檔案路徑

**屬性**
- `is_initialized` (bool): 初始化狀態
- `model_path` (str): 模型檔案完整路徑

#### speak() 方法
```python
await tts_manager.speak("您好，我是小藥師")
```

**參數**
- `text` (str): 要合成的文字內容

**返回值**
- None

**異常**
- `FileNotFoundError`: 模型檔案不存在
- `subprocess.CalledProcessError`: Piper 執行失敗

### 🗣️ Chatbot 類別

#### 初始化
```python
chatbot = Chatbot(api_key="your_api_key", model_name="gemini-1.5-flash")
```

**參數**
- `api_key` (str): Google Gemini API 金鑰
- `model_name` (str): 模型名稱，預設 "gemini-1.5-flash"

#### get_response() 方法
```python
response = await chatbot.get_response("使用者問題")
```

**參數**
- `user_query` (str): 使用者輸入的問題

**返回值**
- `str`: AI 生成的回應文字

**異常**
- `ValueError`: API 金鑰未設定
- `Exception`: API 呼叫失敗

### 🔧 系統提示詞

系統提示詞定義了 AI 護士的行為準則：

```python
from prompts import SYSTEM_PROMPT

# 核心安全守則
SAFETY_RULES = [
    "絕不提供醫療建議",
    "立即轉介專業人員", 
    "使用標準轉介說法"
]
```

---

## 🧪 測試

### 🔍 單元測試

```bash
# 運行完整測試套件
python -m pytest tests/ -v

# 測試 TTS 功能
python -m pytest tests/test_tts.py -v

# 測試 Chatbot 功能  
python -m pytest tests/test_chatbot.py -v
```

### 🎯 功能測試

#### TTS 引擎測試
```python
# tests/test_tts_basic.py
import asyncio
from tts_manager import TTSManager

async def test_tts_basic():
    tts = TTSManager("zh_TW-huilin-medium.onnx")
    assert tts.is_initialized == True
    
    # 測試語音合成
    await tts.speak("這是一個測試")
    print("✅ TTS 基本功能測試通過")

if __name__ == "__main__":
    asyncio.run(test_tts_basic())
```

#### AI 回應測試
```python
# tests/test_chatbot_safety.py
import asyncio
from chatbot import Chatbot

async def test_safety_responses():
    chatbot = Chatbot(api_key="test_key")
    
    # 測試醫療問題轉介
    medical_query = "我可以多吃一顆止痛藥嗎？"
    response = await chatbot.get_response(medical_query)
    
    assert "護理師或醫生" in response
    print("✅ 安全轉介機制測試通過")

if __name__ == "__main__":
    asyncio.run(test_safety_responses())
```

### 🔊 音訊系統測試

```bash
# 測試腳本
cat > audio_test.sh << 'EOF'
#!/bin/bash
echo "🔊 測試音訊系統..."

# 1. 測試 ALSA
echo "1. 測試 ALSA 播放..."
speaker-test -t wav -c 2 -l 1

# 2. 測試 PulseAudio
echo "2. 測試 PulseAudio..."
paplay /usr/share/sounds/alsa/Front_Left.wav

# 3. 測試 Piper TTS
echo "3. 測試 Piper TTS..."
echo "測試語音合成" | piper --model zh_TW-huilin-medium.onnx --output_file test.wav
aplay test.wav

echo "✅ 音訊測試完成"
EOF

chmod +x audio_test.sh
./audio_test.sh
```

### 📊 效能測試

```python
# tests/performance_test.py
import time
import asyncio
from tts_manager import TTSManager

async def measure_tts_latency():
    tts = TTSManager("zh_TW-huilin-medium.onnx")
    
    test_texts = [
        "短文字測試",
        "這是一個中等長度的文字測試，用來評估語音合成的效能",
        "這是一個比較長的文字測試內容，包含了更多的中文字符，用來評估在處理較長文本時的語音合成效能和響應時間"
    ]
    
    for i, text in enumerate(test_texts):
        start_time = time.time()
        await tts.speak(text)
        end_time = time.time()
        
        print(f"測試 {i+1}: {len(text)} 字符")
        print(f"響應時間: {end_time - start_time:.2f} 秒")
        print(f"每秒字符數: {len(text)/(end_time - start_time):.1f}")
        print("-" * 40)

if __name__ == "__main__":
    asyncio.run(measure_tts_latency())
```

---

## 📖 最佳實踐

### 🏥 醫療場景部署

#### 隱私保護
```python
# 實施數據加密
class SecureTTSManager(TTSManager):
    def __init__(self, model_path: str, encrypt_temp_files=True):
        super().__init__(model_path)
        self.encrypt_temp_files = encrypt_temp_files
    
    async def speak(self, text: str):
        # 加密敏感文字內容
        if self.contains_sensitive_info(text):
            text = self.anonymize_text(text)
        await super().speak(text)
```

#### 離線優先策略
```python
# 離線優先的 AI 回應
class OfflineFirstChatbot(Chatbot):
    def __init__(self, api_key: str, offline_responses: dict):
        super().__init__(api_key)
        self.offline_responses = offline_responses
    
    async def get_response(self, user_query: str):
        # 優先使用離線回應
        for keyword in self.offline_responses:
            if keyword in user_query.lower():
                return self.offline_responses[keyword]
        
        # 網路不可用時的備案
        try:
            return await super().get_response(user_query)
        except:
            return "抱歉，我需要網路連線才能回答這個問題。請聯繫護理人員。"
```

### ⚡ 效能優化

#### 模型預載與快取
```python
# 單例模式的模型管理
class ModelManager:
    _instance = None
    _models = {}
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def load_model(self, model_path: str):
        if model_path not in self._models:
            self._models[model_path] = PiperVoice.load(model_path)
        return self._models[model_path]
```

#### 音訊串流優化
```python
# 分段處理長文本
class StreamingTTSManager(TTSManager):
    async def speak_long_text(self, text: str, chunk_size=100):
        sentences = self.split_into_sentences(text, chunk_size)
        
        for sentence in sentences:
            await self.speak(sentence)
            # 小延遲確保自然停頓
            await asyncio.sleep(0.3)
```

### 🛡️ 錯誤處理

#### 健壯的異常處理
```python
# 多層次錯誤恢復
class RobustTTSManager(TTSManager):
    def __init__(self, model_path: str, fallback_models: list):
        self.fallback_models = fallback_models
        self.current_model_index = 0
        super().__init__(model_path)
    
    async def speak(self, text: str):
        for attempt in range(3):  # 最多重試3次
            try:
                await super().speak(text)
                return
            except Exception as e:
                if attempt < 2:  # 不是最後一次嘗試
                    await self.switch_to_fallback_model()
                else:
                    # 最終備案：純文字輸出
                    print(f"💬 小藥師說：{text}")
```

### 📱 使用者體驗

#### 優雅的對話管理
```python
# 對話狀態管理
class ConversationManager:
    def __init__(self):
        self.conversation_history = []
        self.user_preferences = {}
    
    def add_exchange(self, user_input: str, ai_response: str):
        self.conversation_history.append({
            'timestamp': time.time(),
            'user': user_input,
            'ai': ai_response
        })
    
    def get_context_aware_prompt(self, current_input: str):
        # 基於對話歷史提供上下文
        recent_context = self.conversation_history[-3:]  # 最近3輪對話
        return self.build_contextual_prompt(recent_context, current_input)
```

---

## 🤝 貢獻指南

### 🔧 開發環境設置

```bash
# 1. Fork 專案並 clone
git clone https://github.com/yourusername/tts_manager.git
cd tts_manager

# 2. 建立開發分支
git checkout -b feature/your-feature-name

# 3. 設置開發環境
python -m venv dev_env
source dev_env/bin/activate
pip install -r requirements-dev.txt

# 4. 安裝 pre-commit hooks
pre-commit install
```

### 📝 程式碼規範

```python
# 使用 Black 格式化程式碼
black . --line-length=88

# 使用 isort 排序 import
isort . --profile=black

# 使用 flake8 檢查語法
flake8 . --max-line-length=88 --extend-ignore=E203
```

### 🧪 測試要求

```bash
# 運行測試
pytest tests/ --cov=. --cov-report=html

# 確保測試覆蓋率 > 80%
coverage report --fail-under=80
```

### 📋 提交檢查清單

- [ ] 程式碼通過所有測試
- [ ] 新功能包含單元測試
- [ ] 更新相關文檔
- [ ] 遵循程式碼風格規範
- [ ] 提交訊息清晰明確

### 🎯 貢獻重點領域

1. **🌐 多語言支援**：新增其他語言的 TTS 模型
2. **🔊 音訊效果**：音量正規化、音效增強
3. **🤖 AI 優化**：提示詞優化、安全機制改進
4. **📱 介面改善**：Web UI、行動應用程式
5. **🏥 醫療功能**：病歷整合、用藥提醒

---

## 🚀 未來發展規劃

### 📋 開發路線圖

#### v2.0 - 智慧對話增強
- [ ] 多輪對話上下文記憶
- [ ] 情感識別與回應
- [ ] 個人化對話風格
- [ ] 語音指令識別 (ASR)

#### v2.1 - 醫療專業化
- [ ] 醫療知識庫整合
- [ ] 用藥提醒系統
- [ ] 生理數據監控介面
- [ ] 緊急情況自動警報

#### v2.2 - 平台擴展
- [ ] Web 管理介面
- [ ] 行動應用程式
- [ ] 雲端同步功能
- [ ] 多設備協作

#### v3.0 - 企業級部署
- [ ] 容器化部署 (Docker/Kubernetes)
- [ ] 負載平衡與高可用性
- [ ] 進階安全認證
- [ ] 合規性報告系統

### 🔬 技術創新方向

- **邊緣 AI 優化**：更小、更快的模型
- **即時語音處理**：延遲 < 500ms
- **多模態互動**：文字 + 語音 + 手勢
- **聯邦學習**：隱私保護的模型改進

---

## 📞 支援與社群

### 🆘 取得幫助

- **📖 文檔**：[完整文檔](https://yourusername.github.io/tts_manager)
- **🐛 Bug 回報**：[GitHub Issues](https://github.com/yourusername/tts_manager/issues)
- **💬 討論**：[GitHub Discussions](https://github.com/yourusername/tts_manager/discussions)
- **📧 Email**：your.email@example.com

### 🌟 貢獻者

感謝所有為本專案做出貢獻的開發者：

<a href="https://github.com/yourusername/tts_manager/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=yourusername/tts_manager" />
</a>

### 🏆 特別感謝

- **Piper-TTS 團隊**：提供優秀的開源 TTS 引擎
- **Google AI**：Gemini API 支援
- **樹莓派基金會**：硬體平台支援
- **開源社群**：各種工具與函式庫

---

## 📄 授權條款

本專案採用 [MIT License](LICENSE) 開源授權。

```
MIT License

Copyright (c) 2024 TTS Manager Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 📊 專案統計

![GitHub stars](https://img.shields.io/github/stars/yourusername/tts_manager?style=social)
![GitHub forks](https://img.shields.io/github/forks/yourusername/tts_manager?style=social)
![GitHub issues](https://img.shields.io/github/issues/yourusername/tts_manager)
![GitHub last commit](https://img.shields.io/github/last-commit/yourusername/tts_manager)
![Lines of code](https://img.shields.io/tokei/lines/github/yourusername/tts_manager)

---

<div align="center">

**🌟 如果這個專案對您有幫助，請給我們一個 Star！**

Made with ❤️ for healthcare innovation

[⬆️ 回到頂部](#-智慧醫療護士-tts-系統--ai-virtual-nurse-with-tts)

</div>