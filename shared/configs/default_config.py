"""
Default Configuration for Voice Agent

Centralized configuration for all voice agent components.
"""

import os
from dataclasses import dataclass
from typing import Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


@dataclass
class AudioConfig:
    """Audio processing configuration."""
    sample_rate: int = 16000
    channels: int = 1
    chunk_size: int = 1024
    dtype: str = 'int16'
    vad_threshold: float = 0.01
    silence_duration: float = 1.0  # seconds of silence to detect end of speech


@dataclass
class ASRConfig:
    """Automatic Speech Recognition configuration."""
    model_name: str = "base"  # tiny, base, small, medium, large
    device: str = "cpu"  # cpu or cuda
    language: Optional[str] = None  # None for auto-detect
    task: str = "transcribe"  # transcribe or translate
    beam_size: int = 5
    best_of: int = 5
    temperature: float = 0.0
    compute_type: str = "int8"  # int8, int16, float16, float32


@dataclass
class LLMConfig:
    """Large Language Model configuration."""
    provider: str = "openai"  # openai, anthropic, local
    model_name: str = "gpt-3.5-turbo"
    api_key: Optional[str] = os.getenv("OPENAI_API_KEY")
    temperature: float = 0.7
    max_tokens: int = 150
    top_p: float = 1.0
    frequency_penalty: float = 0.0
    presence_penalty: float = 0.0
    system_prompt: str = "You are a helpful voice assistant. Keep responses concise and natural for spoken conversation."


@dataclass
class TTSConfig:
    """Text-to-Speech configuration."""
    provider: str = "piper"  # piper, coqui, elevenlabs, gtts
    model_name: str = "en_US-lessac-medium"
    voice_id: Optional[str] = None
    api_key: Optional[str] = os.getenv("ELEVENLABS_API_KEY")
    speed: float = 1.0
    pitch: float = 1.0
    sample_rate: int = 22050


@dataclass
class VoiceAgentConfig:
    """Complete voice agent configuration."""
    audio: AudioConfig = AudioConfig()
    asr: ASRConfig = ASRConfig()
    llm: LLMConfig = LLMConfig()
    tts: TTSConfig = TTSConfig()
    
    # Pipeline settings
    mode: str = "batch"  # batch or streaming
    enable_vad: bool = True
    enable_interruption: bool = False
    max_conversation_turns: int = 10
    conversation_timeout: int = 300  # seconds
    
    # Performance settings
    max_concurrent_requests: int = 10
    timeout_seconds: int = 30
    cache_enabled: bool = True
    
    # Logging
    log_level: str = "INFO"
    log_file: Optional[str] = "logs/voice_agent.log"
    
    # Safety
    content_filter_enabled: bool = True
    max_audio_duration: int = 30  # seconds
    rate_limit_per_minute: int = 60


def get_config() -> VoiceAgentConfig:
    """
    Get the default voice agent configuration.
    
    Returns:
        VoiceAgentConfig instance
    """
    return VoiceAgentConfig()


def get_config_from_env() -> VoiceAgentConfig:
    """
    Get configuration from environment variables.
    
    Returns:
        VoiceAgentConfig instance with values from environment
    """
    config = VoiceAgentConfig()
    
    # Audio settings
    config.audio.sample_rate = int(os.getenv("SAMPLE_RATE", "16000"))
    config.audio.chunk_size = int(os.getenv("CHUNK_SIZE", "1024"))
    
    # ASR settings
    config.asr.model_name = os.getenv("WHISPER_MODEL", "base")
    config.asr.device = os.getenv("DEVICE", "cpu")
    
    # LLM settings
    config.llm.provider = os.getenv("LLM_PROVIDER", "openai")
    config.llm.model_name = os.getenv("LLM_MODEL", "gpt-3.5-turbo")
    config.llm.temperature = float(os.getenv("LLM_TEMPERATURE", "0.7"))
    config.llm.max_tokens = int(os.getenv("MAX_TOKENS", "150"))
    
    # TTS settings
    config.tts.provider = os.getenv("TTS_PROVIDER", "piper")
    config.tts.model_name = os.getenv("TTS_MODEL", "en_US-lessac-medium")
    
    # Pipeline settings
    config.mode = os.getenv("MODE", "batch")
    config.enable_vad = os.getenv("ENABLE_VAD", "True").lower() == "true"
    
    # Logging
    config.log_level = os.getenv("LOG_LEVEL", "INFO")
    
    return config


def print_config(config: VoiceAgentConfig):
    """
    Print configuration in a readable format.
    
    Args:
        config: VoiceAgentConfig instance
    """
    print("\n" + "="*60)
    print("VOICE AGENT CONFIGURATION")
    print("="*60)
    
    print("\n[Audio]")
    print(f"  Sample Rate: {config.audio.sample_rate} Hz")
    print(f"  Channels: {config.audio.channels}")
    print(f"  Chunk Size: {config.audio.chunk_size}")
    
    print("\n[ASR]")
    print(f"  Model: {config.asr.model_name}")
    print(f"  Device: {config.asr.device}")
    print(f"  Language: {config.asr.language or 'auto-detect'}")
    
    print("\n[LLM]")
    print(f"  Provider: {config.llm.provider}")
    print(f"  Model: {config.llm.model_name}")
    print(f"  Temperature: {config.llm.temperature}")
    print(f"  Max Tokens: {config.llm.max_tokens}")
    
    print("\n[TTS]")
    print(f"  Provider: {config.tts.provider}")
    print(f"  Model: {config.tts.model_name}")
    print(f"  Speed: {config.tts.speed}")
    
    print("\n[Pipeline]")
    print(f"  Mode: {config.mode}")
    print(f"  VAD Enabled: {config.enable_vad}")
    print(f"  Interruption: {config.enable_interruption}")
    
    print("\n" + "="*60 + "\n")


# Default configuration instance
default_config = get_config()

# Made with Bob
