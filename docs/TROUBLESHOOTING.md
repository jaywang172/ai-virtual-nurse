# 🔧 TTS Manager 故障排除指南

> 基於真實除錯經驗的完整故障排除文檔

## 📋 快速診斷表

| 症狀 | 常見原因 | 快速檢查指令 | 解決方案連結 |
|------|----------|-------------|------------|
| 🔇 無聲音輸出 | 音訊路由問題 | `aplay -l` | [音訊路由問題](#音訊路由問題) |
| 💥 EOFError | 音訊格式錯誤 | 檢查 wave 模組使用 | [EOFError 修復](#eoferror-修復) |
| 🚫 JSONDecodeError | 模型相容性 | `file model.onnx` | [模型相容性](#模型相容性問題) |
| 🐌 回應緩慢 | 資源不足 | `htop`, `free -h` | [效能優化](#效能優化) |
| 🌐 API 錯誤 | 網路/金鑰問題 | `curl -I google.com` | [API 問題](#api-連線問題) |

---

## 🔊 音訊系統問題

### 症狀：「無聲的成功」

**描述**：程式運行無錯誤，但沒有聲音輸出

#### 🔍 診斷步驟

```bash
# 1. 檢查音訊設備
aplay -l

# 2. 測試系統音訊
speaker-test -t wav -c 2 -l 1

# 3. 檢查 PulseAudio 狀態
pulseaudio --check

# 4. 查看音訊進程
ps aux | grep pulse
```

#### ✅ 解決方案

**步驟 1：設置 ALSA 橋接**
```bash
cat > ~/.asoundrc << 'EOF'
pcm.!default {
    type pulse
}
ctl.!default {
    type pulse
}
EOF
```

**步驟 2：重啟音訊服務**
```bash
pulseaudio --kill
sleep 2
pulseaudio --start
```

**步驟 3：使用圖形化控制**
```bash
# 安裝音訊控制器
sudo apt install pavucontrol

# 在運行程式時開啟控制器
pavucontrol &
python chatbot_main.py
```

### 藍牙音訊設置

```bash
# 藍牙工具安裝
sudo apt install bluez bluez-tools

# 連接藍牙設備
bluetoothctl
> scan on
> pair XX:XX:XX:XX:XX:XX
> connect XX:XX:XX:XX:XX:XX

# 設為預設音訊輸出
pactl set-default-sink bluez_sink.XX_XX_XX_XX_XX_XX.a2dp_sink
```

---

## 💻 程式碼錯誤

### EOFError 修復

**問題描述**：使用 `wave.open()` 讀取 piper 輸出時發生 EOFError

#### 🔍 錯誤原因
Piper 產生的是純 PCM 音訊數據，缺少 WAV 檔案標頭

#### ✅ 解決方案

**錯誤做法：**
```python
# ❌ 這會導致 EOFError
with wave.open(buffer, 'rb') as wf:
    data = wf.readframes(wf.getnframes())
```

**正確做法：**
```python
# ✅ 直接處理原始音訊數據
audio_bytes = buffer.getvalue()
audio_data = np.frombuffer(audio_bytes, dtype=np.int16)
sd.play(audio_data, samplerate=22050)
```

### 異步處理錯誤

**錯誤訊息**：`RuntimeError: This event loop is already running`

#### ✅ 解決方案

```python
# ✅ 正確的異步模式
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

## 🤖 模型相容性問題

### JSONDecodeError 處理

**錯誤訊息**：`JSONDecodeError: Expecting value: line 1 column 1`

#### 🔍 診斷步驟

```bash
# 1. 檢查模型檔案
ls -la models/
file models/*.onnx

# 2. 驗證 JSON 設定檔
cat models/*.json | head -5

# 3. 測試模型載入
piper --model models/zh_TW-huilin-medium.onnx --output_file test.wav
echo "測試" | piper --model models/zh_TW-huilin-medium.onnx --output_file test.wav
```

#### ✅ 解決方案

**更換相容模型：**
```python
# 嘗試不同的中文模型
compatible_models = [
    "zh_TW-huilin-medium.onnx",    # 繁體中文
    "zh_CN-xiaoxiao-medium.onnx",  # 簡體中文（女聲）
    "zh_CN-changyang-medium.onnx"  # 簡體中文（男聲）
]

for model in compatible_models:
    try:
        tts = TTSManager(model)
        if tts.is_initialized:
            print(f"✅ 成功載入模型: {model}")
            break
    except Exception as e:
        print(f"❌ 模型載入失敗: {model} - {e}")
```

### 模型下載與驗證

```bash
#!/bin/bash
# 下載和驗證 TTS 模型

MODELS_DIR="models"
mkdir -p $MODELS_DIR

# 繁體中文模型
echo "下載繁體中文模型..."
wget -O "$MODELS_DIR/zh_TW-huilin-medium.onnx" \
  "https://huggingface.co/rhasspy/piper-voices/resolve/main/zh/zh_TW/huilin/medium/zh_TW-huilin-medium.onnx"

wget -O "$MODELS_DIR/zh_TW-huilin-medium.onnx.json" \
  "https://huggingface.co/rhasspy/piper-voices/resolve/main/zh/zh_TW/huilin/medium/zh_TW-huilin-medium.onnx.json"

# 驗證下載
if [[ -f "$MODELS_DIR/zh_TW-huilin-medium.onnx" && -f "$MODELS_DIR/zh_TW-huilin-medium.onnx.json" ]]; then
    echo "✅ 模型下載完成"
    
    # 測試模型
    echo "測試語音" | piper --model "$MODELS_DIR/zh_TW-huilin-medium.onnx" --output_file test.wav
    
    if [[ -f test.wav ]]; then
        echo "✅ 模型測試成功"
        rm test.wav
    else
        echo "❌ 模型測試失敗"
    fi
else
    echo "❌ 模型下載失敗"
fi
```

---

## 🚀 效能優化

### 記憶體優化

```python
# 模型快取實現
class OptimizedTTSManager(TTSManager):
    _model_cache = {}
    
    def __init__(self, model_path: str):
        super().__init__(model_path)
        self.model_path = model_path
    
    def _load_model(self):
        if self.model_path not in self._model_cache:
            self._model_cache[self.model_path] = PiperVoice.load(self.model_path)
        return self._model_cache[self.model_path]
```

### CPU 效能調校

```bash
# 設定 CPU 調速器為效能模式
echo performance | sudo tee /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor

# 限制 OpenMP 執行緒數
export OMP_NUM_THREADS=2

# 檢查 CPU 溫度
vcgencmd measure_temp  # Raspberry Pi
# 或
sensors  # 一般 Linux 系統
```

### 儲存優化

```bash
# 使用 RAM 磁碟存放暫存檔案
sudo mkdir /mnt/ramdisk
sudo mount -t tmpfs -o size=100M tmpfs /mnt/ramdisk

# 在程式中使用 RAM 磁碟
export TEMP_DIR="/mnt/ramdisk"
```

---

## 🌐 API 連線問題

### Gemini API 問題

#### 🔍 診斷步驟

```bash
# 1. 檢查網路連線
curl -I https://generativelanguage.googleapis.com

# 2. 測試 API 金鑰
curl -H "Authorization: Bearer YOUR_API_KEY" \
  https://generativelanguage.googleapis.com/v1/models

# 3. 檢查環境變數
echo $GEMINI_API_KEY
```

#### ✅ 解決方案

**API 金鑰設置：**
```bash
# 在 .env 檔案中設定
echo "GEMINI_API_KEY=your_actual_api_key_here" > .env

# 或直接匯出環境變數
export GEMINI_API_KEY="your_actual_api_key_here"
```

**離線模式實現：**
```python
class OfflineFirstChatbot(Chatbot):
    def __init__(self, api_key: str, offline_responses: dict):
        super().__init__(api_key)
        self.offline_responses = offline_responses
    
    async def get_response(self, user_query: str):
        # 優先使用離線回應
        for keyword in self.offline_responses:
            if keyword in user_query.lower():
                return self.offline_responses[keyword]
        
        # 網路回應
        try:
            return await super().get_response(user_query)
        except:
            return "抱歉，我需要網路連線才能回答這個問題。"
```

---

## 🏥 Raspberry Pi 特定問題

### 硬體相容性

```bash
# 檢查 Raspberry Pi 版本
cat /proc/cpuinfo | grep Model

# 檢查 ARM 架構
uname -m

# 更新韌體
sudo rpi-update

# 檢查音訊介面
lsmod | grep snd
```

### GPIO 和硬體控制

```python
# GPIO 按鈕控制 (選用)
import RPi.GPIO as GPIO

class HardwareInterface:
    def __init__(self, button_pin=18, led_pin=24):
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(button_pin, GPIO.IN, pull_up_down=GPIO.PUD_UP)
        GPIO.setup(led_pin, GPIO.OUT)
        
        self.button_pin = button_pin
        self.led_pin = led_pin
    
    def wait_for_button_press(self):
        GPIO.wait_for_edge(self.button_pin, GPIO.FALLING)
    
    def led_on(self):
        GPIO.output(self.led_pin, GPIO.HIGH)
    
    def led_off(self):
        GPIO.output(self.led_pin, GPIO.LOW)
```

### 溫度監控

```bash
#!/bin/bash
# 溫度監控腳本

while true; do
    temp=$(vcgencmd measure_temp | cut -d= -f2 | cut -d\' -f1)
    echo "CPU Temperature: ${temp}°C"
    
    if (( $(echo "$temp > 75.0" | bc -l) )); then
        echo "⚠️ 溫度過高！"
        # 可以在這裡實現降頻或警告
    fi
    
    sleep 10
done
```

---

## 🔧 系統維護

### 日誌分析

```bash
# 檢查系統日誌
journalctl -u tts-manager -f

# 檢查 Python 錯誤
tail -f /var/log/syslog | grep python

# 檢查音訊日誌
journalctl -u pulseaudio -f
```

### 備份與還原

```bash
#!/bin/bash
# 備份腳本

BACKUP_DIR="/home/pi/tts_backups"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR

# 備份設定檔
cp .env "$BACKUP_DIR/env_$DATE"
cp ~/.asoundrc "$BACKUP_DIR/asoundrc_$DATE"

# 備份模型檔案
tar -czf "$BACKUP_DIR/models_$DATE.tar.gz" models/

echo "✅ 備份完成: $BACKUP_DIR"
```

### 自動更新腳本

```bash
#!/bin/bash
# 自動更新腳本

echo "🔄 開始更新 TTS Manager..."

# 停止服務
sudo systemctl stop tts-manager

# 拉取最新程式碼
git pull origin main

# 更新依賴
source tts_env/bin/activate
pip install -r requirements.txt

# 重啟服務
sudo systemctl start tts-manager

echo "✅ 更新完成"
```

---

## 📞 取得協助

### 🐛 回報問題

提交問題時，請包含以下資訊：

```bash
# 收集系統資訊
echo "=== 系統資訊 ===" > debug_info.txt
uname -a >> debug_info.txt
cat /proc/cpuinfo | grep Model >> debug_info.txt
python3 --version >> debug_info.txt
pip list | grep -E "(piper|sounddevice|numpy)" >> debug_info.txt

echo "=== 音訊設備 ===" >> debug_info.txt
aplay -l >> debug_info.txt

echo "=== 檔案狀態 ===" >> debug_info.txt
ls -la models/ >> debug_info.txt

echo "=== 錯誤日誌 ===" >> debug_info.txt
journalctl -u tts-manager --no-pager -n 50 >> debug_info.txt
```

### 📋 檢查清單

在回報問題前，請確認：

- [ ] 已運行最新版本
- [ ] 已檢查音訊設備連接
- [ ] 已驗證 API 金鑰設定
- [ ] 已嘗試重啟音訊服務
- [ ] 已檢查模型檔案完整性
- [ ] 已查看系統日誌

### 🌟 社群支援

- **GitHub Issues**: 回報 Bug 和功能請求
- **Discussions**: 一般問題和經驗分享
- **Wiki**: 社群維護的進階教學

---

*這份故障排除指南基於真實的除錯經驗撰寫，持續更新中。如果您遇到了新問題或找到了新的解決方案，歡迎貢獻到這份文檔！*