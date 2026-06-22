# 🔊 Audio Processing Concepts Explained

## Essential Audio Terminologies for Voice Agents

This guide explains key audio processing concepts used in voice agents: **Normalization**, **RMS**, and **Threshold**.

---

## 1. 📊 Normalization

### What is Normalization?

**Normalization** is the process of adjusting audio volume to a standard level. Think of it like adjusting the volume knob to a consistent setting.

### Why Do We Need It?

Different microphones and recording conditions produce audio at different volumes:
- 🎤 Cheap microphone → Quiet audio
- 🎙️ Professional microphone → Loud audio
- 📱 Phone microphone → Medium audio

Without normalization, your voice agent would:
- ❌ Miss quiet speech (can't hear it)
- ❌ Get overwhelmed by loud speech (distortion)
- ❌ Have inconsistent performance

### How Normalization Works

```
Original Audio:  [Very Quiet] → Normalize → [Standard Volume]
Original Audio:  [Very Loud]  → Normalize → [Standard Volume]
```

### Types of Normalization

#### 1. **Peak Normalization**
Adjusts so the loudest part reaches a target level.

```python
def peak_normalize(audio, target_peak=0.9):
    """
    Normalize audio so peak reaches target level.
    
    Args:
        audio: Audio samples (-1.0 to 1.0)
        target_peak: Target peak level (0.0 to 1.0)
    
    Returns:
        Normalized audio
    """
    # Find the current peak (loudest point)
    current_peak = max(abs(audio))
    
    # Calculate scaling factor
    if current_peak > 0:
        scale = target_peak / current_peak
        
        # Apply scaling
        normalized = audio * scale
    else:
        normalized = audio
    
    return normalized

# Example
audio = [0.1, 0.2, 0.3, 0.2, 0.1]  # Peak is 0.3
normalized = peak_normalize(audio, target_peak=0.9)
# Result: [0.3, 0.6, 0.9, 0.6, 0.3]  # Peak is now 0.9
```

#### 2. **RMS Normalization** (Better for speech!)
Adjusts based on average loudness, not just the peak.

```python
import numpy as np

def rms_normalize(audio, target_rms=0.1):
    """
    Normalize audio to target RMS level.
    
    Args:
        audio: Audio samples (-1.0 to 1.0)
        target_rms: Target RMS level (0.0 to 1.0)
    
    Returns:
        Normalized audio
    """
    # Calculate current RMS
    current_rms = np.sqrt(np.mean(audio ** 2))
    
    # Calculate scaling factor
    if current_rms > 0:
        scale = target_rms / current_rms
        
        # Apply scaling
        normalized = audio * scale
        
        # Prevent clipping (values > 1.0 or < -1.0)
        normalized = np.clip(normalized, -1.0, 1.0)
    else:
        normalized = audio
    
    return normalized
```

### Visual Example

```
Before Normalization:
Microphone 1: ▁▂▃▂▁     (Quiet - RMS: 0.02)
Microphone 2: ▃▅▇▅▃     (Medium - RMS: 0.10)
Microphone 3: ▅▇█▇▅     (Loud - RMS: 0.30)

After Normalization (target RMS: 0.10):
Microphone 1: ▃▅▇▅▃     (Scaled up)
Microphone 2: ▃▅▇▅▃     (No change)
Microphone 3: ▃▅▇▅▃     (Scaled down)

All now have consistent volume! ✅
```

### Real-World Code Example

```python
import numpy as np
import sounddevice as sd

def record_and_normalize(duration=5.0):
    """Record audio and normalize it."""
    
    # Record audio
    print("🎤 Recording...")
    audio = sd.rec(
        int(duration * 16000),
        samplerate=16000,
        channels=1,
        dtype='int16'
    )
    sd.wait()
    
    # Convert to float (-1.0 to 1.0)
    audio_float = audio.astype(np.float32) / 32768.0
    
    # Check original RMS
    original_rms = np.sqrt(np.mean(audio_float ** 2))
    print(f"Original RMS: {original_rms:.4f}")
    
    # Normalize to target RMS
    target_rms = 0.1
    if original_rms > 0:
        scale = target_rms / original_rms
        normalized = audio_float * scale
        normalized = np.clip(normalized, -1.0, 1.0)
    else:
        normalized = audio_float
    
    # Check new RMS
    new_rms = np.sqrt(np.mean(normalized ** 2))
    print(f"Normalized RMS: {new_rms:.4f}")
    
    return normalized
```

---

## 2. 📈 RMS (Root Mean Square)

### What is RMS?

**RMS** = Root Mean Square = A measure of average audio power/loudness.

Think of it as the "average volume" of audio over time.

### The Math (Simplified)

```
RMS = √(average of all squared samples)

Step by step:
1. Square each audio sample: [0.1, 0.2, 0.3] → [0.01, 0.04, 0.09]
2. Take the average: (0.01 + 0.04 + 0.09) / 3 = 0.0467
3. Take the square root: √0.0467 = 0.216

RMS = 0.216
```

### Why Square Then Square Root?

Because audio has positive AND negative values:

```
Without squaring:
Audio: [+0.5, -0.5, +0.5, -0.5]
Average: (0.5 - 0.5 + 0.5 - 0.5) / 4 = 0  ❌ Wrong! (cancels out)

With squaring:
Audio: [+0.5, -0.5, +0.5, -0.5]
Squared: [0.25, 0.25, 0.25, 0.25]
Average: (0.25 + 0.25 + 0.25 + 0.25) / 4 = 0.25
Square root: √0.25 = 0.5  ✅ Correct!
```

### RMS vs Peak

```
Audio waveform:
     ▲
  0.8│    ╱╲
  0.6│   ╱  ╲
  0.4│  ╱    ╲
  0.2│ ╱      ╲
  0.0├─────────────
 -0.2│          ╲
 -0.4│           ╲╱
     └─────────────►

Peak = 0.8 (highest point)
RMS = 0.4 (average power)
```

**Peak**: Maximum value (0.8)  
**RMS**: Average loudness (0.4)

### Why RMS is Better for Speech Detection

```
Scenario 1: Loud click
Peak: 1.0 (very high!)
RMS: 0.05 (very low - just one spike)
→ Not speech, just noise

Scenario 2: Speaking
Peak: 0.6 (moderate)
RMS: 0.3 (sustained - continuous sound)
→ Likely speech!
```

### Code Example

```python
import numpy as np

def calculate_rms(audio):
    """
    Calculate RMS (Root Mean Square) of audio.
    
    Args:
        audio: Audio samples as numpy array
    
    Returns:
        RMS value (float)
    """
    # Step 1: Square all values
    squared = audio ** 2
    
    # Step 2: Calculate mean (average)
    mean_squared = np.mean(squared)
    
    # Step 3: Take square root
    rms = np.sqrt(mean_squared)
    
    return rms

# Example
audio = np.array([0.1, 0.2, 0.3, 0.2, 0.1])
rms = calculate_rms(audio)
print(f"RMS: {rms:.4f}")  # Output: RMS: 0.1897

# Compare with peak
peak = np.max(np.abs(audio))
print(f"Peak: {peak:.4f}")  # Output: Peak: 0.3000
```

### RMS Levels Guide

```
RMS Value    | Meaning           | Example
-------------|-------------------|------------------
< 0.01       | Silence/Noise     | Empty room
0.01 - 0.05  | Very quiet speech | Whisper
0.05 - 0.15  | Normal speech     | Conversation
0.15 - 0.30  | Loud speech       | Shouting
> 0.30       | Very loud         | Music/Screaming
```

---

## 3. 🎯 Threshold

### What is a Threshold?

A **threshold** is a decision boundary. It's the line that separates "yes" from "no".

```
Is this speech or silence?

Audio RMS: 0.08
Threshold: 0.05

0.08 > 0.05? → YES → It's speech! ✅
```

### Visual Representation

```
Threshold = 0.05
     │
     │                    ╱╲
     │                   ╱  ╲
0.05 ├─────────────────────────────  ← Threshold line
     │        ╱╲       ╱      ╲
     │       ╱  ╲     ╱        ╲
     │      ╱    ╲   ╱          ╲
     │─────────────────────────────
     │ Silence  Speech  Silence
```

Above threshold = Speech  
Below threshold = Silence

### How to Choose a Threshold

#### Too Low (e.g., 0.001)
```
Problem: Everything is detected as speech
- Background noise → Speech ❌
- Breathing → Speech ❌
- Keyboard typing → Speech ❌
Result: Too sensitive!
```

#### Too High (e.g., 0.5)
```
Problem: Nothing is detected as speech
- Normal talking → Silence ❌
- Only shouting → Speech ✅
Result: Not sensitive enough!
```

#### Just Right (e.g., 0.02-0.05)
```
Perfect balance:
- Background noise → Silence ✅
- Normal talking → Speech ✅
- Shouting → Speech ✅
Result: Works well!
```

### Adaptive Threshold

Instead of fixed threshold, adjust based on environment:

```python
class AdaptiveVAD:
    """VAD with adaptive threshold."""
    
    def __init__(self, initial_threshold=0.02):
        self.threshold = initial_threshold
        self.noise_samples = []
    
    def calibrate(self, audio):
        """
        Calibrate threshold based on background noise.
        
        Call this when user is NOT speaking.
        """
        rms = np.sqrt(np.mean(audio ** 2))
        self.noise_samples.append(rms)
        
        # Keep last 10 samples
        if len(self.noise_samples) > 10:
            self.noise_samples.pop(0)
        
        # Set threshold above average noise
        avg_noise = np.mean(self.noise_samples)
        self.threshold = avg_noise * 2.0  # 2x noise level
        
        print(f"Threshold adjusted to: {self.threshold:.4f}")
    
    def is_speech(self, audio):
        """Check if audio is speech."""
        rms = np.sqrt(np.mean(audio ** 2))
        return rms > self.threshold

# Usage
vad = AdaptiveVAD()

# Calibrate with background noise
print("Calibrating... stay silent...")
noise = record_audio(duration=2.0)
vad.calibrate(noise)

# Now detect speech
audio = record_audio(duration=5.0)
if vad.is_speech(audio):
    print("Speech detected!")
```

### Threshold Examples

```python
def demonstrate_thresholds():
    """Show how different thresholds affect detection."""
    
    # Simulate different audio levels
    silence = 0.01      # Very quiet
    whisper = 0.03      # Quiet speech
    normal = 0.10       # Normal speech
    loud = 0.30         # Loud speech
    
    thresholds = [0.02, 0.05, 0.15]
    
    print("\nThreshold Comparison:")
    print("-" * 60)
    print(f"{'Audio Type':<15} {'RMS':<10} {'Threshold':<12} {'Detected?'}")
    print("-" * 60)
    
    for audio_type, rms in [
        ("Silence", silence),
        ("Whisper", whisper),
        ("Normal", normal),
        ("Loud", loud)
    ]:
        for threshold in thresholds:
            detected = "✅ YES" if rms > threshold else "❌ NO"
            print(f"{audio_type:<15} {rms:<10.3f} {threshold:<12.3f} {detected}")
        print()

# Output:
# Audio Type      RMS        Threshold    Detected?
# --------------------------------------------------------
# Silence         0.010      0.020        ❌ NO
# Silence         0.010      0.050        ❌ NO
# Silence         0.010      0.150        ❌ NO
#
# Whisper         0.030      0.020        ✅ YES
# Whisper         0.030      0.050        ❌ NO
# Whisper         0.030      0.150        ❌ NO
#
# Normal          0.100      0.020        ✅ YES
# Normal          0.100      0.050        ✅ YES
# Normal          0.100      0.150        ❌ NO
#
# Loud            0.300      0.020        ✅ YES
# Loud            0.300      0.050        ✅ YES
# Loud            0.300      0.150        ✅ YES
```

---

## 🎯 Putting It All Together

### Complete VAD System

```python
import numpy as np
import sounddevice as sd

class SmartVAD:
    """
    Voice Activity Detection using:
    - Normalization (consistent volume)
    - RMS (measure loudness)
    - Threshold (decide speech vs silence)
    """
    
    def __init__(self, threshold=0.02, target_rms=0.1):
        self.threshold = threshold
        self.target_rms = target_rms
        self.sample_rate = 16000
    
    def normalize(self, audio):
        """Normalize audio to target RMS level."""
        current_rms = np.sqrt(np.mean(audio ** 2))
        
        if current_rms > 0:
            scale = self.target_rms / current_rms
            normalized = audio * scale
            normalized = np.clip(normalized, -1.0, 1.0)
        else:
            normalized = audio
        
        return normalized
    
    def calculate_rms(self, audio):
        """Calculate RMS of audio."""
        return np.sqrt(np.mean(audio ** 2))
    
    def is_speech(self, audio):
        """
        Detect if audio contains speech.
        
        Process:
        1. Normalize audio (consistent volume)
        2. Calculate RMS (measure loudness)
        3. Compare to threshold (decide)
        """
        # Step 1: Normalize
        normalized = self.normalize(audio)
        
        # Step 2: Calculate RMS
        rms = self.calculate_rms(normalized)
        
        # Step 3: Compare to threshold
        is_speech = rms > self.threshold
        
        return is_speech, rms
    
    def analyze(self, audio):
        """Detailed analysis of audio."""
        # Original stats
        original_rms = self.calculate_rms(audio)
        
        # Normalize
        normalized = self.normalize(audio)
        normalized_rms = self.calculate_rms(normalized)
        
        # Detect speech
        is_speech = normalized_rms > self.threshold
        
        # Return detailed info
        return {
            'is_speech': is_speech,
            'original_rms': original_rms,
            'normalized_rms': normalized_rms,
            'threshold': self.threshold,
            'margin': normalized_rms - self.threshold
        }

# Usage Example
vad = SmartVAD(threshold=0.02, target_rms=0.1)

# Record audio
audio = sd.rec(int(5 * 16000), samplerate=16000, channels=1, dtype='int16')
sd.wait()

# Convert to float
audio_float = audio.astype(np.float32) / 32768.0

# Analyze
result = vad.analyze(audio_float)

print("\n📊 Analysis Results:")
print(f"Original RMS:    {result['original_rms']:.4f}")
print(f"Normalized RMS:  {result['normalized_rms']:.4f}")
print(f"Threshold:       {result['threshold']:.4f}")
print(f"Margin:          {result['margin']:.4f}")
print(f"Is Speech?       {'✅ YES' if result['is_speech'] else '❌ NO'}")
```

---

## 📚 Summary

### Normalization
- **What**: Adjust audio to consistent volume
- **Why**: Handle different microphones/volumes
- **How**: Scale audio to target RMS level
- **When**: Before processing audio

### RMS (Root Mean Square)
- **What**: Average audio power/loudness
- **Why**: Better than peak for speech detection
- **How**: √(mean(audio²))
- **When**: To measure audio energy

### Threshold
- **What**: Decision boundary (speech vs silence)
- **Why**: Separate signal from noise
- **How**: Compare RMS to threshold value
- **When**: To detect voice activity

### The Complete Flow

```
Raw Audio
    ↓
Normalize (consistent volume)
    ↓
Calculate RMS (measure loudness)
    ↓
Compare to Threshold (decide)
    ↓
Speech or Silence?
```

---

## 🎓 Practice Exercise

Try adjusting these values and see what happens:

```python
# Experiment with different values
vad = SmartVAD(
    threshold=0.02,    # Try: 0.01, 0.05, 0.10
    target_rms=0.1     # Try: 0.05, 0.15, 0.20
)

# Record and test
audio = record_audio(duration=5.0)
is_speech, rms = vad.is_speech(audio)

print(f"RMS: {rms:.4f}")
print(f"Threshold: {vad.threshold:.4f}")
print(f"Result: {'Speech' if is_speech else 'Silence'}")
```

**Questions to explore:**
1. What happens if threshold is too low?
2. What happens if threshold is too high?
3. How does normalization help?
4. Why is RMS better than peak for speech?

Now you understand the core concepts behind voice activity detection! 🎉