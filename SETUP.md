# 🚀 Setup Guide - Voice Agent Development Course

Complete setup instructions for the 8-day voice agent curriculum.

## 📋 Prerequisites

### System Requirements
- **Operating System**: Windows 10/11, macOS 10.15+, or Linux (Ubuntu 20.04+)
- **RAM**: 8GB minimum, 16GB recommended
- **Storage**: 10GB free space (for models and dependencies)
- **Python**: 3.10 or higher
- **Microphone**: Any USB or built-in microphone
- **Speakers/Headphones**: For audio output

### Required Knowledge
- Python programming (intermediate level)
- Basic understanding of APIs and HTTP
- Command line familiarity
- Git basics (optional but recommended)

## 🔧 Installation Steps

### Step 1: Clone or Download the Repository

```bash
# If using Git
git clone <repository-url>
cd voice-agents-course

# Or download and extract the ZIP file
```

### Step 2: Set Up Python Virtual Environment

**Windows (PowerShell):**
```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# If you get an execution policy error, run:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
# Upgrade pip
pip install --upgrade pip

# Install all dependencies
pip install -r requirements.txt
```

**Note**: This may take 5-10 minutes depending on your internet connection.

### Step 4: Install PyAudio (Windows)

PyAudio can be tricky on Windows. If you encounter issues:

```powershell
# Option 1: Try pip install
pip install pyaudio

# Option 2: If that fails, download the wheel file
# Visit: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
# Download the appropriate .whl file for your Python version
# Then install it:
pip install PyAudio-0.2.13-cp310-cp310-win_amd64.whl
```

### Step 5: Configure API Keys (Optional)

Create a `.env` file in the root directory:

```bash
# Copy the example file
cp .env.example .env

# Edit .env with your favorite text editor
# Add your API keys (optional for Day 1-3)
```

Example `.env` file:
```env
OPENAI_API_KEY=sk-your-key-here
ANTHROPIC_API_KEY=sk-ant-your-key-here
ELEVENLABS_API_KEY=your-key-here
```

**Note**: API keys are optional for Days 1-3. You'll need them for Days 4-8.

### Step 6: Test Your Setup

```bash
# Test audio system
cd Day1-Architecture
python 01_audio_test.py

# If successful, you should be able to record and play back audio
```

## 🔍 Troubleshooting

### Common Issues

#### 1. PyAudio Installation Fails

**Windows:**
```powershell
# Install Microsoft C++ Build Tools
# Download from: https://visualstudio.microsoft.com/visual-cpp-build-tools/
# Then retry: pip install pyaudio
```

**macOS:**
```bash
# Install portaudio first
brew install portaudio
pip install pyaudio
```

**Linux (Ubuntu/Debian):**
```bash
# Install portaudio development files
sudo apt-get install portaudio19-dev python3-pyaudio
pip install pyaudio
```

#### 2. Microphone Not Working

**Windows:**
1. Open Settings → Privacy → Microphone
2. Enable "Allow apps to access your microphone"
3. Enable for Python/Terminal

**macOS:**
1. System Preferences → Security & Privacy → Microphone
2. Grant permission to Terminal/Python

**Linux:**
```bash
# Check audio devices
arecord -l

# Test recording
arecord -d 5 test.wav
aplay test.wav
```

#### 3. Import Errors

```bash
# Make sure virtual environment is activated
# Windows
.\venv\Scripts\Activate.ps1

# macOS/Linux
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### 4. CUDA/GPU Issues (Optional)

If you want to use GPU acceleration:

```bash
# Install PyTorch with CUDA support
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Verify CUDA is available
python -c "import torch; print(torch.cuda.is_available())"
```

#### 5. Module Not Found Errors

```bash
# Add the project root to PYTHONPATH
# Windows
$env:PYTHONPATH = "C:\Voice agents"

# macOS/Linux
export PYTHONPATH="/path/to/voice-agents-course"
```

## 🧪 Verify Installation

Run this verification script:

```python
# verify_setup.py
import sys

def check_module(module_name):
    try:
        __import__(module_name)
        print(f"✅ {module_name}")
        return True
    except ImportError:
        print(f"❌ {module_name} - NOT INSTALLED")
        return False

print("\n" + "="*60)
print("CHECKING DEPENDENCIES")
print("="*60 + "\n")

modules = [
    'numpy',
    'sounddevice',
    'soundfile',
    'whisper',
    'openai',
    'fastapi',
    'websockets',
    'rich',
    'dotenv'
]

results = [check_module(m) for m in modules]

print("\n" + "="*60)
if all(results):
    print("✅ ALL DEPENDENCIES INSTALLED")
else:
    print("⚠️  SOME DEPENDENCIES MISSING")
    print("Run: pip install -r requirements.txt")
print("="*60 + "\n")
```

Save this as `verify_setup.py` and run:
```bash
python verify_setup.py
```

## 📚 Getting API Keys

### OpenAI (for GPT models)
1. Visit https://platform.openai.com/
2. Sign up or log in
3. Go to API Keys section
4. Create new secret key
5. Add to `.env` file

### Anthropic (for Claude models)
1. Visit https://console.anthropic.com/
2. Sign up or log in
3. Go to API Keys
4. Create new key
5. Add to `.env` file

### ElevenLabs (for premium TTS)
1. Visit https://elevenlabs.io/
2. Sign up for free account
3. Go to Profile → API Keys
4. Copy your key
5. Add to `.env` file

**Note**: Free tiers are available for all services!

## 🎯 Next Steps

Once setup is complete:

1. **Test your audio**: `python Day1-Architecture/01_audio_test.py`
2. **Read Day 1 README**: `Day1-Architecture/README.md`
3. **Start learning**: Follow the curriculum day by day

## 💡 Tips

1. **Use a good microphone**: Built-in laptop mics work, but USB mics are better
2. **Quiet environment**: Background noise affects ASR quality
3. **Headphones recommended**: Prevents audio feedback
4. **Keep dependencies updated**: Run `pip install --upgrade -r requirements.txt` periodically

## 🆘 Getting Help

If you encounter issues:

1. Check the troubleshooting section above
2. Search for error messages online
3. Check GitHub Issues (if available)
4. Ask in the community Discord/forum

## 📝 System Check Checklist

Before starting Day 1, verify:

- [ ] Python 3.10+ installed
- [ ] Virtual environment created and activated
- [ ] All dependencies installed (`pip list`)
- [ ] Audio test passes (can record and playback)
- [ ] Microphone permissions granted
- [ ] `.env` file created (even if empty)
- [ ] Can run Python scripts from command line

## 🎉 Ready to Start!

If all checks pass, you're ready to begin!

Navigate to Day 1:
```bash
cd Day1-Architecture
python 01_audio_test.py
```

**Happy learning! 🚀**