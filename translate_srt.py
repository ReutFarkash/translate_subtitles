import pysrt
from googletrans import Translator
from tqdm import tqdm
import sys
import os
import time
import argparse


def needs_translation(sub):
    """Check if subtitle needs translation (prefixed if done)."""
    return not sub.text.strip().startswith("[TRANSLATED]")


def translate_srt(input_file, output_file, resume=False, save_every=50):
    checkpoint_file = f"checkpoint.{os.path.basename(output_file)}"
    translator = Translator()

    # Load subs
    subs = pysrt.open(input_file, encoding="utf-8")

    # Resume from checkpoint if exists
    if resume and os.path.exists(checkpoint_file):
        print("Resuming from checkpoint...")
        checkpoint_subs = pysrt.open(checkpoint_file, encoding="utf-8")
        for i, sub in enumerate(subs):
            if i < len(checkpoint_subs):
                subs[i].text = checkpoint_subs[i].text
            else:
                break

    # Filter unprocessed subs for progress
    to_process = [sub for sub in subs if needs_translation(sub)]
    total_to_process = len(to_process)

    # Progress bar
    pbar = tqdm(to_process, total=total_to_process, desc="Translating subtitles")

    save_counter = 0
    for sub in pbar:
        if needs_translation(sub):
            try:
                translated = translator.translate(sub.text, src="en", dest="he")
                sub.text = f"[TRANSLATED] {translated.text}"  # Mark as done
                time.sleep(0.1)  # Rate limit
            except Exception as e:
                print(f"\nError for subtitle {sub.index}: {e}")
                continue

        save_counter += 1
        if save_counter % save_every == 0:
            subs.save(checkpoint_file, encoding="utf-8")
            print(f"\nCheckpoint saved: {save_counter}/{total_to_process}")

    # Final save
    subs.save(output_file, encoding="utf-8")
    if os.path.exists(checkpoint_file):
        os.remove(checkpoint_file)  # Cleanup on completion
    print(f"Final SRT saved to {output_file}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Translate SRT with progress and resume."
    )
    parser.add_argument("input", help="Input SRT file")
    parser.add_argument("output", help="Output SRT file")
    parser.add_argument("--resume", action="store_true", help="Resume from checkpoint")
    parser.add_argument(
        "--save-every", type=int, default=50, help="Save checkpoint every N subs"
    )
    args = parser.parse_args()

    translate_srt(args.input, args.output, args.resume, args.save_every)
