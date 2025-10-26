import whisper
from pydub import AudioSegment
import math
import os
import time
import sys

# Load model (GPU if available) (you can choose "tiny", "base", "small", "medium", or "large")

# model = whisper.load_model("small").to("cuda")
model = whisper.load_model("small")

audio_path = "japn-audio2.mp3"
print("🎧 Preparing audio...")

# Load and get length
audio = AudioSegment.from_file(audio_path)
duration_ms = len(audio)
chunk_length_ms = 60 * 1000  # 1 minute chunks
num_chunks = math.ceil(duration_ms / chunk_length_ms)

print(f"🕒 Total duration: {duration_ms / 60000:.1f} minutes")
print(f"📦 Splitting into {num_chunks} chunks...\n")

paragraphs = []
start_time = time.time()
last_percent = -1

for i in range(num_chunks):
    start_ms = i * chunk_length_ms
    end_ms = min((i + 1) * chunk_length_ms, duration_ms)
    chunk = audio[start_ms:end_ms]

    chunk_path = f"temp_chunk_{i}.wav"
    chunk.export(chunk_path, format="wav")

    # Transcribe each chunk
    result = model.transcribe(chunk_path, language="ja", verbose=False)
    text = result["text"].strip()
    paragraphs.append(text)

    # Calculate and print progress (real-time)
    percent = int(((i + 1) / num_chunks) * 100)
    elapsed = time.time() - start_time

    # Print in a way compatible with Windows terminals
    sys.stdout.write(f"\r📈 Extracted {percent}% text from audio...  ⏱️ {elapsed:.1f}s\n")
    sys.stdout.flush()

    # For Windows, add small sleep to ensure output updates properly
    time.sleep(0.05)

    # Remove temp file
    os.remove(chunk_path)

print("\n📈 Extracted 100% text from audio ✅")

# Merge and save
formatted_text = "\n\n".join(paragraphs)
output_file = "extracted_data.txt"
with open(output_file, "w", encoding="utf-8") as f:
    f.write(formatted_text)

print("\n✅ Transcription complete!")
print(f"📁 Saved as: {output_file}")
