# ⚡ Quick Start Guide

Get up and running with the Voice Agent course in 5 minutes!

## 🚀 Fast Track Setup

### 1. Install Python 3.10+
```bash
python --version  # Should be 3.10 or higher
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
.\venv\Scripts\Activate.ps1

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Test Your Setup
```bash
cd Day1-Architecture
python 01_audio_test.py
```

If you can record and hear your voice played back, you're ready! 🎉

## 📅 Daily Learning Path

### Day 1: Architecture (You are here!)
```bash
cd Day1-Architecture
python 01_audio_test.py          # Test audio
python 02_simple_voice_loop.py   # Basic voice loop
python 03_architecture_demo.py   # Visualize architecture
python 04_latency_benchmark.py   # Measure latency
```

### Day 2: Speech-to-Text
```bash
cd Day2-ASR
# Coming soon - Whisper implementation
```

### Day 3: Text-to-Speech
```bash
cd Day3-TTS
# Coming soon - TTS pipeline
```

### Day 4-8: Advanced Topics
Follow the curriculum day by day!

## 🎯 Learning Tips

1. **Complete exercises in order** - Each builds on the previous
2. **Code along** - Don't just read, type the code yourself
3. **Experiment** - Modify examples and see what happens
4. **Take breaks** - Each day is 2-3 hours of content
5. **Ask questions** - Use comments to document your learning

## 📚 Key Files

- `README.md` - Full course overview
- `SETUP.md` - Detailed setup instructions
- `Day1-Architecture/README.md` - Day 1 learning objectives
- `.env.example` - API key configuration template

## 🆘 Quick Troubleshooting

**Microphone not working?**
- Check system permissions
- Try `python 01_audio_test.py --interactive`

**Import errors?**
- Activate virtual environment
- Run `pip install -r requirements.txt`

**PyAudio issues on Windows?**
- Download wheel from https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
- Install with `pip install PyAudio-*.whl`

## 🎓 What You'll Build

By Day 8, you'll have:
- ✅ Complete voice agent from scratch
- ✅ Real-time speech processing
- ✅ LLM integration with tools
- ✅ Production-ready architecture
- ✅ Portfolio project

## 🔗 Resources

- Full Setup Guide: `SETUP.md`
- Course Overview: `README.md`
- Day 1 Details: `Day1-Architecture/README.md`

---

**Ready? Let's build! 🚀**

Start with: `cd Day1-Architecture && python 01_audio_test.py`