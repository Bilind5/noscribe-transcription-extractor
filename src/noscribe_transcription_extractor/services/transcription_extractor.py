from faster_whisper import WhisperModel

def extract_transcription(audio_path, txt_path, language, model_path):
    model = WhisperModel(model_path, device="cpu", compute_type="int8")
    
    # 'segments' is a generator
    segments_generator, info = model.transcribe(
        audio_path,
        beam_size=5,
        language=language
    )

    # Save transcript to a text file
    with open(txt_path, "w", encoding="utf-8") as f:
        for segment in segments_generator:
            line = f"[{segment.start:.2f}s -> {segment.end:.2f}s] {segment.text}"
            print(line)
            f.write(line + "\n")