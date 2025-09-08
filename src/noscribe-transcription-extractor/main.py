from faster_whisper import WhisperModel
import ffmpeg
import os
import re

def txt_to_srt(txt_file, srt_file="subtitles.srt"):
    def format_timestamp(seconds):
        h = int(seconds // 3600)
        m = int((seconds % 3600) // 60)
        s = int(seconds % 60)
        ms = int((seconds - int(seconds)) * 1000)
        return f"{h:02}:{m:02}:{s:02},{ms:03}"

    pattern = re.compile(r"\[(\d+\.?\d*)s\s*->\s*(\d+\.?\d*)s\]\s*(.*)")
    
    with open(txt_file, "r", encoding="utf-8") as f:
        lines = f.readlines()

    with open(srt_file, "w", encoding="utf-8") as f:
        index = 1
        for line in lines:
            match = pattern.match(line.strip())
            if match:
                start_sec = float(match.group(1))
                end_sec = float(match.group(2))
                text = match.group(3).strip()
                f.write(f"{index}\n")
                f.write(f"{format_timestamp(start_sec)} --> {format_timestamp(end_sec)}\n")
                f.write(f"{text}\n\n")
                index += 1

    print(f"SRT file created: {srt_file}")

video_path = r"F:\tst.mp4"
audio_path = "temp_audio.wav"

#Extract audio from video using ffmpeg
ffmpeg_path = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "bin", "ffmpeg.exe")
)

try:
    (
        ffmpeg
        .input(video_path)
        .output(audio_path, ac=1, ar="16k")
        .overwrite_output()
        .run(cmd=ffmpeg_path)  #no quiet=True
    )
except ffmpeg.Error as e:
    print("FFmpeg stdout:\n", e.stdout.decode() if e.stdout else "")
    print("FFmpeg stderr:\n", e.stderr.decode() if e.stderr else "")
    raise

#Load Whisper model
model_dir = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "model") #path from main.py to project/model
)
model = WhisperModel(model_dir, device="cpu", compute_type="int8")

#Transcribe the audio
segments, info = model.transcribe(
    audio_path, 
    beam_size=5,
    language="de"
)

#Save transcript to a text file
with open("transcript.txt", "w", encoding="utf-8") as f:
    for segment in segments:
        line = f"[{segment.start:.2f}s -> {segment.end:.2f}s] {segment.text}"
        print(line)
        f.write(line + "\n")

#Clean up temp audio
os.remove(audio_path)

#Convert txt to srt
txt_to_srt("transcript.txt", "subtitles.srt")