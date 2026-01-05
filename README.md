SRT English to Hebrew Translator
This Python script translates English SRT subtitle files to Hebrew using Google Translate, with tqdm progress bar, intermediate checkpoint saves for resumability, and error handling. Ideal for TV shows or videos.

Features
Parses SRT files preserving timings and structure.

Real-time progress bar with ETA.

Auto-saves checkpoints every N subtitles (default 50) to resume after interruptions.

Skips empty subtitles; keeps originals on translation errors.

Hebrew UTF-8 output ready for media players.
​

Requirements
Python 3.6+.

Libraries:

text
pip install pysrt googletrans==4.0.0rc1 tqdm
Note: googletrans is unofficial; use version 4.0.0rc1 for compatibility. Rate-limited by Google (~10/sec).
​

Quick Start
Save the script as translate_srt.py.

Run:

text
python translate_srt.py your_english.srt hebrew_output.srt
Progress shows in terminal; checkpoints auto-save as checkpoint.hebrew_output.srt.

Full Usage
text
python translate_srt.py <input.srt> <output.srt> [options]

Options:
  --resume          Resume from checkpoint (skips translated subs).
  --save-every N    Save checkpoint every N subtitles (default: 50).
Batch example:

text
for f in *.srt; do python translate_srt.py "$f" "he_$f" --save-every 100; done
To resume: python translate_srt.py input.srt output.srt --resume
​

How It Works
Loads SRT with pysrt.

Translates non-empty text blocks to Hebrew ('he').

Marks translated subs with [TRANSLATED] prefix internally.

Saves final clean output; cleans checkpoints on completion.

Troubleshooting
Rate limit errors: Increase time.sleep(0.1) in code or use --save-every 20.

Encoding issues: Ensure input is UTF-8; Hebrew output is always UTF-8.

Long files: For 5000+ subs, expect 10-30 min; resume if interrupted.

Better quality: Manual review post-translation; consider DeepL or paid APIs for production.
​

Errors: Check console; script continues on failures.

Limitations
Machine translation; not perfect for slang/context.

Unofficial Google API may change/break.

No styling/positioning translation (SRT text only).

License
MIT - Free to use/modify. Contributions welcome via GitHub fork.