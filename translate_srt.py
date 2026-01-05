import pysrt
from googletrans import Translator
import sys
import os


def translate_srt(input_file, output_file):
    translator = Translator()
    subs = pysrt.open(input_file, encoding="utf-8")
    for sub in subs:
        if sub.text.strip():  # Skip empty subtitles
            try:
                translated = translator.translate(sub.text, src="en", dest="he")
                sub.text = translated.text
            except Exception as e:
                print(f"Translation error for subtitle {sub.index}: {e}")
    subs.save(output_file, encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python translate_srt.py input.srt output.srt")
        sys.exit(1)
    input_file = sys.argv[1]
    output_file = sys.argv[2]
    translate_srt(input_file, output_file)
    print(f"Translated SRT saved to {output_file}")
