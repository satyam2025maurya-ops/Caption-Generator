# 📝 Real-World Examples

This document shows practical examples of using Caption Generator for different scenarios.

## Example 1: Movie Subtitle Translation

**Scenario**: You have a French movie subtitle and want English & Hindi versions

**Input File: `movie_french.srt`**
```
1
00:00:01,000 --> 00:00:05,000
Bonjour, bienvenue dans mon monde!

2
00:00:05,500 --> 00:00:10,000
Comment allez-vous aujourd'hui?

3
00:00:10,500 --> 00:00:15,000
C'est une belle journée, n'est-ce pas?
```

**Command**:
```bash
python maker.py translate-captions movie_french.srt \
  --output movie_multilingual.srt \
  --format combined
```

**Output File: `movie_multilingual.srt`**
```
1
00:00:01,000 --> 00:00:05,000
[Original] Bonjour, bienvenue dans mon monde!
[English] Hello, welcome to my world!
[Hindi] नमस्ते, मेरी दुनिया में आपका स्वागत है!

2
00:00:05,500 --> 00:00:10,000
[Original] Comment allez-vous aujourd'hui?
[English] How are you today?
[Hindi] आप आज कैसे हैं?

3
00:00:10,500 --> 00:00:15,000
[Original] C'est une belle journée, n'est-ce pas?
[English] It's a beautiful day, isn't it?
[Hindi] यह एक सुंदर दिन है, है ना?
```

---

## Example 2: YouTube Video Captions (Separate Files)

**Scenario**: You want separate subtitle files for streaming platforms

**Input File: `tutorial_spanish.vtt`**
```
WEBVTT

1
00:00:00,500 --> 00:00:05,000
Hola, te enseñaré cómo hacer un café perfecto.

2
00:00:05,500 --> 00:00:10,000
Primero, necesitarás granos de café frescos.

3
00:00:10,500 --> 00:00:15,000
El molido debe ser medio, ni muy fino ni muy grueso.
```

**Command**:
```bash
python maker.py translate-captions tutorial_spanish.vtt --format vtt
```

**Output Files**:
- `tutorial_spanish_translated_en.vtt` (English)
- `tutorial_spanish_translated_hi.vtt` (Hindi)

**Example Output: `tutorial_spanish_translated_en.vtt`**
```
WEBVTT

1
00:00:00,500 --> 00:00:05,000
Hello, I will teach you how to make the perfect coffee.

2
00:00:05,500 --> 00:00:10,000
First, you will need fresh coffee beans.

3
00:00:10,500 --> 00:00:15,000
The grind should be medium, neither very fine nor very coarse.
```

---

## Example 3: Batch Processing Multiple Videos

**Scenario**: You have 10 videos in different languages all needing Hindi & English translations

**Setup**:
```bash
# Create a bash script: batch_translate.sh
#!/bin/bash
for file in videos/*.srt; do
    echo "Processing: $file"
    python maker.py translate-captions "$file" --format combined
done
chmod +x batch_translate.sh
```

**Command**:
```bash
./batch_translate.sh
```

**Result**: All videos get translated with combined output format

---

## Example 4: Quick Text Translation

**Scenario**: You need to translate a customer review

**Command**:
```bash
python maker.py translate-text "Thank you for the wonderful service! This restaurant is amazing."
```

**Output**:
```
📝 Translation Results:

[Original - English]
Thank you for the wonderful service! This restaurant is amazing.

[Hindi]
इस शानदार सेवा के लिए धन्यवाद! यह रेस्तरां अद्भुत है।
```

---

## Example 5: Translate Long Document

**Scenario**: You have a long text file that needs translation

**Input File: `article.txt`**
```
Climate change is one of the most pressing issues of our time.
Rising global temperatures are causing significant impacts on ecosystems
and human societies. We need collective action to reduce carbon emissions
and transition to renewable energy sources.
```

**Command**:
```bash
python maker.py translate-text --file article.txt --languages en --languages hi
```

**Output Display**:
```
[Original - English]
Climate change is one of the most pressing issues of our time...

[Hindi]
जलवायु परिवर्तन आज के समय का सबसे महत्वपूर्ण मुद्दा है...
```

---

## Example 6: Add Multiple Languages

**Scenario**: You want to support English, Hindi, Spanish, and French

**Input File: `presentation.srt`**
```
1
00:00:01,000 --> 00:00:05,000
Welcome to today's presentation on AI technology.

2
00:00:05,500 --> 00:00:10,000
We will discuss machine learning and neural networks.
```

**Command**:
```bash
python maker.py translate-captions presentation.srt \
  --languages en \
  --languages hi \
  --languages es \
  --languages fr \
  --format combined \
  --output presentation_4lang.srt
```

