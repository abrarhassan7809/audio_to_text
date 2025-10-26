# 🎙️ Japanese Audio to Text Transcriber

This Python project converts **Japanese-language MP3 audio files** into **well-formatted text files** with natural paragraph spacing using **OpenAI Whisper**.

---

## 📋 Features

✅ Transcribes Japanese speech to text  
✅ Maintains natural paragraph structure  
✅ Fast and accurate (optimized Whisper model)  
✅ Supports MP3, WAV, and M4A files  
✅ Output saved as UTF-8 encoded `.txt` file  

---

## 🧠 Requirements

Make sure you have **Python 3.8+** installed.

### Install dependencies
```bash
pip install openai-whisper torch ffmpeg-python
```

🚀 How to Use

Place your Japanese MP3 file in the project folder.
Update the filename in the Python script (e.g., audio_path = "your_audio.mp3").
Run the script:
python main.py

The transcribed text will be saved as:
transcription_formatted.txt