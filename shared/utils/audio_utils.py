"""
Shared Audio Utilities

Common audio processing functions used across the voice agent curriculum.
"""

import numpy as np
import sounddevice as sd
import soundfile as sf
from typing import Optional, Tuple
import wave
import io


class AudioConfig:
    """Standard audio configuration for the voice agent."""
    SAMPLE_RATE = 16000  # 16kHz for speech
    CHANNELS = 1  # Mono
    DTYPE = 'int16'  # 16-bit audio
    CHUNK_SIZE = 1024  # Buffer size


def record_audio(duration: float, sample_rate: int = AudioConfig.SAMPLE_RATE) -> Optional[np.ndarray]:
    """
    Record audio from the microphone.
    
    Args:
        duration: Recording duration in seconds
        sample_rate: Sample rate in Hz
        
    Returns:
        Audio data as numpy array, or None if recording failed
    """
    try:
        print(f"🎤 Recording for {duration} seconds...")
        audio_data = sd.rec(
            int(duration * sample_rate),
            samplerate=sample_rate,
            channels=AudioConfig.CHANNELS,
            dtype=AudioConfig.DTYPE
        )
        sd.wait()
        print("✅ Recording complete")
        return audio_data
    except Exception as e:
        print(f"❌ Recording failed: {e}")
        return None


def play_audio(audio_data: np.ndarray, sample_rate: int = AudioConfig.SAMPLE_RATE) -> bool:
    """
    Play audio through speakers.
    
    Args:
        audio_data: Audio data as numpy array
        sample_rate: Sample rate in Hz
        
    Returns:
        True if playback successful, False otherwise
    """
    try:
        sd.play(audio_data, sample_rate)
        sd.wait()
        return True
    except Exception as e:
        print(f"❌ Playback failed: {e}")
        return False


def save_audio(audio_data: np.ndarray, filename: str, sample_rate: int = AudioConfig.SAMPLE_RATE) -> bool:
    """
    Save audio to a WAV file.
    
    Args:
        audio_data: Audio data as numpy array
        filename: Output filename
        sample_rate: Sample rate in Hz
        
    Returns:
        True if save successful, False otherwise
    """
    try:
        sf.write(filename, audio_data, sample_rate)
        return True
    except Exception as e:
        print(f"❌ Save failed: {e}")
        return False


def load_audio(filename: str) -> Tuple[Optional[np.ndarray], Optional[int]]:
    """
    Load audio from a WAV file.
    
    Args:
        filename: Input filename
        
    Returns:
        Tuple of (audio_data, sample_rate) or (None, None) if failed
    """
    try:
        audio_data, sample_rate = sf.read(filename)
        return audio_data, sample_rate
    except Exception as e:
        print(f"❌ Load failed: {e}")
        return None, None


def calculate_audio_stats(audio_data: np.ndarray) -> dict:
    """
    Calculate statistics for audio data.
    
    Args:
        audio_data: Audio data as numpy array
        
    Returns:
        Dictionary with audio statistics
    """
    audio_float = audio_data.astype(np.float32) / 32768.0
    
    return {
        'duration': len(audio_data) / AudioConfig.SAMPLE_RATE,
        'max_amplitude': float(np.max(np.abs(audio_float))),
        'rms': float(np.sqrt(np.mean(audio_float**2))),
        'samples': len(audio_data),
        'is_silent': np.max(np.abs(audio_float)) < 0.01
    }


def normalize_audio(audio_data: np.ndarray, target_level: float = 0.5) -> np.ndarray:
    """
    Normalize audio to a target level.
    
    Args:
        audio_data: Audio data as numpy array
        target_level: Target RMS level (0.0 to 1.0)
        
    Returns:
        Normalized audio data
    """
    audio_float = audio_data.astype(np.float32) / 32768.0
    current_rms = np.sqrt(np.mean(audio_float**2))
    
    if current_rms > 0:
        scale_factor = target_level / current_rms
        audio_float = audio_float * scale_factor
        audio_float = np.clip(audio_float, -1.0, 1.0)
    
    return (audio_float * 32767).astype(np.int16)


def trim_silence(audio_data: np.ndarray, threshold: float = 0.01) -> np.ndarray:
    """
    Trim silence from the beginning and end of audio.
    
    Args:
        audio_data: Audio data as numpy array
        threshold: Amplitude threshold for silence detection
        
    Returns:
        Trimmed audio data
    """
    audio_float = audio_data.astype(np.float32) / 32768.0
    
    # Find first and last non-silent samples
    non_silent = np.abs(audio_float) > threshold
    if not np.any(non_silent):
        return audio_data
    
    first_sound = np.argmax(non_silent)
    last_sound = len(audio_float) - np.argmax(non_silent[::-1])
    
    return audio_data[first_sound:last_sound]


def generate_tone(frequency: float, duration: float, sample_rate: int = AudioConfig.SAMPLE_RATE) -> np.ndarray:
    """
    Generate a sine wave tone.
    
    Args:
        frequency: Frequency in Hz
        duration: Duration in seconds
        sample_rate: Sample rate in Hz
        
    Returns:
        Audio data as numpy array
    """
    t = np.linspace(0, duration, int(sample_rate * duration))
    audio = np.sin(2 * np.pi * frequency * t) * 0.3
    return (audio * 32767).astype(np.int16)


def audio_to_wav_bytes(audio_data: np.ndarray, sample_rate: int = AudioConfig.SAMPLE_RATE) -> bytes:
    """
    Convert audio data to WAV format bytes.
    
    Args:
        audio_data: Audio data as numpy array
        sample_rate: Sample rate in Hz
        
    Returns:
        WAV file as bytes
    """
    buffer = io.BytesIO()
    sf.write(buffer, audio_data, sample_rate, format='WAV')
    return buffer.getvalue()


def wav_bytes_to_audio(wav_bytes: bytes) -> Tuple[Optional[np.ndarray], Optional[int]]:
    """
    Convert WAV format bytes to audio data.
    
    Args:
        wav_bytes: WAV file as bytes
        
    Returns:
        Tuple of (audio_data, sample_rate) or (None, None) if failed
    """
    try:
        buffer = io.BytesIO(wav_bytes)
        audio_data, sample_rate = sf.read(buffer)
        return audio_data, sample_rate
    except Exception as e:
        print(f"❌ Conversion failed: {e}")
        return None, None


def resample_audio(audio_data: np.ndarray, orig_sr: int, target_sr: int) -> np.ndarray:
    """
    Resample audio to a different sample rate.
    
    Args:
        audio_data: Audio data as numpy array
        orig_sr: Original sample rate
        target_sr: Target sample rate
        
    Returns:
        Resampled audio data
    """
    from scipy import signal
    
    if orig_sr == target_sr:
        return audio_data
    
    # Calculate resampling ratio
    ratio = target_sr / orig_sr
    num_samples = int(len(audio_data) * ratio)
    
    # Resample using scipy
    resampled = signal.resample(audio_data, num_samples)
    
    return resampled.astype(audio_data.dtype)


def list_audio_devices():
    """List all available audio devices."""
    print("\n" + "="*60)
    print("AVAILABLE AUDIO DEVICES")
    print("="*60)
    devices = sd.query_devices()
    print(devices)
    print("="*60 + "\n")

# Made with Bob
