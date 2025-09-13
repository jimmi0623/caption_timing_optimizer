import pysrt
import argparse
from datetime import timedelta

def shift_subtitles(file_path, output_path, shift_ms):
    """
    Shift subtitle timings by a specified number of milliseconds.
    Positive values delay subtitles, negative values advance them.
    """
    subs = pysrt.open(file_path)
    delta = timedelta(milliseconds=shift_ms)

    for sub in subs:
        sub.start = sub.start + delta
        sub.end = sub.end + delta

    subs.save(output_path, encoding='utf-8')
    print(f"✅ Shifted subtitles saved to {output_path}")

def main():
    parser = argparse.ArgumentParser(description="Caption Timing Optimizer")
    parser.add_argument("--file", required=True, help="Path to input .srt file")
    parser.add_argument("--output", required=True, help="Path for adjusted .srt file")
    parser.add_argument("--shift", type=int, required=True,
                        help="Shift in milliseconds (positive delays, negative advances)")
    args = parser.parse_args()

    shift_subtitles(args.file, args.output, args.shift)

if __name__ == "__main__":
    main()
