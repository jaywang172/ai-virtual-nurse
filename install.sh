#!/bin/bash
# TTS Manager - Automated Installation Script for Raspberry Pi 5
# 智慧醫療護士 TTS 系統 - 自動化安裝腳本

set -e  # Exit on any error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
PYTHON_VERSION="3.8"
PROJECT_NAME="tts_manager"
VENV_NAME="tts_env"
MODELS_DIR="models"

# System information
OS_INFO=$(uname -a)
ARCH=$(uname -m)

echo -e "${BLUE}================================${NC}"
echo -e "${BLUE}  TTS Manager Installation      ${NC}"
echo -e "${BLUE}  智慧醫療護士 TTS 系統安裝     ${NC}"
echo -e "${BLUE}================================${NC}"
echo
echo -e "${YELLOW}系統資訊:${NC}"
echo -e "Architecture: ${ARCH}"
echo -e "OS Info: ${OS_INFO}"
echo

# Check if running on Raspberry Pi
if [[ $ARCH == "aarch64" ]] || [[ $ARCH == "armv7l" ]]; then
    echo -e "${GREEN}✅ 檢測到 Raspberry Pi 系統${NC}"
    IS_RPI=true
else
    echo -e "${YELLOW}⚠️  非 Raspberry Pi 系統，使用通用安裝模式${NC}"
    IS_RPI=false
fi

# Function to print status
print_status() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Check if script is run as root
if [[ $EUID -eq 0 ]]; then
   print_error "請不要以 root 身份運行此腳本"
   exit 1
fi

# Step 1: Update system packages
print_status "更新系統套件..."
sudo apt update && sudo apt upgrade -y

# Step 2: Install system dependencies
print_status "安裝系統依賴套件..."
sudo apt install -y \
    python3 \
    python3-pip \
    python3-venv \
    python3-dev \
    git \
    curl \
    wget \
    build-essential \
    libasound2-dev \
    libportaudio2 \
    libsndfile1 \
    alsa-utils \
    pulseaudio \
    pavucontrol

# Raspberry Pi specific packages
if [[ $IS_RPI == true ]]; then
    print_status "安裝 Raspberry Pi 專用套件..."
    sudo apt install -y \
        raspi-config \
        rpi-update
fi

# Step 3: Setup audio system
print_status "設置音訊系統..."

# Create ALSA configuration
cat > ~/.asoundrc << 'EOF'
pcm.!default {
    type pulse
}
ctl.!default {
    type pulse
}
EOF

# Restart audio services
pulseaudio --kill || true
sleep 2
pulseaudio --start

# Step 4: Install Piper TTS
print_status "安裝 Piper TTS 引擎..."

if [[ $ARCH == "aarch64" ]]; then
    # ARM64 (Raspberry Pi 5)
    PIPER_URL="https://github.com/rhasspy/piper/releases/latest/download/piper_linux_aarch64.tar.gz"
elif [[ $ARCH == "x86_64" ]]; then
    # x86_64
    PIPER_URL="https://github.com/rhasspy/piper/releases/latest/download/piper_linux_x86_64.tar.gz"
else
    print_error "不支援的架構: $ARCH"
    exit 1
fi

# Download and install Piper
cd /tmp
wget -O piper.tar.gz "$PIPER_URL"
tar -xzf piper.tar.gz
sudo cp piper/piper /usr/local/bin/
sudo chmod +x /usr/local/bin/piper

# Verify installation
if command -v piper &> /dev/null; then
    print_status "✅ Piper TTS 安裝成功"
else
    print_error "❌ Piper TTS 安裝失敗"
    exit 1
fi

# Step 5: Setup Python environment
print_status "設置 Python 虛擬環境..."

# Go to project directory
cd ~/Desktop/$PROJECT_NAME || cd ~/$PROJECT_NAME || {
    print_error "無法找到專案目錄，請確保已下載程式碼"
    exit 1
}

# Create virtual environment
python3 -m venv $VENV_NAME
source $VENV_NAME/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install Python dependencies
print_status "安裝 Python 依賴套件..."
pip install -r requirements.txt

# Step 6: Download TTS models
print_status "下載 TTS 語音模型..."

mkdir -p $MODELS_DIR

