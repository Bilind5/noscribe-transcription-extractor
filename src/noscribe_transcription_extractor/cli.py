import argparse
from noscribe_transcription_extractor.core import extract_transcription_from_video

def main():
    parser = argparse.ArgumentParser(
        description="Extract Transcription"
    )
    parser.add_argument("--audiopath", required=True, help="Audio File Path")
    parser.add_argument("--language", required=True, help="Language")
    parser.add_argument("--txtpath", required=True, help="Txt File Path")
    parser.add_argument("--srtpath", required=True, help="Srt File Path")
    parser.add_argument("--ffmpegpath", required=True, help="ffmpeg.exe Path")
    parser.add_argument("--modelpath", required=True, help="NoScribe Model Path")
    parser.add_argument("--videopath", default=None, help="Video Path")
    parser.add_argument("--removetxt", default=True, help="Remove Generated Txt")

    args = parser.parse_args()

    extract_transcription_from_video(
        args.audiopath, 
        args.language, 
        args.txtpath, 
        args.srtpath, 
        args.ffmpegpath, 
        args.modelpath, 
        args.videopath, 
        args.removetxt
    )

if __name__ == "__main__":
    main()