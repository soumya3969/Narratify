"""
Text-to-Speech Engine Module
Handles speech synthesis using pyttsx3 (offline) and gTTS (for MP3 export).
"""

import pyttsx3
import threading
import os
from gtts import gTTS
from text_processor import split_into_chunks


class TextToSpeechEngine:
    """
    Text-to-Speech engine with playback control and MP3 export.
    Uses pyttsx3 for real-time playback and gTTS for MP3 export.
    """
    
    def __init__(self):
        self._engine = pyttsx3.init()
        self._speaking = False
        self._paused = False
        self._stop_requested = False
        self._current_text = ""
        self._speech_thread = None
        
        # Default settings
        self._rate = 150  # Words per minute
        self._volume = 1.0  # 0.0 to 1.0
        
        # Apply default settings
        self._engine.setProperty('rate', self._rate)
        self._engine.setProperty('volume', self._volume)
    
    def set_rate(self, rate: int):
        """
        Set speech rate.
        
        Args:
            rate: Words per minute (50-300)
        """
        self._rate = max(50, min(300, rate))
        self._engine.setProperty('rate', self._rate)
    
    def set_volume(self, volume: float):
        """
        Set speech volume.
        
        Args:
            volume: Volume level (0.0 to 1.0)
        """
        self._volume = max(0.0, min(1.0, volume))
        self._engine.setProperty('volume', self._volume)
    
    def get_rate(self) -> int:
        """Get current speech rate."""
        return self._rate
    
    def get_volume(self) -> float:
        """Get current volume level."""
        return self._volume
    
    def speak(self, text: str, callback=None):
        """
        Speak text asynchronously.
        
        Args:
            text: Text to speak
            callback: Optional callback when speech completes
        """
        if self._speaking:
            self.stop()
        
        self._current_text = text
        self._stop_requested = False
        self._speaking = True
        self._paused = False
        
        def speak_thread():
            try:
                self._engine.say(text)
                self._engine.runAndWait()
            except Exception as e:
                print(f"Speech error: {e}")
            finally:
                self._speaking = False
                if callback and not self._stop_requested:
                    callback()
        
        self._speech_thread = threading.Thread(target=speak_thread, daemon=True)
        self._speech_thread.start()
    
    def stop(self):
        """Stop current speech."""
        self._stop_requested = True
        self._speaking = False
        self._paused = False
        try:
            self._engine.stop()
        except:
            pass
        # Reinitialize engine for next use
        try:
            self._engine = pyttsx3.init()
            self._engine.setProperty('rate', self._rate)
            self._engine.setProperty('volume', self._volume)
        except:
            pass
    
    def is_speaking(self) -> bool:
        """Check if currently speaking."""
        return self._speaking
    
    def export_to_mp3(self, text: str, filepath: str, lang: str = 'en', 
                      progress_callback=None) -> bool:
        """
        Export text to MP3 file using gTTS.
        
        Args:
            text: Text to convert
            filepath: Output file path
            lang: Language code (default 'en')
            progress_callback: Callback function(progress, message)
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Split text into chunks for gTTS
            chunks = split_into_chunks(text, max_chars=5000)
            total_chunks = len(chunks)
            
            if total_chunks == 1:
                # Single chunk - simple export
                if progress_callback:
                    progress_callback(0.3, "Generating audio...")
                
                tts = gTTS(text=text, lang=lang)
                tts.save(filepath)
                
                if progress_callback:
                    progress_callback(1.0, "Export complete!")
                return True
            else:
                # Multiple chunks - need to combine
                import tempfile
                from pydub import AudioSegment
                
                combined = AudioSegment.empty()
                temp_files = []
                
                for i, chunk in enumerate(chunks):
                    if progress_callback:
                        progress = (i / total_chunks) * 0.9
                        progress_callback(progress, f"Processing chunk {i+1}/{total_chunks}...")
                    
                    # Create temp file for this chunk
                    temp_path = os.path.join(tempfile.gettempdir(), f"tts_chunk_{i}.mp3")
                    temp_files.append(temp_path)
                    
                    tts = gTTS(text=chunk, lang=lang)
                    tts.save(temp_path)
                    
                    # Add to combined audio
                    audio = AudioSegment.from_mp3(temp_path)
                    combined += audio
                
                # Export combined audio
                if progress_callback:
                    progress_callback(0.95, "Saving audio file...")
                
                combined.export(filepath, format="mp3")
                
                # Cleanup temp files
                for temp_file in temp_files:
                    try:
                        os.remove(temp_file)
                    except:
                        pass
                
                if progress_callback:
                    progress_callback(1.0, "Export complete!")
                return True
                
        except ImportError:
            # pydub not available, use simple single-chunk export
            try:
                if progress_callback:
                    progress_callback(0.3, "Generating audio...")
                
                # Use first 5000 chars if text is too long
                export_text = text[:5000] if len(text) > 5000 else text
                tts = gTTS(text=export_text, lang=lang)
                tts.save(filepath)
                
                if progress_callback:
                    progress_callback(1.0, "Export complete!")
                return True
            except Exception as e:
                if progress_callback:
                    progress_callback(0, f"Error: {str(e)}")
                return False
        except Exception as e:
            if progress_callback:
                progress_callback(0, f"Error: {str(e)}")
            return False
    
    def get_available_voices(self) -> list:
        """Get list of available voices."""
        voices = self._engine.getProperty('voices')
        return [(v.id, v.name) for v in voices]
    
    def set_voice(self, voice_id: str):
        """Set the voice to use."""
        self._engine.setProperty('voice', voice_id)
