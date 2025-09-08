import re

def convert_txt_to_srt(txt_path, srt_path):
    def format_timestamp(seconds):
        h = int(seconds // 3600)
        m = int((seconds % 3600) // 60)
        s = int(seconds % 60)
        ms = int((seconds - int(seconds)) * 1000)
        return f"{h:02}:{m:02}:{s:02},{ms:03}"

    pattern = re.compile(r"\[(\d+\.?\d*)s\s*->\s*(\d+\.?\d*)s\]\s*(.*)")
    
    with open(txt_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    with open(srt_path, "w", encoding="utf-8") as f:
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

    print(f"SRT file created: {srt_path}")
