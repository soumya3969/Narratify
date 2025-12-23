# 🎧 PDF to Audiobook Converter

A modern desktop application that converts PDF documents into spoken audio with real-time playback controls and MP3 export functionality.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## ✨ Features

- **📄 PDF Text Extraction** - Load any PDF and extract readable text automatically
- **🔊 Text-to-Speech** - Listen to your documents with natural voice synthesis
- **⏯️ Playback Controls** - Play, pause, and stop audio at any time
- **🎚️ Volume Control** - Adjustable volume slider (0-100%)
- **⚡ Speed Control** - Variable speech rate (0.5x - 2.0x)
- **💾 MP3 Export** - Save your audiobook as an MP3 file
- **🎨 Modern Dark UI** - Sleek, professional interface

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- Windows OS (for pyttsx3 SAPI5 voices)

### Installation

```bash
# Clone or navigate to the project directory
cd "c:\myfiles\Narratify"

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running the App

```bash
# Activate venv (if not already active)
.\venv\Scripts\activate

# Run the application
python main.py
```

---

## 📖 Usage

1. **Launch** the application with `python main.py`
2. **Click** the drop zone to select a PDF file
3. **Press Play** to start listening
4. **Adjust** volume and speed using the sliders
5. **Export** to MP3 for offline listening

---

## 📁 Project Structure

```
├── main.py              # Application entry point
├── pdf_extractor.py     # PDF text extraction (PyMuPDF)
├── text_processor.py    # Text cleaning utilities
├── tts_engine.py        # Text-to-speech engine (pyttsx3/gTTS)
├── audio_player.py      # Audio playback (pygame)
├── gui/
│   ├── app.py           # Main application window
│   ├── controls.py      # Custom UI widgets
│   └── styles.py        # Theme and styling
├── samples/             # Sample PDF files
├── output/              # Exported audio files
└── requirements.txt     # Python dependencies
```

---

## 🛠️ Dependencies

| Package | Purpose |
|---------|---------|
| PyMuPDF | PDF parsing and text extraction |
| pyttsx3 | Offline text-to-speech playback |
| gTTS | Google Text-to-Speech for MP3 export |
| pygame | Audio file playback |

---

## 📝 Notes

- **Offline Playback**: Uses pyttsx3 (no internet required)
- **MP3 Export**: Uses gTTS (requires internet connection)
- **Sample PDFs**: Two sample files included in `samples/` folder

---

## 📄 License

This project is open source and available under the MIT License.

---

<p align="center">
  Made with ❤️ using Python and Tkinter By <a href="https://github.com/soumya3969">Soumya🌟</a>
</p>
