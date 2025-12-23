"""
Audio Player Module
Handles MP3 audio playback using pygame.
"""

import pygame
import os
import threading
import time


class AudioPlayer:
    """
    Audio player for playing MP3 files with playback controls.
    """
    
    def __init__(self):
        # Initialize pygame mixer
        pygame.mixer.init()
        self._current_file = None
        self._playing = False
        self._paused = False
        self._volume = 0.75
        self._position = 0
        self._duration = 0
        self._position_thread = None
        self._position_callback = None
        
        pygame.mixer.music.set_volume(self._volume)
    
    def load(self, filepath: str) -> bool:
        """
        Load an MP3 file for playback.
        
        Args:
            filepath: Path to the MP3 file
            
        Returns:
            True if loaded successfully
        """
        try:
            if not os.path.exists(filepath):
                raise FileNotFoundError(f"File not found: {filepath}")
            
            pygame.mixer.music.load(filepath)
            self._current_file = filepath
            self._position = 0
            
            # Try to get duration (approximate)
            try:
                from mutagen.mp3 import MP3
                audio = MP3(filepath)
                self._duration = audio.info.length
            except:
                self._duration = 0
            
            return True
        except Exception as e:
            print(f"Error loading audio: {e}")
            return False
    
    def play(self):
        """Start or resume playback."""
        if self._paused:
            pygame.mixer.music.unpause()
            self._paused = False
            self._playing = True
        elif self._current_file:
            pygame.mixer.music.play()
            self._playing = True
            self._paused = False
            self._start_position_tracking()
    
    def pause(self):
        """Pause playback."""
        if self._playing:
            pygame.mixer.music.pause()
            self._paused = True
            self._playing = False
    
    def stop(self):
        """Stop playback."""
        pygame.mixer.music.stop()
        self._playing = False
        self._paused = False
        self._position = 0
    
    def set_volume(self, volume: float):
        """
        Set playback volume.
        
        Args:
            volume: Volume level (0.0 to 1.0)
        """
        self._volume = max(0.0, min(1.0, volume))
        pygame.mixer.music.set_volume(self._volume)
    
    def get_volume(self) -> float:
        """Get current volume level."""
        return self._volume
    
    def is_playing(self) -> bool:
        """Check if audio is currently playing."""
        return self._playing and pygame.mixer.music.get_busy()
    
    def is_paused(self) -> bool:
        """Check if audio is paused."""
        return self._paused
    
    def get_position(self) -> float:
        """Get current playback position in seconds."""
        if self._playing:
            return pygame.mixer.music.get_pos() / 1000.0
        return self._position
    
    def get_duration(self) -> float:
        """Get total duration in seconds."""
        return self._duration
    
    def _start_position_tracking(self):
        """Start tracking playback position."""
        def track_position():
            while self._playing:
                if self._position_callback:
                    pos = self.get_position()
                    self._position_callback(pos, self._duration)
                time.sleep(0.5)
        
        self._position_thread = threading.Thread(target=track_position, daemon=True)
        self._position_thread.start()
    
    def set_position_callback(self, callback):
        """Set callback for position updates."""
        self._position_callback = callback
    
    def cleanup(self):
        """Clean up resources."""
        self.stop()
        pygame.mixer.quit()