# Download Traditional Chinese model
print_status "下載繁體中文模型..."
wget -O "$MODELS_DIR/zh_TW-huilin-medium.onnx" \
    "https://huggingface.co/rhasspy/piper-voices/resolve/main/zh/zh_TW/huilin/medium/zh_TW-huilin-medium.onnx"

wget -O "$MODELS_DIR/zh_TW-huilin-medium.onnx.json" \
    "https://huggingface.co/rhasspy/piper-voices/resolve/main/zh/zh_TW/huilin/medium/zh_TW-huilin-medium.onnx.json"

# Verify model download
if [[ -f "$MODELS_DIR/zh_TW-huilin-medium.onnx" ]]; then
    print_status "✅ 繁體中文模型下載完成"
else
    print_warning "⚠️  繁體中文模型下載可能失敗"
fi

# Step 7: Setup environment variables
print_status "設置環境變數..."

if [[ ! -f .env ]]; then
    cp env.example .env
    print_warning "請編輯 .env 檔案並填入您的 Google Gemini API 金鑰"
    print_warning "執行: nano .env"
fi

# Step 8: Test installation
print_status "測試安裝..."

# Test Piper TTS
echo "測試語音合成" | piper --model "$MODELS_DIR/zh_TW-huilin-medium.onnx" --output_file test_output.wav

if [[ -f test_output.wav ]]; then
    print_status "✅ TTS 測試成功"
    rm test_output.wav
else
    print_warning "⚠️  TTS 測試可能失敗"
fi

# Test audio playback
print_status "測試音訊播放..."
speaker-test -t wav -c 2 -l 1 &> /dev/null || print_warning "音訊測試需要手動驗證"

# Step 9: Create desktop shortcut (if in desktop environment)
if [[ -d ~/Desktop && -n "$DISPLAY" ]]; then
    print_status "建立桌面捷徑..."
    
    cat > ~/Desktop/TTS_Manager.desktop << EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=TTS Manager - 虛擬護士
Comment=智慧醫療護士 TTS 系統
Exec=bash -c 'cd $(pwd) && source $VENV_NAME/bin/activate && python chatbot_main.py'
Icon=applications-multimedia
Terminal=true
Categories=AudioVideo;Audio;
EOF
    
    chmod +x ~/Desktop/TTS_Manager.desktop
fi

# Step 10: Setup systemd service (optional)
read -p "是否要設置為系統服務 (開機自動啟動)? [y/N]: " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    print_status "建立系統服務..."
    
    sudo tee /etc/systemd/system/tts-manager.service > /dev/null << EOF
[Unit]
Description=TTS Manager - Virtual Nurse System
After=network.target sound.target

[Service]
Type=simple
User=$USER
WorkingDirectory=$(pwd)
Environment=PATH=$(pwd)/$VENV_NAME/bin
ExecStart=$(pwd)/$VENV_NAME/bin/python $(pwd)/chatbot_main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

    sudo systemctl daemon-reload
    sudo systemctl enable tts-manager.service
    
    print_status "✅ 系統服務已建立"
    print_status "使用 'sudo systemctl start tts-manager' 啟動服務"
fi

# Step 11: Final configuration tips
echo
echo -e "${BLUE}================================${NC}"
echo -e "${GREEN}  安裝完成！${NC}"
echo -e "${BLUE}================================${NC}"
echo
echo -e "${YELLOW}接下來的步驟:${NC}"
echo -e "1. 編輯環境變數: ${BLUE}nano .env${NC}"
echo -e "2. 填入 Gemini API 金鑰"
echo -e "3. 啟動系統: ${BLUE}source $VENV_NAME/bin/activate && python chatbot_main.py${NC}"
echo
echo -e "${YELLOW}音訊設定提示:${NC}"
echo -e "• 如果沒有聲音，運行: ${BLUE}pavucontrol${NC}"
echo -e "• 檢查音訊設備: ${BLUE}aplay -l${NC}"
echo -e "• 測試喇叭: ${BLUE}speaker-test -t wav -c 2 -l 1${NC}"
echo
echo -e "${YELLOW}故障排除:${NC}"
echo -e "• 查看完整文檔: ${BLUE}cat README.md${NC}"
echo -e "• 檢查系統狀態: ${BLUE}systemctl status tts-manager${NC}"
echo -e "• 查看日誌: ${BLUE}journalctl -u tts-manager -f${NC}"
echo
echo -e "${GREEN}享受您的智慧醫療護士系統！🤖💊${NC}"