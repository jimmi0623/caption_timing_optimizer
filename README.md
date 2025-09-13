# ⏱ Caption Timing Optimizer

## 📝 Description
The **Caption Timing Optimizer** is a Python-based tool that adjusts subtitle timings in `.srt` files.  
It’s useful when captions drift out of sync with video or audio. By shifting timings forward or backward, you can realign captions quickly without manual editing.

---

## ✨ Features
- Shift all captions by a specified number of milliseconds.
- Works with `.srt` subtitle files.
- Simple command-line interface for quick usage.
- Great for maintaining **data quality** in video caption datasets.

---

## 🛠 Requirements
- Python 3.9+
- `pysrt`

Install dependencies:
```bash
pip install pysrt
```

---

## ▶ Usage
1. Clone the repository:
```bash
git clone https://github.com/your-username/caption-timing-optimizer.git
cd caption-timing-optimizer
```
2. Run the optimizer:
```bash
python caption_timing_optimizer.py --file input.srt --output output.srt --shift 500
```
*(The above shifts captions forward by 500 ms. Use negative values like `--shift -500` to move earlier.)*

---

## 📊 Example Output
```
✅ Shifted subtitles saved to adjusted_output.srt
```

---

## 📚 Skills Demonstrated
- **Video Caption Quality**: Synchronizing subtitles with audio/video.
- **Python Scripting**: Automating caption adjustments.
- **Command-Line Tools**: Building lightweight utilities for ML dataset prep.
- **Version Control**: Showcasing Git workflow and project organization.

---

## 📄 License
This project is open-source and available under the MIT License.
