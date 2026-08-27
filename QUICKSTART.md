# 🚀 Quick Start Guide

Get started with Caption Generator in 5 minutes!

## Installation

```bash
# 1. Navigate to the project directory
cd "/Users/satyammaurya/Caption maker"

# 2. Activate virtual environment
source venv/bin/activate

# 3. Install dependencies (already done)
pip install -r requirements.txt
```

## Basic Usage

### Example 1: Translate an SRT Caption File

```bash
# Translate video captions and get separate files (en.srt, hi.srt)
python maker.py translate-captions video.srt

# Output:
# ✓ video_translated_en.srt
# ✓ video_translated_hi.srt
```

### Example 2: Combined Output (All Languages in One File)

```bash
# Get all translations in a single file
python maker.py translate-captions movie.srt --format combined --output movie_all_langs.srt

# Output:
# [Original] Hello, how are you?
# [English] Hello, how are you?
# [Hindi] नमस्ते, आप कैसे हैं?
```

### Example 3: Translate VTT Subtitles

```bash
# Convert WebVTT format
python maker.py translate-captions subtitles.vtt --format vtt

# Output:
# ✓ subtitles_translated_en.vtt
# ✓ subtitles_translated_hi.vtt
```

### Example 4: Translate Plain Text

```bash
# Quick translation from command line
python maker.py translate-text "Hello, how are you?"

# Output:
# 📝 Translation Results:
# 
# [Original - English]
# Hello, how are you?
# 
# [Hindi]
# नमस्ते, आप कैसे हैं?
```

### Example 5: Translate from File

```bash
# Translate content of a text file
python maker.py translate-text --file my_text.txt

# Output: Shows translations of all text in the file
```

### Example 6: Add More Languages

```bash
# Translate to English, Hindi, and Spanish
python maker.py translate-captions captions.srt \
  --languages en \
  --languages hi \
  --languages es \
  --format combined

# Output includes Spanish translation alongside English and Hindi
```

## Sample Workflow

### Scenario: You have a video in multiple languages and want bilingual subtitles

```bash
# 1. Extract/get the caption file (e.g., spanish_video.srt)

# 2. Translate to English and Hindi
python maker.py translate-captions spanish_video.srt \
  --output spanish_video_translated.srt \
  --format combined

# 3. You now have: spanish_video_translated.srt with all three languages

# Result file looks like:
# 1
# 00:00:01,000 --> 00:00:05,000
# [Original] ¡Hola! ¿Cómo estás?
# [English] Hello! How are you?
# [Hindi] नमस्ते! तुम कैसे हो?
```

## Supported Input Formats

| Format | Extension | Status |
|--------|-----------|--------|
| SubRip | .srt      | ✅ Supported |
| WebVTT | .vtt      | ✅ Supported |
| Plain Text | .txt  | ✅ Supported |

## Output Options

| Option | Command | Result |
|--------|---------|--------|
| Separate Files | Default | One file per language |
| Combined | `--format combined` | All languages in one file |
| SRT Format | `--format srt` | SRT output |
| VTT Format | `--format vtt` | WebVTT output |

## Command Reference

### Translate Captions
```bash
python maker.py translate-captions INPUT_FILE [OPTIONS]

Options:
  --output, -o      Path to output file
  --format, -f      Output format: srt, vtt, combined
  --languages, -l   Target languages (default: en, hi)
```

### Translate Text
```bash
python maker.py translate-text [TEXT] [OPTIONS]

Options:
  --file, -f        Read from file instead of command line
  --languages, -l   Target languages (default: en, hi)
```

### Get Help
```bash
python maker.py --help
python maker.py translate-captions --help
python maker.py translate-text --help
```

## Common Issues & Solutions

### ❌ Error: "Argos Translate is not installed"

**Solution**:

```bash
pip install -r requirements.txt
```

### ❌ Error: "File not found"

**Solution**: Make sure the input file exists and use the correct path

```bash
ls -la your_file.srt  # Check if file exists
```

### ❌ Translation takes too long

**Solution**: This is normal for large files. Each caption is translated individually.
- 100 captions: ~10-20 seconds
- 1000 captions: ~2-3 minutes

### ⚠️ Some text didn't translate correctly

**Solution**: 
- This can happen with proper nouns, technical terms, or slangy text
- Consider using combined format and reviewing translations manually
- For important projects, review the output

## Tips & Tricks

### 1. Check translation before processing large files
```bash
# Test with the sample file first
python maker.py translate-captions sample.srt --format combined
```

### 2. Use meaningful output names
```bash
python maker.py translate-captions episode_01.srt --output ep01_multilingual.srt --format combined
```

### 3. Process multiple files (bash loop)
```bash
for file in *.srt; do
  python maker.py translate-captions "$file" --format combined
done
```

### 4. Review and edit translations
```bash
# Translate and then review
python maker.py translate-captions input.srt --format combined --output output.srt
# Open output.srt in a text editor to review/correct translations
```

## Next Steps

1. ✅ Install dependencies with `pip install -r requirements.txt`
2. ✅ Try translating the sample.srt file
3. ✅ Process your own caption files
4. 🎉 Enjoy multilingual content!

---

**Need help?** Run `python maker.py --help` for command options.

**Questions?** Check README.md for detailed documentation.
    