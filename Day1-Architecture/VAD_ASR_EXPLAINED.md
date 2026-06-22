# 🎤 VAD and ASR Explained

## What is VAD? (Voice Activity Detection)

**VAD** = Voice Activity Detection

### Purpose
VAD detects when someone is speaking vs when there's silence or background noise. It's the "ears" that know when to listen.

### Why It's Important
- **Saves processing**: Don't transcribe silence
- **Detects speech boundaries**: Know when user starts/stops talking
- **Reduces costs**: Only process actual speech
- **Improves UX**: Natural conversation flow

### How VAD Works

```
Audio Stream → VAD → Decision: Speech or Silence?
                      ↓
                   Speech: Send to ASR
                   Silence: Ignore
```

### VAD Techniques

1. **Energy-Based VAD** (Simple)
   - Measures audio volume/energy
   - If energy > threshold → Speech
   - If energy < threshold → Silence
   
2. **Zero-Crossing Rate**
   - Counts how often signal crosses zero
   - Speech has more zero crossings than noise
   
3. **Machine Learning VAD** (Advanced)
   - Silero VAD (neural network)
   - WebRTC VAD (Google's algorithm)
   - Trained to distinguish speech from noise

### Example: Energy-Based VAD

```python
import numpy as np

def simple_vad(audio_data, threshold=0.02):
    """
    Simple energy-based Voice Activity Detection
    
    Args:
        audio_data: Audio samples (numpy array)
        threshold: Energy threshold (0.0 to 1.0)
    
    Returns:
        True if speech detected, False if silence
    """
    # Convert to float and normalize
    audio_float = audio_data.astype(np.float32) / 32768.0
    
    # Calculate RMS (Root Mean Square) energy
    rms = np.sqrt(np.mean(audio_float ** 2))
    
    # Compare to threshold
    is_speech = rms > threshold
    
    return is_speech

# Usage
audio = record_audio(duration=1.0)
if simple_vad(audio):
    print("Speech detected!")
else:
    print("Silence")
```

---

## What is ASR? (Automatic Speech Recognition)

**ASR** = Automatic Speech Recognition (also called Speech-to-Text or STT)

### Purpose
ASR converts spoken words (audio) into written text. It's the "understanding" part.

### Why It's Important
- **Enables text processing**: LLMs work with text, not audio
- **Searchable transcripts**: Can search/analyze conversations
- **Accessibility**: Captions, transcripts for deaf/hard-of-hearing
- **Automation**: Voice commands, dictation, etc.

### How ASR Works

```
Audio → Preprocessing → Feature Extraction → Model → Text
  ↓           ↓                ↓               ↓        ↓
Raw PCM   Normalize      Mel Spectrograms   Whisper  "Hello"
```

### ASR Pipeline Steps

1. **Audio Preprocessing**
   - Normalize volume
   - Remove noise
   - Resample to correct rate (usually 16kHz)

2. **Feature Extraction**
   - Convert audio to spectrograms
   - Extract mel-frequency features
   - Prepare for neural network

3. **Model Inference**
   - Feed features to trained model
   - Model predicts text tokens
   - Decode tokens to words

4. **Post-processing**
   - Add punctuation
   - Format output
   - Handle special cases

### Popular ASR Models

1. **Whisper** (OpenAI)
   - State-of-the-art accuracy
   - Multilingual (99 languages)
   - Multiple sizes: tiny, base, small, medium, large
   - Open source

2. **Faster-Whisper**
   - Optimized Whisper
   - 4x faster inference
   - Lower memory usage
   - Same accuracy

3. **Vosk**
   - Lightweight
   - Fully offline
   - Good for embedded devices

4. **Commercial APIs**
   - Google Cloud Speech-to-Text
   - Azure Speech Services
   - AWS Transcribe
   - Deepgram (real-time optimized)

---

## Practical Implementation Examples

### Example 1: Simple VAD Implementation

```python
import numpy as np
import sounddevice as sd

class SimpleVAD:
    """Simple energy-based Voice Activity Detection"""
    
    def __init__(self, threshold=0.02, sample_rate=16000):
        self.threshold = threshold
        self.sample_rate = sample_rate
    
    def is_speech(self, audio_data):
        """Check if audio contains speech"""
        audio_float = audio_data.astype(np.float32) / 32768.0
        rms = np.sqrt(np.mean(audio_float ** 2))
        return rms > self.threshold
    
    def detect_speech_segments(self, audio_data, window_size=0.5):
        """
        Find speech segments in audio
        
        Returns list of (start_time, end_time) tuples
        """
        window_samples = int(window_size * self.sample_rate)
        segments = []
        in_speech = False
        start_time = 0
        
        for i in range(0, len(audio_data), window_samples):
            window = audio_data[i:i+window_samples]
            
            if self.is_speech(window):
                if not in_speech:
                    start_time = i / self.sample_rate
                    in_speech = True
            else:
                if in_speech:
                    end_time = i / self.sample_rate
                    segments.append((start_time, end_time))
                    in_speech = False
        
        return segments

# Usage
vad = SimpleVAD(threshold=0.02)
audio = sd.rec(int(5 * 16000), samplerate=16000, channels=1, dtype='int16')
sd.wait()

if vad.is_speech(audio):
    print("Speech detected!")
    segments = vad.detect_speech_segments(audio)
    print(f"Speech segments: {segments}")
```

### Example 2: Advanced VAD with Silero

```python
import torch
import torchaudio

class SileroVAD:
    """Advanced VAD using Silero model"""
    
    def __init__(self):
        # Load pre-trained Silero VAD model
        self.model, utils = torch.hub.load(
            repo_or_dir='snakers4/silero-vad',
            model='silero_vad',
            force_reload=False
        )
        self.get_speech_timestamps = utils[0]
    
    def detect_speech(self, audio_data, sample_rate=16000):
        """
        Detect speech using neural network
        
        Returns list of speech timestamps
        """
        # Convert to tensor
        audio_tensor = torch.from_numpy(audio_data).float()
        
        # Get speech timestamps
        speech_timestamps = self.get_speech_timestamps(
            audio_tensor,
            self.model,
            sampling_rate=sample_rate
        )
        
        return speech_timestamps

# Usage
vad = SileroVAD()
audio = record_audio(duration=5.0)
timestamps = vad.detect_speech(audio)
print(f"Speech found at: {timestamps}")
```

### Example 3: Basic ASR with Whisper

```python
import whisper
import numpy as np

class WhisperASR:
    """Speech-to-Text using OpenAI Whisper"""
    
    def __init__(self, model_size="base"):
        """
        Initialize Whisper model
        
        Args:
            model_size: tiny, base, small, medium, large
        """
        print(f"Loading Whisper {model_size} model...")
        self.model = whisper.load_model(model_size)
        print("Model loaded!")
    
    def transcribe(self, audio_data, language=None):
        """
        Transcribe audio to text
        
        Args:
            audio_data: Audio samples (numpy array)
            language: Language code (e.g., 'en', 'es') or None for auto-detect
        
        Returns:
            Transcribed text
        """
        # Whisper expects float32 audio normalized to [-1, 1]
        audio_float = audio_data.astype(np.float32) / 32768.0
        
        # Transcribe
        result = self.model.transcribe(
            audio_float,
            language=language,
            task="transcribe"
        )
        
        return result["text"]
    
    def transcribe_with_timestamps(self, audio_data):
        """Transcribe with word-level timestamps"""
        audio_float = audio_data.astype(np.float32) / 32768.0
        
        result = self.model.transcribe(
            audio_float,
            word_timestamps=True
        )
        
        return result

# Usage
asr = WhisperASR(model_size="base")

# Record audio
audio = record_audio(duration=5.0)

# Transcribe
text = asr.transcribe(audio)
print(f"Transcription: {text}")
```

### Example 4: Faster-Whisper (Optimized)

```python
from faster_whisper import WhisperModel

class FasterWhisperASR:
    """Optimized Whisper for faster inference"""
    
    def __init__(self, model_size="base", device="cpu"):
        """
        Initialize Faster-Whisper
        
        Args:
            model_size: tiny, base, small, medium, large
            device: cpu or cuda
        """
        self.model = WhisperModel(
            model_size,
            device=device,
            compute_type="int8"  # Quantization for speed
        )
    
    def transcribe(self, audio_data, language=None):
        """Transcribe audio to text"""
        audio_float = audio_data.astype(np.float32) / 32768.0
        
        # Transcribe (returns generator)
        segments, info = self.model.transcribe(
            audio_float,
            language=language,
            beam_size=5
        )
        
        # Combine all segments
        text = " ".join([segment.text for segment in segments])
        
        return text.strip()
    
    def transcribe_streaming(self, audio_data):
        """Transcribe with streaming results"""
        audio_float = audio_data.astype(np.float32) / 32768.0
        
        segments, info = self.model.transcribe(audio_float)
        
        for segment in segments:
            yield {
                'text': segment.text,
                'start': segment.start,
                'end': segment.end
            }

# Usage
asr = FasterWhisperASR(model_size="base")
audio = record_audio(duration=5.0)
text = asr.transcribe(audio)
print(f"Transcription: {text}")
```

---

## Complete VAD + ASR Pipeline

```python
import numpy as np
import sounddevice as sd
from faster_whisper import WhisperModel

class VoiceTranscriptionPipeline:
    """Complete VAD + ASR pipeline"""
    
    def __init__(self, vad_threshold=0.02, model_size="base"):
        self.vad_threshold = vad_threshold
        self.sample_rate = 16000
        
        # Load ASR model
        print("Loading Whisper model...")
        self.asr_model = WhisperModel(model_size, device="cpu", compute_type="int8")
        print("Ready!")
    
    def is_speech(self, audio_data):
        """VAD: Check if audio contains speech"""
        audio_float = audio_data.astype(np.float32) / 32768.0
        rms = np.sqrt(np.mean(audio_float ** 2))
        return rms > self.vad_threshold
    
    def transcribe_if_speech(self, audio_data):
        """
        Complete pipeline: VAD → ASR
        
        Returns:
            Transcription if speech detected, None otherwise
        """
        # Step 1: VAD
        if not self.is_speech(audio_data):
            print("No speech detected (silence)")
            return None
        
        print("Speech detected! Transcribing...")
        
        # Step 2: ASR
        audio_float = audio_data.astype(np.float32) / 32768.0
        segments, _ = self.asr_model.transcribe(audio_float)
        text = " ".join([segment.text for segment in segments])
        
        return text.strip()
    
    def record_and_transcribe(self, duration=5.0):
        """Record audio and transcribe if speech detected"""
        print(f"\n🎤 Recording for {duration} seconds...")
        
        audio = sd.rec(
            int(duration * self.sample_rate),
            samplerate=self.sample_rate,
            channels=1,
            dtype='int16'
        )
        sd.wait()
        
        print("Recording complete!")
        
        # Process with VAD + ASR
        result = self.transcribe_if_speech(audio)
        
        if result:
            print(f"📝 Transcription: \"{result}\"")
        else:
            print("⚠️  No speech detected")
        
        return result

# Usage
pipeline = VoiceTranscriptionPipeline(model_size="base")

# Record and transcribe
text = pipeline.record_and_transcribe(duration=5.0)
```

---

## Key Differences: VAD vs ASR

| Aspect | VAD | ASR |
|--------|-----|-----|
| **Purpose** | Detect speech presence | Convert speech to text |
| **Input** | Audio | Audio |
| **Output** | Boolean (speech/silence) | Text |
| **Speed** | Very fast (milliseconds) | Slower (seconds) |
| **Complexity** | Simple algorithms | Complex neural networks |
| **Use Case** | Pre-filter for ASR | Actual transcription |
| **Cost** | Negligible | Significant (compute/API) |

---

## When to Use Each

### Use VAD When:
- ✅ Detecting when user starts/stops speaking
- ✅ Filtering out silence before ASR
- ✅ Implementing push-to-talk alternatives
- ✅ Reducing ASR costs (don't transcribe silence)
- ✅ Real-time conversation systems

### Use ASR When:
- ✅ Need actual text from speech
- ✅ Building voice commands
- ✅ Creating transcripts
- ✅ Enabling voice search
- ✅ Voice-controlled applications

### Use Both Together:
```
Audio Stream → VAD → (if speech) → ASR → Text
```

This is the most efficient approach for voice agents!

---

## Performance Comparison

### VAD Performance
- **Latency**: 1-10ms
- **CPU Usage**: Very low
- **Memory**: Minimal
- **Accuracy**: 95-99% for clear audio

### ASR Performance (Whisper Base)
- **Latency**: 200-500ms
- **CPU Usage**: High
- **Memory**: ~1GB
- **Accuracy**: 90-95% for clear English

---

## Next Steps

In **Day 2**, you'll implement:
1. Real Whisper ASR integration
2. Advanced VAD with Silero
3. Live transcription pipeline
4. Streaming ASR for real-time use

This explanation gives you the foundation to understand how voice agents "hear" and "understand" speech!