# NoScribe Transcription Extractor CLI

A command-line tool to extract transcriptions from audio or video files using **NoScribe**. Generates both `.txt` and `.srt` outputs.  

---

## 🚀 Features
- Extract transcriptions from audio or video files.  
- Supports multiple languages.  
- Generates **TXT** and **SRT** subtitle files.  
- Specify custom paths for `ffmpeg` and NoScribe model.

---

## ⚙️ Usage

Run the CLI executable from the command line:

```bash
NoScribeTranscriptionExtractor.exe --audiopath "path\to\audio.wav" \
                                   --language "en" \
                                   --txtpath "output\transcription.txt" \
                                   --srtpath "output\subtitles.srt" \
                                   --ffmpegpath "path\to\ffmpeg.exe" \
                                   --modelpath "path\to\noscribe\model" \
                                   [--videopath "path\to\video.mp4"] \
                                   [--removetxt True]