**Output**:
```
1
00:00:01,000 --> 00:00:05,000
[Original] Welcome to today's presentation on AI technology.
[English] Welcome to today's presentation on AI technology.
[Hindi] आज की AI तकनीक पर प्रस्तुति में आपका स्वागत है।
[Spanish] Bienvenido a la presentación de hoy sobre tecnología de IA.
[French] Bienvenue à la présentation d'aujourd'hui sur la technologie de l'IA.
```

---

## Example 7: Content Creator Workflow

**Scenario**: Professional subtitle workflow for YouTube channel

**Step 1: Process original caption**
```bash
# Get raw captions from video editor (English)
cp exported_captions.srt episode_01_raw.srt
```

**Step 2: Translate**
```bash
python maker.py translate-captions episode_01_raw.srt \
  --output episode_01_multi.srt \
  --format combined
```

**Step 3: Review & edit** (optional)
```bash
# Open in text editor, fix any translation issues
nano episode_01_multi.srt
```

**Step 4: Generate separate files for upload**
```bash
# Extract just Hindi for Hindi audience
grep -A2 "^\[Hindi\]" episode_01_multi.srt > episode_01_hindi.srt

# Extract just English
grep -A2 "^\[English\]" episode_01_multi.srt > episode_01_english.srt
```

**Result**: Ready-to-upload subtitle files for multiple languages

---

## Example 8: International Conference Subtitles

**Scenario**: Conference talk recorded in Russian, needs Hindi & English captions

**Input**: `conference_talk_russian.srt` (500 captions)

**Command**:
```bash
time python maker.py translate-captions conference_talk_russian.srt \
  --output conference_multilingual.srt \
  --format combined
```

**Output**:
```
🎬 Caption Generator - Starting translation...
📋 Detected format: srt
✓ Parsed 500 captions
🔄 Translating captions...
  Progress: 50/500
  Progress: 100/500
  Progress: 150/500
  Progress: 200/500
  Progress: 250/500
  Progress: 300/500
  Progress: 350/500
  Progress: 400/500
  Progress: 450/500
  Progress: 500/500
✓ Translation complete!
✓ Written combined captions to conference_multilingual.srt

real    2m 15s
```

---

## Example 9: Social Media Caption Translation

**Scenario**: Product launch video needs Instagram story subtitles

**Input**: 15-second video with 5 captions in Portuguese

**Command**:
```bash
python maker.py translate-captions product_launch_pt.srt --format combined
```

**Processed Captions** (for editing into video):
- 🇵🇹 Portuguese (original)
- 🇬🇧 English (global audience)
- 🇮🇳 Hindi (India market)

**Time**: ~5 seconds total

---

## Example 10: Accessibility Improvement

**Scenario**: Improve accessibility by adding Hindi captions to existing English video

**Original Video**: English with English captions
**Goal**: Add Hindi captions for non-English speakers

**Command**:
```bash
python maker.py translate-captions original_en.srt \
  --output accessible_bilingual.srt \
  --format combined \
  --languages en --languages hi
```

**Player Support**: Most video players can display combined format with both languages visible

---

## Performance Examples

### File Size Impact
```
Input:   sample.srt  (2.5 KB)
Output:  sample_translated_en.srt  (3.2 KB)
         sample_translated_hi.srt  (4.1 KB)  # Hindi takes more space
         sample_combined.srt        (10.2 KB) # Combined format
```

### Processing Time
```
100 captions   → ~15 seconds
500 captions   → ~60 seconds
1000 captions  → ~120 seconds
```

### API Quota
```
Free tier: 500,000 characters/month
- 100 captions × 50 chars avg = 5,000 chars
- Monthly limit allows: ~100 typical video translations
- Paid: $15/million characters after free tier
```

---

## Troubleshooting Examples

### ❌ Issue: "File not found"
```bash
# Wrong
python maker.py translate-captions my_captions.srt

# Right (full path or verify file exists)
python maker.py translate-captions ./videos/my_captions.srt
ls -la my_captions.srt  # Verify first
```

### ❌ Issue: "Permission denied"
```bash
# Make script executable
chmod +x batch_translate.sh

# Run with proper path
./batch_translate.sh
```

### ❌ Issue: Special characters not translating
```bash
# Some special characters may not translate well
# Original: "Café @ Paris ☕"
# Better: Split into separate lines or simplify

# Solution: Manual review after translation
python maker.py translate-captions input.srt --format combined
# Edit output file to fix any special character issues
```

### ❌ Issue: Translation too slow
```bash
# This is normal for large files
# If running in background, redirect output:
python maker.py translate-captions big_file.srt > progress.log 2>&1 &

# Monitor progress:
tail -f progress.log
```

---

## Tips for Best Results

✅ **DO**:
- Test with small files first
- Review translations for accuracy
- Use combined format for review before splitting
- Document source language (helps with consistency)
- Keep original files as backup

❌ **DON'T**:
- Don't rely on 100% accuracy without review
- Don't translate sensitive content without verification
- Don't delete original captions before backup
- Don't assume all technical terms translate perfectly

---

**Ready to translate?** Start with Example 1 or check QUICKSTART.md for basic usage.
