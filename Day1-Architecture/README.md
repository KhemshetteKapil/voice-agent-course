# Day 1: Voice Agents & System Architecture

## 🎯 Learning Objectives

By the end of Day 1, you will:
- Understand what voice agents are and how they differ from chatbots
- Learn the core architecture: Audio → ASR → LLM → TTS → Audio
- Understand batch vs streaming pipeline design
- Identify key challenges: latency, interruptions, turn-taking
- Build a simple end-to-end voice interaction loop

## 📚 Theory

### What is a Voice Agent?

**Voice Agent**: An AI system that can:
- Listen to spoken input (via microphone)
- Understand speech (Speech-to-Text)
- Process and reason about the input (LLM)
- Generate intelligent responses (LLM)
- Speak the response back (Text-to-Speech)
- Handle multi-turn conversations with context

**Chatbot**: Text-based conversational AI
- Input: Text
- Output: Text
- No audio processing required

**Conversational AI**: Umbrella term for both voice and text-based systems

### Core Architecture

```
┌─────────────┐
│  Microphone │
└──────┬──────┘
       │ Raw Audio
       ▼
┌─────────────┐
│     VAD     │ (Voice Activity Detection)
└──────┬──────┘
       │ Speech Segments
       ▼
┌─────────────┐
│     ASR     │ (Automatic Speech Recognition)
└──────┬──────┘
       │ Text Transcript
       ▼
┌─────────────┐
│     LLM     │ (Large Language Model)
└──────┬──────┘
       │ Response Text
       ▼
┌─────────────┐
│     TTS     │ (Text-to-Speech)
└──────┬──────┘
       │ Audio Output
       ▼
┌─────────────┐
│   Speaker   │
└─────────────┘
```

### Batch vs Streaming Pipeline

**Batch Processing (Turn-Based)**:
```
User speaks → [Wait] → Full transcription → LLM → Full TTS → Play audio
```
- Simpler to implement
- Higher latency (wait for complete utterance)
- Easier to debug
- Good for: Simple Q&A, commands

**Streaming Processing (Real-Time)**:
```
User speaks → Partial transcripts → Incremental LLM → Streaming TTS → Play as generated
```
- Lower perceived latency
- More complex implementation
- Handles interruptions better
- Good for: Natural conversations, long responses

### Key Challenges

1. **Latency**
   - ASR processing time: 100-500ms
   - LLM inference: 500-2000ms
   - TTS generation: 200-1000ms
   - Network delays (if using APIs): 50-200ms
   - **Total**: 850-3700ms (0.85-3.7 seconds)
   - **Goal**: Under 1 second for natural conversation

2. **Interruptions (Barge-in)**
   - User interrupts agent mid-speech
   - Need to detect and stop current output
   - Resume conversation naturally

3. **Turn-Taking**
   - When is the user done speaking?
   - When should the agent start responding?
   - Avoiding awkward silences or overlaps

4. **Context Management**
   - Maintaining conversation history
   - Balancing context length vs latency
   - Memory constraints

5. **Error Handling**
   - Background noise
   - Accents and speech variations
   - Network failures
   - Model errors

### Voice Agent Ecosystem

**Open Source ASR**:
- Whisper (OpenAI) - High quality, slower
- Faster-Whisper - Optimized Whisper
- Vosk - Lightweight, offline
- Wav2Vec 2.0 - Facebook's model

**Commercial ASR**:
- Google Cloud Speech-to-Text
- Azure Speech Services
- AWS Transcribe
- Deepgram (optimized for real-time)

**Open Source TTS**:
- Piper - Fast, local
- Coqui TTS - High quality
- Mozilla TTS
- Bark - Expressive

**Commercial TTS**:
- ElevenLabs - Very natural
- Google Cloud TTS
- Azure Neural TTS
- Amazon Polly

**LLM Options**:
- OpenAI GPT-3.5/4
- Anthropic Claude
- Local models (Llama, Mistral)
- Specialized voice models

**Frameworks**:
- Pipecat - Real-time voice framework
- LiveKit - WebRTC-based
- Vocode - Open source voice AI
- Custom Python + WebSockets

## 🛠️ Practical Exercises

### Exercise 1: Audio Recording and Playback

Test your audio setup and understand basic audio I/O.

**File**: `01_audio_test.py`

### Exercise 2: Simple Voice Loop (Batch)

Build a basic turn-based voice interaction system.

**File**: `02_simple_voice_loop.py`

### Exercise 3: Architecture Visualization

Understand the data flow through the system.

**File**: `03_architecture_demo.py`

### Exercise 4: Latency Measurement

Measure and understand latency in each component.

**File**: `04_latency_benchmark.py`

## 📝 Assignments

### Assignment 1: Design Your Voice Agent
Create a design document for a voice agent you want to build:
- Use case (receptionist, assistant, etc.)
- Required features
- Expected latency requirements
- Batch vs streaming decision
- Component choices (ASR, LLM, TTS)

### Assignment 2: Latency Analysis
Run the latency benchmark and:
- Identify the slowest component
- Calculate total end-to-end latency
- Propose optimizations
- Document findings

## 🎓 Key Takeaways

1. Voice agents combine ASR, LLM, and TTS in a pipeline
2. Latency is the primary challenge (aim for <1 second)
3. Batch processing is simpler, streaming is more natural
4. Multiple options exist for each component
5. Architecture decisions depend on use case requirements

## 📚 Additional Resources

- [OpenAI Whisper Paper](https://arxiv.org/abs/2212.04356)
- [Voice AI Latency Guide](https://www.deepgram.com/learn/voice-ai-latency)
- [Real-time Voice AI Architecture](https://www.livekit.io/blog/realtime-voice-ai)

## ⏭️ Next Steps

Tomorrow (Day 2), we'll dive deep into Speech-to-Text systems and implement a production-ready ASR pipeline with Whisper.

## 🏃 Quick Start

```bash
# Navigate to Day 1 directory
cd Day1-Architecture

# Install dependencies (if not already done)
pip install -r ../requirements.txt

# Test your audio setup
python 01_audio_test.py

# Run the simple voice loop
python 02_simple_voice_loop.py

# Benchmark latency
python 04_latency_benchmark.py
```

---

**Time to Complete**: 2-3 hours
**Difficulty**: Beginner
**Prerequisites**: Python basics, command line familiarity