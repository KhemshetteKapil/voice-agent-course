"""
Shared Logger Utility

Consistent logging across the voice agent curriculum.
"""

import logging
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional


class VoiceAgentLogger:
    """Custom logger for voice agent applications."""
    
    def __init__(self, name: str, log_file: Optional[str] = None, level: int = logging.INFO):
        """
        Initialize logger.
        
        Args:
            name: Logger name
            log_file: Optional log file path
            level: Logging level
        """
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)
        
        # Remove existing handlers
        self.logger.handlers = []
        
        # Create formatters
        detailed_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        
        simple_formatter = logging.Formatter(
            '%(levelname)s: %(message)s'
        )
        
        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(level)
        console_handler.setFormatter(simple_formatter)
        self.logger.addHandler(console_handler)
        
        # File handler (if specified)
        if log_file:
            # Create logs directory if it doesn't exist
            log_path = Path(log_file)
            log_path.parent.mkdir(parents=True, exist_ok=True)
            
            file_handler = logging.FileHandler(log_file)
            file_handler.setLevel(level)
            file_handler.setFormatter(detailed_formatter)
            self.logger.addHandler(file_handler)
    
    def debug(self, message: str):
        """Log debug message."""
        self.logger.debug(message)
    
    def info(self, message: str):
        """Log info message."""
        self.logger.info(message)
    
    def warning(self, message: str):
        """Log warning message."""
        self.logger.warning(message)
    
    def error(self, message: str):
        """Log error message."""
        self.logger.error(message)
    
    def critical(self, message: str):
        """Log critical message."""
        self.logger.critical(message)
    
    def log_component(self, component: str, action: str, status: str = "success"):
        """
        Log component action with consistent formatting.
        
        Args:
            component: Component name (e.g., "ASR", "LLM", "TTS")
            action: Action description
            status: Status (success, error, warning)
        """
        emoji = {
            'success': '✅',
            'error': '❌',
            'warning': '⚠️',
            'processing': '🔄'
        }.get(status, '•')
        
        message = f"{emoji} [{component}] {action}"
        
        if status == 'error':
            self.error(message)
        elif status == 'warning':
            self.warning(message)
        else:
            self.info(message)
    
    def log_latency(self, component: str, latency: float):
        """
        Log component latency.
        
        Args:
            component: Component name
            latency: Latency in seconds
        """
        self.info(f"⏱️  [{component}] Latency: {latency:.3f}s")
    
    def log_audio_stats(self, stats: dict):
        """
        Log audio statistics.
        
        Args:
            stats: Dictionary with audio statistics
        """
        self.info(f"🎵 Audio Stats: Duration={stats.get('duration', 0):.2f}s, "
                 f"RMS={stats.get('rms', 0):.3f}, "
                 f"Max={stats.get('max_amplitude', 0):.3f}")


def get_logger(name: str, log_file: Optional[str] = None, level: int = logging.INFO) -> VoiceAgentLogger:
    """
    Get or create a logger instance.
    
    Args:
        name: Logger name
        log_file: Optional log file path
        level: Logging level
        
    Returns:
        VoiceAgentLogger instance
    """
    return VoiceAgentLogger(name, log_file, level)


# Default logger for quick use
default_logger = get_logger("VoiceAgent")

# Made with Bob
