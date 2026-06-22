"""
Shared utility modules.
"""

from .audio_utils import (
    AudioConfig,
    record_audio,
    play_audio,
    save_audio,
    load_audio,
    calculate_audio_stats,
    normalize_audio,
    trim_silence,
    generate_tone,
    list_audio_devices
)

from .logger import (
    VoiceAgentLogger,
    get_logger,
    default_logger
)

__all__ = [
    'AudioConfig',
    'record_audio',
    'play_audio',
    'save_audio',
    'load_audio',
    'calculate_audio_stats',
    'normalize_audio',
    'trim_silence',
    'generate_tone',
    'list_audio_devices',
    'VoiceAgentLogger',
    'get_logger',
    'default_logger'
]

# Made with Bob
