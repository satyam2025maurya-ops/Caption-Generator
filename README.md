# 🎬 Caption Generator - Multi-Language Translator

Convert video captions, image descriptions, and text from **any language** to **Hindi** and **English** automatically.

## Features

✨ **Smart Language Detection** - Automatically detects the source language
🎬 **Multiple Caption Formats** - Supports SRT, VTT, and plain text
🌍 **Multi-Language Translation** - Translate to any language pair (default: Hindi + English)
📝 **Flexible Output** - Choose between combined or separate language files
⚡ **Fast & Reliable** - Uses Google Cloud Translate API for accurate translations
🖥️ **CLI Interface** - Easy-to-use command-line tool

## Installation

### Prerequisites
- Python 3.8+
- Google Cloud Translate API credentials

### Step 1: Set up Google Cloud Translation API

1. Create a Google Cloud project: https://console.cloud.google.com
2. Enable the Translation API
3. Create a service account and download the JSON key
4. Set environment variable:
   ```bash
   export GOOGLE_APPLICATION_CREDENTIALS="/path/to/your/credentials.json"
   ```

### Step 2: Install the tool

```bash
# Using virtual environment (recommended)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Or install the package
pip install -e .
```

## Usage

### 1. Translate Video Captions (SRT/VTT)

**Separate files for each language:**
```bash
python maker.py translate-captions input.srt --format srt
# Generates: input_translated_en.srt, input_translated_hi.srt
```

**Combined output (all languages in one file):**
```bash
python maker.py translate-captions input.srt --format combined
# Generates: input_translated.srt
```

**Specify custom output path:**
```bash
python maker.py translate-captions input.srt --output output.srt --format srt
```

**Add more languages:**
```bash
python maker.py translate-captions input.srt --languages en --languages hi --languages es
```

### 2. Translate Plain Text

**From command line:**
```bash
python maker.py translate-text "Hello, this is a test"
```

**From file:**
```bash
python maker.py translate-text --file input.txt
```

### 3. Get Help

```bash
python maker.py --help
python maker.py translate-captions --help
python maker.py translate-text --help
```

## Supported Language Codes

| Code | Language   |
|------|-----------|
| en   | English   |
| hi   | Hindi     |
| es   | Spanish   |
| fr   | French    |
| de   | German    |
| zh   | Chinese   |
| ja   | Japanese  |
| pt   | Portuguese|
| ru   | Russian   |
| ar   | Arabic    |

## Examples

### Example 1: Convert Movie Subtitle to Hindi & English
```bash
python maker.py translate-captions movie.srt --format combined --output movie_multilingual.srt
```

**Output file format:**
```
1
00:00:01,000 --> 00:00:05,000
[Original] Bonjour, comment allez-vous?
[English] Hello, how are you?
[Hindi] नमस्ते, आप कैसे हैं?
```

### Example 2: Generate Separate Caption Files
```bash
python maker.py translate-captions dialog.srt --output translated_dialog.srt
```

**Output files:**
- `translated_dialog_en.srt` (English version)
- `translated_dialog_hi.srt` (Hindi version)

### Example 3: Translate VTT Format
```bash
python maker.py translate-captions subtitles.vtt --format vtt
```

### Example 4: Add Spanish to Translations
```bash
python maker.py translate-captions video.srt --languages en --languages hi --languages es --format combined
```

## Project Structure

```
Caption maker/
├── maker.py                # Main CLI application
├── translator.py          # Translation logic
├── caption_handler.py     # Caption parsing & writing
├── requirements.txt       # Python dependencies
├── setup.py              # Package setup
└── README.md             # This file
```

## How It Works

1. **Input Detection**: Automatically detects caption format (SRT, VTT) or text file
2. **Language Detection**: Identifies the source language of each caption
3. **Translation**: Translates to specified languages using Google Cloud Translate
4. **Output Generation**: Creates output files based on chosen format
5. **Preservation**: Timing codes and formatting are preserved for captions

## Troubleshooting

### "Error: GOOGLE_APPLICATION_CREDENTIALS not set"
```bash
# Set your Google Cloud credentials
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/credentials.json"
```

### "Permission denied" error
```bash
# Make the script executable
chmod +x maker.py
```

### "ModuleNotFoundError"
```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

## Performance Notes

- Translation speed depends on internet connection and API quota
- Large files (1000+ captions) may take a few minutes
- Each caption is translated independently for accuracy

## Limitations

- Requires internet connection (uses cloud API)
- Subject to Google Cloud Translate API rate limits
- Some specialized terminology may not translate perfectly
- Charges apply based on Google Cloud pricing

## Future Enhancements

- [ ] Offline translation support
- [ ] Batch processing for multiple files
- [ ] Translation memory for consistency
- [ ] Custom translation glossary support
- [ ] Web UI version
- [ ] Support for more formats (ASS, SSA)

## License

MIT License

## Support

For issues or feature requests, please create an issue or contact the maintainer.

---

**Made with ❤️ for multilingual content creators**
