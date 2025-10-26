import whisper
import ffmpeg
from tqdm import tqdm

# Load the Whisper model (you can choose "tiny", "base", "small", "medium", or "large")

# model = whisper.load_model("small").to("cuda")
model = whisper.load_model("small")

# Path to your audio file
audio_path = "japn-audio2.mp3"
print("🎧 Loading and transcribing... please wait.")

# Get audio duration (in seconds)
probe = ffmpeg.probe(audio_path)
duration = float(probe['format']['duration'])

# Transcribe the audio
result = model.transcribe(audio_path, language="ja", verbose=False)

# Collect paragraphs from segments
paragraphs = []
current_paragraph = ""
last_end = 0.0

print(f"\n🕒 Audio length: {duration/60:.1f} minutes")
print("⏳ Generating text with progress:\n")

last_percent = -1
for seg in result["segments"]:
    text = seg["text"].strip()
    start = seg["start"]
    end = seg["end"]

    # Calculate percent progress
    percent = int((end / duration) * 100)

    # Print progress only when it changes
    if percent != last_percent:
        print(f"\r📈 Extracted {percent}% text from audio...", end="")
        last_percent = percent

    # Split paragraphs by silence
    if start - last_end > 3.0 and current_paragraph:
        paragraphs.append(current_paragraph.strip())
        current_paragraph = text
    else:
        current_paragraph += " " + text
    last_end = end

print("\r📈 Extracted 100% text from audio ✅")

# Append last paragraph
if current_paragraph:
    paragraphs.append(current_paragraph.strip())

# Join paragraphs with line breaks
formatted_text = "\n\n".join(paragraphs)

# Save as UTF-8 text file
output_file = "extracted_data.txt"
with open(output_file, "w", encoding="utf-8") as f:
    f.write(formatted_text)

print("\n✅ Transcription complete!")
print(f"📁 Saved as: {output_file}")
