# 🏗️ TTS Manager 系統架構文檔

> 深入了解智慧醫療護士 TTS 系統的技術架構與設計理念

## 📋 目錄

- [系統概覽](#-系統概覽)
- [核心組件](#-核心組件)
- [數據流程](#-數據流程)
- [安全架構](#-安全架構)
- [效能設計](#-效能設計)
- [部署架構](#-部署架構)

---

## 🎯 系統概覽

### 設計理念

TTS Manager 採用 **模組化、異步、離線優先** 的架構設計，專為醫療環境的特殊需求而優化：

- **🏥 醫療專用**：嚴格的安全守則和隱私保護
- **🔒 離線優先**：關鍵功能完全離線運作
- **⚡ 低延遲**：針對邊緣設備優化的響應時間
- **🛡️ 高可靠性**：完善的錯誤處理和恢復機制

### 技術棧概覽

```mermaid
graph TB
    subgraph "應用層"
        A[Chatbot Main] --> B[User Interface]
        A --> C[Session Management]
    end
    
    subgraph "業務邏輯層"
        D[AI Chatbot] --> E[Google Gemini API]
        D --> F[System Prompts]
        G[TTS Manager] --> H[Piper Engine]
        G --> I[Audio Pipeline]
    end
    
    subgraph "系統層"
        J[AsyncIO Runtime] --> K[Audio System]
        J --> L[File System]
        J --> M[Network Layer]
    end
    
    subgraph "硬體層"
        N[Raspberry Pi 5] --> O[Audio Output]
        N --> P[Storage]
        N --> Q[Network Interface]
    end
    
    A --> D
    A --> G
    D --> J
    G --> J
    J --> N
```

---

## 🧩 核心組件

### 1. Chatbot Main (`chatbot_main.py`)

**責任**：應用程式入口點與對話協調

```python
class MainApplication:
    """主應用程式架構"""
    
    Components:
        - 🎯 對話流程控制
        - 🔄 異步事件迴圈管理
        - ⚙️ 初始化序列
        - 🛡️ 異常處理與恢復
    
    Design_Patterns:
        - Coordinator Pattern: 協調各組件互動
        - Event Loop Pattern: 異步事件處理
        - Template Method: 標準化啟動流程
```

**關鍵特性：**
- 統一的異步事件迴圈
- 組件生命週期管理
- 優雅的關閉處理
- 錯誤隔離機制

### 2. AI Chatbot (`chatbot.py`)

**責任**：自然語言處理與回應生成

```python
class Chatbot:
    """AI 對話引擎架構"""
    
    Components:
        - 🧠 LLM 整合 (Google Gemini)
        - 💬 提示詞管理
        - 🛡️ 安全過濾
        - 📝 對話記錄
    
    Design_Patterns:
        - Strategy Pattern: 可切換的 LLM 後端
        - Template Method: 標準化回應生成
        - Chain of Responsibility: 安全檢查鏈
```

**安全機制：**
```python
def safety_check_chain(response: str) -> str:
    """安全檢查鏈"""
    checks = [
        medical_advice_filter,
        emergency_detector,
        content_sanitizer
    ]
    
    for check in checks:
        response = check(response)
    
    return response
```

### 3. TTS Manager (`tts_manager.py`)

**責任**：語音合成與音訊播放

```python
class TTSManager:
    """TTS 引擎架構"""
    
    Components:
        - 🎙️ Piper TTS 整合
        - 🎵 音訊處理管線
        - 🔊 播放控制
        - 💾 快取管理
    
    Design_Patterns:
        - Facade Pattern: 簡化的 TTS 介面
        - Pipeline Pattern: 音訊處理管線
        - Singleton Pattern: 模型快取
```

**音訊處理管線：**
```mermaid
graph LR
    A[文字輸入] --> B[文字預處理]
    B --> C[Piper 語音合成]
    C --> D[PCM 數據]
    D --> E[NumPy 轉換]
    E --> F[SoundDevice 播放]
    F --> G[音訊輸出]
```

### 4. System Prompts (`prompts.py`)

**責任**：AI 行為定義與安全守則

```python
class PromptManager:
    """提示詞管理架構"""
    
    Components:
        - 📋 角色定義
        - 🛡️ 安全守則
        - 💬 對話範本
        - 🏥 醫療情境
    
    Design_Patterns:
        - Template Pattern: 可重用的提示詞範本
        - Builder Pattern: 動態提示詞建構
        - Strategy Pattern: 情境式提示詞
```

---

## 📊 數據流程

### 對話處理流程

```mermaid
sequenceDiagram
    participant User
    participant Main as Chatbot Main
    participant AI as AI Chatbot
    participant TTS as TTS Manager
    participant Piper as Piper Engine
    
    User->>Main: 輸入問題
    Main->>AI: 處理使用者輸入
    AI->>AI: 安全檢查
    AI->>AI: 生成回應
    AI-->>Main: 返回回應文字
    Main->>TTS: 語音合成請求
    TTS->>Piper: 調用 Piper 引擎
    Piper-->>TTS: 返回音訊數據
    TTS->>TTS: 音訊處理
    TTS-->>User: 播放語音
    Main-->>User: 等待下一個輸入
```

### 異步處理架構

```python
async def conversation_loop():
    """主對話迴圈架構"""
    
    while True:
        # 非阻塞使用者輸入
        user_input = await asyncio.to_thread(input, "您: ")
        
        # 並行處理 AI 回應和 TTS 準備
        ai_task = asyncio.create_task(chatbot.get_response(user_input))
        tts_warmup = asyncio.create_task(tts_manager.warmup())
        
        # 等待 AI 回應
        response = await ai_task
        
        # 確保 TTS 已準備就緒
        await tts_warmup
        
        # 語音合成與播放
        await tts_manager.speak(response)
```

---

## 🛡️ 安全架構

### 多層安全防護

```mermaid
graph TD
    A[使用者輸入] --> B[輸入驗證層]
    B --> C[內容過濾層]
    C --> D[醫療安全檢查]
    D --> E[AI 回應生成]
    E --> F[輸出驗證層]
    F --> G[敏感資訊過濾]
    G --> H[最終回應]
    
    style B fill:#ffebee
    style D fill:#fff3e0
    style F fill:#e8f5e8
```

### 安全策略實現

```python
class SecurityManager:
    """安全管理器"""
    
    @staticmethod
    def medical_safety_check(text: str) -> tuple[bool, str]:
        """醫療安全檢查"""
        medical_keywords = [
            "診斷", "藥物建議", "治療方案", "劑量調整"
        ]
        
        for keyword in medical_keywords:
            if keyword in text:
                return False, MEDICAL_REFERRAL_MESSAGE
        
        return True, text
    
    @staticmethod
    def privacy_filter(text: str) -> str:
        """隱私資訊過濾"""
        # 移除或遮蔽個人識別資訊
        patterns = {
            r'\d{10}': '***電話***',
            r'\d{8}': '***身分證***',
            r'[A-Z]\d{9}': '***身分證***'
        }
        
        for pattern, replacement in patterns.items():
            text = re.sub(pattern, replacement, text)
        
        return text
```

### 離線安全機制

```python
class OfflineSecurityMode:
    """離線安全模式"""
    
    def __init__(self):
        self.safe_responses = {
            "emergency": "請立即按緊急鈴或聯繫護理人員",
            "medical": "這個問題需要專業醫護人員回答",
            "general": "我無法回答此問題，請諮詢醫護人員"
        }
    
    def get_safe_response(self, category: str) -> str:
        """獲取安全的離線回應"""
        return self.safe_responses.get(category, self.safe_responses["general"])
```

---

## ⚡ 效能設計

### 性能優化策略

#### 1. 模型快取機制

```python
class ModelCache:
    """模型快取管理"""
    
    def __init__(self, max_size: int = 3):
        self.cache = OrderedDict()
        self.max_size = max_size
    
    def get_model(self, model_path: str):
        if model_path in self.cache:
            # LRU: 移動到最前面
            self.cache.move_to_end(model_path)
            return self.cache[model_path]
        
        # 載入新模型
        model = PiperVoice.load(model_path)
        
        # 快取管理
        if len(self.cache) >= self.max_size:
            self.cache.popitem(last=False)
        
        self.cache[model_path] = model
        return model
```

#### 2. 音訊串流處理

```python
class AudioStreamer:
    """音訊串流處理器"""
    
    def __init__(self, chunk_size: int = 1024):
        self.chunk_size = chunk_size
        self.buffer = asyncio.Queue()
    
    async def stream_audio(self, audio_data: np.ndarray):
        """分塊串流音訊"""
        for i in range(0, len(audio_data), self.chunk_size):
            chunk = audio_data[i:i + self.chunk_size]
            await self.buffer.put(chunk)
        
        await self.buffer.put(None)  # 結束標記
    
    async def play_stream(self):
        """播放音訊串流"""
        while True:
            chunk = await self.buffer.get()
            if chunk is None:
                break
            
            sd.play(chunk, samplerate=22050, blocking=False)
```

#### 3. 預測性載入

```python
class PredictiveLoader:
    """預測性資源載入"""
    
    def __init__(self):
        self.usage_stats = defaultdict(int)
        self.preload_threshold = 5
    
    async def track_usage(self, resource: str):
        """追蹤資源使用"""
        self.usage_stats[resource] += 1
        
        if self.usage_stats[resource] >= self.preload_threshold:
            await self.preload_resource(resource)
    
    async def preload_resource(self, resource: str):
        """預載入資源"""
        # 在背景預載入常用資源
        asyncio.create_task(self._background_load(resource))
```

---

## 🚀 部署架構

### 單機部署（Raspberry Pi）

```mermaid
graph TB
    subgraph "Raspberry Pi 5"
        subgraph "Container Layer"
            A[TTS Manager Service]
            B[Audio Service]
            C[Monitoring Service]
        end
        
        subgraph "System Layer"
            D[systemd]
            E[PulseAudio]
            F[ALSA]
        end
        
        subgraph "Hardware Layer"
            G[Audio Output]
            H[GPIO]
            I[Storage]
        end
    end
    
    A --> D
    B --> E
    E --> F
    F --> G
```

### 系統服務配置

```ini
# /etc/systemd/system/tts-manager.service
[Unit]
Description=TTS Manager - Virtual Nurse System
After=network.target sound.target
Requires=pulseaudio.service

[Service]
Type=simple
User=pi
Group=audio
WorkingDirectory=/home/pi/tts_manager
Environment=PATH=/home/pi/tts_manager/tts_env/bin
ExecStartPre=/bin/sleep 10
ExecStart=/home/pi/tts_manager/tts_env/bin/python chatbot_main.py
Restart=always
RestartSec=10
StandardOutput=journal
StandardError=journal

# 安全設定
NoNewPrivileges=yes
PrivateTmp=yes
ProtectSystem=strict
ReadWritePaths=/home/pi/tts_manager

[Install]
WantedBy=multi-user.target
```

### 容器化部署（可選）

```dockerfile
# Dockerfile
FROM python:3.9-slim

# 安裝系統依賴
RUN apt-get update && apt-get install -y \
    alsa-utils \
    pulseaudio \
    wget \
    && rm -rf /var/lib/apt/lists/*

# 設置工作目錄
WORKDIR /app

# 複製需求檔案
COPY requirements.txt .
RUN pip install -r requirements.txt

# 複製應用程式碼
COPY . .

# 下載 TTS 模型
RUN mkdir -p models && \
    wget -O models/zh_TW-huilin-medium.onnx \
    "https://huggingface.co/rhasspy/piper-voices/resolve/main/zh/zh_TW/huilin/medium/zh_TW-huilin-medium.onnx"

# 設置環境變數
ENV PYTHONPATH=/app

# 暴露埠號（如果需要 Web 介面）
EXPOSE 8080

# 啟動指令
CMD ["python", "chatbot_main.py"]
```

### 高可用部署

```yaml
# docker-compose.yml
version: '3.8'

services:
  tts-manager:
    build: .
    restart: always
    volumes:
      - ./models:/app/models
      - ./logs:/app/logs
      - /dev/snd:/dev/snd
    devices:
      - /dev/snd
    environment:
      - GEMINI_API_KEY=${GEMINI_API_KEY}
      - LOG_LEVEL=INFO
    healthcheck:
      test: ["CMD", "python", "-c", "import requests; requests.get('http://localhost:8080/health')"]
      interval: 30s
      timeout: 10s
      retries: 3
    networks:
      - tts-network

  monitoring:
    image: prom/prometheus:latest
    ports:
      - "9090:9090"
    volumes:
      - ./monitoring/prometheus.yml:/etc/prometheus/prometheus.yml
    networks:
      - tts-network

networks:
  tts-network:
    driver: bridge
```

---

## 📈 監控與日誌

### 監控架構

```python
class SystemMonitor:
    """系統監控器"""
    
    def __init__(self):
        self.metrics = {
            'tts_requests': 0,
            'tts_latency': [],
            'errors': 0,
            'uptime': time.time()
        }
    
    async def track_tts_request(self, latency: float):
        """追蹤 TTS 請求"""
        self.metrics['tts_requests'] += 1
        self.metrics['tts_latency'].append(latency)
        
        # 保持滑動視窗
        if len(self.metrics['tts_latency']) > 100:
            self.metrics['tts_latency'].pop(0)
    
    def get_health_status(self) -> dict:
        """獲取系統健康狀態"""
        avg_latency = (
            sum(self.metrics['tts_latency']) / len(self.metrics['tts_latency'])
            if self.metrics['tts_latency'] else 0
        )
        
        return {
            'status': 'healthy' if avg_latency < 5.0 else 'degraded',
            'uptime': time.time() - self.metrics['uptime'],
            'total_requests': self.metrics['tts_requests'],
            'average_latency': avg_latency,
            'error_rate': self.metrics['errors'] / max(self.metrics['tts_requests'], 1)
        }
```

### 日誌架構

```python
import logging
from logging.handlers import RotatingFileHandler

class StructuredLogger:
    """結構化日誌記錄器"""
    
    def __init__(self, name: str):
        self.logger = logging.getLogger(name)
        self.setup_handlers()
    
    def setup_handlers(self):
        """設置日誌處理器"""
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        
        # 檔案日誌（輪替）
        file_handler = RotatingFileHandler(
            'logs/tts_manager.log',
            maxBytes=10*1024*1024,  # 10MB
            backupCount=5
        )
        file_handler.setFormatter(formatter)
        
        # 控制台日誌
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
        self.logger.setLevel(logging.INFO)
    
    def log_tts_event(self, text: str, duration: float, success: bool):
        """記錄 TTS 事件"""
        self.logger.info(
            f"TTS Event - Text: {text[:50]}... - "
            f"Duration: {duration:.2f}s - Success: {success}"
        )
```

---

## 🔮 未來架構演進

### 微服務架構

```mermaid
graph TB
    subgraph "API Gateway"
        A[Load Balancer]
    end
    
    subgraph "Core Services"
        B[Chat Service]
        C[TTS Service]
        D[Audio Service]
    end
    
    subgraph "Support Services"
        E[Config Service]
        F[Monitoring Service]
        G[Log Aggregation]
    end
    
    subgraph "Data Layer"
        H[Model Storage]
        I[Session Cache]
        J[Metrics DB]
    end
    
    A --> B
    A --> C
    A --> D
    B --> E
    C --> E
    D --> E
    B --> I
    C --> H
    F --> J
```

### 雲端混合部署

- **邊緣運算**：TTS 和核心對話功能
- **雲端服務**：模型更新、監控、分析
- **混合模式**：智慧路由和負載分散

---

*這份架構文檔將隨著系統演進持續更新，歡迎社群貢獻改進建議！*