# 🎬 Caption Generator - Multi-Language Translator

A free, open-source multilingual subtitle and text translator built with **Python, Streamlit, and Argos Translate**.

Translate subtitles and text between multiple languages without using Google Cloud Translation API or paid API credentials.

## ✨ Features

- 🌍 **Automatic Language Detection**
- 🎬 **SRT Subtitle Support**
- 📺 **VTT Subtitle Support**
- 📝 **Plain Text Translation**
- 🇬🇧 **English Translation**
- 🇮🇳 **Hindi Translation**
- 🌎 **Multiple Target Languages**
- ⏱️ **Preserves Subtitle Timestamps**
- 📁 **Separate Translation Files**
- 📄 **Combined Multilingual SRT**
- 🖥️ **User-Friendly Streamlit Web Interface**
- 💻 **CLI Support**
- 🆓 **No Google Cloud API Required**
- 🔒 **Local translation using Argos Translate**

---

# 🚀 Live Demo

The application can be deployed using **Streamlit Community Cloud**.

After deployment, users can open the web application directly in their browser without installing Python or using the command line.

---

# 🛠️ Technology Stack

- **Python 3.8+**
- **Streamlit** - Web interface
- **Argos Translate** - Free/local translation engine
- **LangDetect** - Automatic language detection
- **PySRT** - SRT subtitle processing
- **Click** - CLI interface

---

# 📂 Supported Formats

### Input

- `.srt`
- `.vtt`
- `.txt`

### Output

- `.srt`
- `.vtt`
- Combined multilingual SRT
- Translated text files

---

# 🌍 Supported Languages

The application supports multiple languages through Argos Translate language packages.

Commonly supported languages include:

| Code | Language |
|------|----------|
| `en` | English |
| `hi` | Hindi |
| `es` | Spanish |
| `fr` | French |
| `de` | German |
| `zh` | Chinese |
| `ja` | Japanese |
| `pt` | Portuguese |
| `ru` | Russian |
| `ar` | Arabic |

> Available language pairs depend on the Argos Translate language packages installed on the system.

---

# 🖥️ Web Application

The easiest way to use Caption Generator is through the Streamlit web interface.

Run:

```bash
streamlit run app.py
For issues or feature requests, please create an issue or contact the maintainer.

---

**Made with ❤️ for multilingual content creators**
