from noscribe_transcription_extractor.services.video_converter import convert_video_to_audio
from noscribe_transcription_extractor.services.transcription_extractor import extract_transcription
from noscribe_transcription_extractor.services.txt_to_srt_converter import convert_txt_to_srt

import os

def extract_transcription_from_video(
        audio_path, 
        language, 
        txt_path, 
        srt_path, 
        ffmpeg_path, 
        model_path,
        video_path = None,
        remove_txt = True
    ):
    if video_path is not None:
        convert_video_to_audio(video_path, audio_path, ffmpeg_path)
    extract_transcription(audio_path, txt_path, language, model_path)
    if video_path is not None:
        os.remove(audio_path) #Clean up temp audio
    convert_txt_to_srt(txt_path, srt_path)
    if remove_txt:
        os.remove(txt_path) #Clean up temp txt

extract_transcription_from_video(
     "temp_audio.wav",  "de", "temp_txt.txt", "temp_txt.srt", r"C:\Users\bilin\OneDrive\Desktop\bin\ffmpeg.exe", r"C:\Users\bilin\OneDrive\Desktop\model", r"F:\tst.mp4"
)