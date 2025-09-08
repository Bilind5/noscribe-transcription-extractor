import ffmpeg

def convert_video_to_audio(video_path, audio_path, ffmpeg_path):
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