"""
Text Processing Module
Handles text cleaning and preparation for text-to-speech conversion.
"""

import re


def clean_text(text: str) -> str:
    """
    Clean and normalize text for better TTS output.
    
    Args:
        text: Raw text extracted from PDF
        
    Returns:
        Cleaned text suitable for TTS
    """
    if not text:
        return ""
    
    # Replace multiple newlines with single newline
    text = re.sub(r'\n{3,}', '\n\n', text)
    
    # Replace multiple spaces with single space
    text = re.sub(r' {2,}', ' ', text)
    
    # Remove form feed and other control characters
    text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]', '', text)
    
    # Fix common PDF extraction issues
    # Remove hyphenation at line breaks
    text = re.sub(r'-\n', '', text)
    
    # Replace single newlines within paragraphs with spaces
    text = re.sub(r'(?<!\n)\n(?!\n)', ' ', text)
    
    # Strip leading and trailing whitespace
    text = text.strip()
    
    return text


def split_into_chunks(text: str, max_chars: int = 5000) -> list:
    """
    Split text into chunks for TTS processing.
    gTTS has limits on text length, so we need to split long texts.
    
    Args:
        text: Text to split
        max_chars: Maximum characters per chunk
        
    Returns:
        List of text chunks
    """
    if len(text) <= max_chars:
        return [text]
    
    chunks = []
    sentences = re.split(r'(?<=[.!?])\s+', text)
    current_chunk = ""
    
    for sentence in sentences:
        if len(current_chunk) + len(sentence) + 1 <= max_chars:
            current_chunk += " " + sentence if current_chunk else sentence
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())
            # Handle sentences longer than max_chars
            if len(sentence) > max_chars:
                # Split by words
                words = sentence.split()
                current_chunk = ""
                for word in words:
                    if len(current_chunk) + len(word) + 1 <= max_chars:
                        current_chunk += " " + word if current_chunk else word
                    else:
                        if current_chunk:
                            chunks.append(current_chunk.strip())
                        current_chunk = word
            else:
                current_chunk = sentence
    
    if current_chunk:
        chunks.append(current_chunk.strip())
    
    return chunks


def estimate_reading_time(text: str, words_per_minute: int = 150) -> float:
    """
    Estimate reading time for text.
    
    Args:
        text: Text to estimate
        words_per_minute: Speaking rate (default 150 wpm)
        
    Returns:
        Estimated time in minutes
    """
    word_count = len(text.split())
    return word_count / words_per_minute
