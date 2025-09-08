from services.video_converter import convert_video_to_audio
from services.transcription_extractor import extract_transcription
from services.txt_to_srt_converter import convert_txt_to_srt

import os

video_path = r"F:\tst.mp4"
audio_path = "temp_audio.wav"

ffmpeg_path = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..", "bin", "ffmpeg.exe")
    )

model_path = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "model")
)

txt_path = "temp_txt.txt"

video_filename = os.path.basename(video_path)
filename_without_ext = os.path.splitext(video_filename)[0] 
srt_path = filename_without_ext+".srt"

def extract_transcription_from_video(video_path, audio_path, language, txt_path, srt_path, ffmpeg_path, model_path):
    convert_video_to_audio(video_path, audio_path, ffmpeg_path)
    extract_transcription(audio_path, txt_path, language, model_path)
    os.remove(audio_path) #Clean up temp audio
    convert_txt_to_srt(txt_path, srt_path)
    os.remove(txt_path) #Clean up temp txt