"""
Caption Generator - Streamlit Web App
Free/local subtitle translation using Argos Translate.

Run:
    streamlit run app.py
"""

from io import BytesIO
from pathlib import Path
from typing import List, Tuple
import html
import re

import streamlit as st  # type: ignore
from langdetect import detect, LangDetectException

# Argos imports are intentionally kept inside the app so the UI can show
# a useful error instead of crashing with a raw import traceback.
try:
    # argostranslate is optional; some environments (e.g. static analysis)
    # may not have it installed. Suppress type/checker warnings for these
    # imports so tools don't report missing-imports while runtime still
    # attempts the import.
    from argostranslate import package as argostranslate_package  # type: ignore
    from argostranslate import translate as argostranslate_translate  # type: ignore
    ARGOS_AVAILABLE = True
except Exception:
    ARGOS_AVAILABLE = False
    argostranslate_package = None
    argostranslate_translate = None


LANGUAGES = {
    "en": "English",
    "hi": "Hindi",
    "es": "Spanish",
    "fr": "French",
    "de": "German",
    "zh": "Chinese",
    "ja": "Japanese",
    "pt": "Portuguese",
    "ru": "Russian",
    "ar": "Arabic",
    "it": "Italian",
    "ko": "Korean",
    "nl": "Dutch",
    "pl": "Polish",
    "tr": "Turkish",
    "uk": "Ukrainian",
    "id": "Indonesian",
}

MAX_UPLOAD_MB = 25


def detect_language(text: str) -> str:
    """Detect source language with langdetect."""
    try:
        if not text or not text.strip():
            return "en"
        return detect(text)
    except LangDetectException:
        return "en"


def parse_srt(content: str) -> List[dict]:
    """Parse a basic SRT file while preserving timing and caption order."""
    content = content.replace("\r\n", "\n").replace("\r", "\n").lstrip("\ufeff")
    blocks = re.split(r"\n\s*\n", content.strip())
    captions = []

    for block in blocks:
        lines = block.split("\n")
        if len(lines) < 3:
            continue

        # Find the timestamp line instead of assuming it is always line 2.
        time_index = next(
            (i for i, line in enumerate(lines) if " --> " in line), None
        )
        if time_index is None:
            continue

        index = lines[0].strip() if time_index > 0 else str(len(captions) + 1)
        timing = lines[time_index].strip()
        text = "\n".join(lines[time_index + 1:]).strip()

        if text:
            captions.append(
                {"index": index, "timing": timing, "text": text}
            )

    return captions


def parse_vtt(content: str) -> List[dict]:
    """Parse WebVTT cues while preserving timing."""
    content = content.replace("\r\n", "\n").replace("\r", "\n").lstrip("\ufeff")
    lines = content.split("\n")
    captions = []
    i = 0
    counter = 1

    while i < len(lines):
        line = lines[i].strip()

        if not line or line == "WEBVTT" or line.startswith("NOTE"):
            i += 1
            continue

        # Optional cue identifier before the timing line.
        if "-->" not in line and i + 1 < len(lines) and "-->" in lines[i + 1]:
            cue_id = line
            i += 1
            timing = lines[i].strip()
        elif "-->" in line:
            cue_id = str(counter)
            timing = line
        else:
            i += 1
            continue

        i += 1
        text_lines = []
        while i < len(lines) and lines[i].strip() and "-->" not in lines[i]:
            text_lines.append(lines[i].strip())
            i += 1

        text = "\n".join(text_lines).strip()
        if text:
            captions.append(
                {"index": cue_id, "timing": timing, "text": text}
            )
            counter += 1

    return captions


def write_srt(captions: List[dict]) -> str:
    blocks = []
    for n, caption in enumerate(captions, start=1):
        blocks.append(
            f"{n}\n{caption['timing']}\n{caption['text']}"
        )
    return "\n\n".join(blocks) + "\n"


def write_vtt(captions: List[dict]) -> str:
    blocks = ["WEBVTT"]
    for caption in captions:
        blocks.append(
            f"{caption['index']}\n{caption['timing']}\n{caption['text']}"
        )
    return "\n\n".join(blocks) + "\n"


def installed_language_codes() -> set:
    if not ARGOS_AVAILABLE:
        return set()
    try:
        return {lang.code for lang in argostranslate_translate.get_installed_languages()}
    except Exception:
        return set()


def find_installed_translation(source: str, target: str):
    """Return an installed Argos translation object, if available."""
    if not ARGOS_AVAILABLE:
        return None

    try:
        languages = argostranslate_translate.get_installed_languages()
        from_lang = next((x for x in languages if x.code == source), None)
        to_lang = next((x for x in languages if x.code == target), None)

        if not from_lang or not to_lang:
            return None

        return from_lang.get_translation(to_lang)
    except Exception:
        return None


@st.cache_resource(show_spinner=False)
def install_and_get_translation(source: str, target: str):
    """
    Find an installed model. If it is missing, download/install a matching
    Argos package when one is available.
    """
    translation = find_installed_translation(source, target)
    if translation:
        return translation

    if not ARGOS_AVAILABLE:
        return None

    # Refresh Argos package index and install a direct language-pair model.
    argostranslate_package.update_package_index()
    available = argostranslate_package.get_available_packages()

    package = next(
        (
            p for p in available
            if p.from_code == source and p.to_code == target
        ),
        None,
    )

    if package is None:
        return None

    downloaded_path = package.download()
    argostranslate_package.install_from_path(downloaded_path)

    return find_installed_translation(source, target)


def translate_text_local(text: str, source: str, target: str) -> str:
    if not text.strip() or source == target:
        return text

    translation = install_and_get_translation(source, target)
    if translation is None:
        raise RuntimeError(
            f"No Argos Translate model is available for {source} → {target}. "
            "Try another language pair or install a compatible Argos model."
        )

    return translation.translate(text)


def translate_captions(
    captions: List[dict],
    source: str,
    targets: List[str],
    progress_callback=None,
) -> dict:
    results = {target: [] for target in targets}

    total = len(captions) * max(1, len(targets))
    completed = 0

    for caption in captions:
        for target in targets:
            translated = translate_text_local(
                caption["text"], source, target
            )
            results[target].append(
                {
                    "index": caption["index"],
                    "timing": caption["timing"],
                    "text": translated,
                }
            )
            completed += 1
            if progress_callback:
                progress_callback(completed / total)

    return results


def make_combined_srt(
    original: List[dict],
    translated: dict,
    source: str,
    targets: List[str],
) -> str:
    blocks = []

    for i, caption in enumerate(original):
        lines = [f"[Original - {LANGUAGES.get(source, source)}] {caption['text']}"]

        for target in targets:
            if target == source:
                continue
            lines.append(
                f"[{LANGUAGES.get(target, target)}] "
                f"{translated[target][i]['text']}"
            )

        blocks.append(
            f"{i + 1}\n{caption['timing']}\n" + "\n".join(lines)
        )

    return "\n\n".join(blocks) + "\n"


def main():
    st.set_page_config(
        page_title="Caption Generator",
        page_icon="🎬",
        layout="wide",
    )

    st.title("🎬 Caption Generator")
    st.subheader("Free Multi-Language Subtitle Translator")
    st.caption(
        "SRT • VTT • TXT  |  Local translation with Argos Translate  |  "
        "No Google Cloud API required"
    )

    with st.sidebar:
        st.header("⚙️ Translation Settings")

        target_names = st.multiselect(
            "Target language(s)",
            options=list(LANGUAGES.keys()),
            default=["en", "hi"],
            format_func=lambda code: f"{LANGUAGES[code]} ({code})",
        )

        output_mode = st.radio(
            "Output",
            ["Separate files", "Combined SRT"],
            index=0,
        )

        st.divider()
        st.markdown("### 🔒 Privacy")
        st.write(
            "Translation is performed with Argos Translate models. "
            "No Google Cloud credentials are required."
        )

    uploaded = st.file_uploader(
        f"Upload a subtitle/text file (max {MAX_UPLOAD_MB} MB)",
        type=["srt", "vtt", "txt"],
        help="Supported formats: SRT, VTT and plain text.",
    )

    if not ARGOS_AVAILABLE:
        st.error(
            "Argos Translate is not installed. Run "
            "`pip install -r requirements.txt` and restart the app."
        )
        return

    if not uploaded:
        st.info("👆 Upload an SRT, VTT, or TXT file to begin.")
        st.markdown(
            """
            **How it works**
            1. Upload your subtitle file.
            2. Select target languages.
            3. Click **Translate**.
            4. Download the translated subtitle files.
            """
        )
        return

    if uploaded.size > MAX_UPLOAD_MB * 1024 * 1024:
        st.error(f"File is larger than {MAX_UPLOAD_MB} MB.")
        return

    try:
        raw = uploaded.getvalue()
        content = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        st.error("Could not read the file as UTF-8 text.")
        return

    extension = Path(uploaded.name).suffix.lower()

    if extension == ".srt":
        captions = parse_srt(content)
        input_format = "srt"
    elif extension == ".vtt":
        captions = parse_vtt(content)
        input_format = "vtt"
    else:
        captions = []
        input_format = "text"

    if input_format == "text":
        source_text = content.strip()
        if not source_text:
            st.warning("The uploaded text file is empty.")
            return

        detected = detect_language(source_text)
        st.success(
            f"Detected source language: "
            f"**{LANGUAGES.get(detected, detected)} ({detected})**"
        )

        if not target_names:
            st.warning("Select at least one target language.")
            return

        if st.button("🚀 Translate Text", type="primary", use_container_width=True):
            progress = st.progress(0)
            status = st.empty()
            outputs = {}

            try:
                for position, target in enumerate(target_names, start=1):
                    status.write(
                        f"Translating to {LANGUAGES.get(target, target)}..."
                    )
                    outputs[target] = translate_text_local(
                        source_text, detected, target
                    )
                    progress.progress(position / len(target_names))

                status.success("Translation complete!")

                st.subheader("📝 Results")
                for target, result in outputs.items():
                    st.markdown(f"### {LANGUAGES.get(target, target)}")
                    st.text_area(
                        f"{LANGUAGES.get(target, target)} translation",
                        result,
                        height=180,
                        key=f"text_result_{target}",
                    )

                    st.download_button(
                        "⬇️ Download",
                        data=result.encode("utf-8"),
                        file_name=(
                            f"{Path(uploaded.name).stem}_"
                            f"{target}.txt"
                        ),
                        mime="text/plain",
                        key=f"text_download_{target}",
                    )
            except Exception as exc:
                st.error(f"Translation failed: {exc}")

        return

    if not captions:
        st.error(
            "No valid subtitle cues were found. Please check the SRT/VTT "
            "format and try again."
        )
        return

    # Use a sample of caption text for source detection.
    sample_text = "\n".join(c["text"] for c in captions[:20])
    detected = detect_language(sample_text)

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Format", input_format.upper())
    with col2:
        st.metric("Captions", len(captions))

    st.success(
        f"Detected source language: "
        f"**{LANGUAGES.get(detected, detected)} ({detected})**"
    )

    if not target_names:
        st.warning("Select at least one target language from the sidebar.")
        return

    st.markdown("### 👀 Preview")
    preview = captions[:5]
    for caption in preview:
        st.code(
            f"{caption['index']}\n{caption['timing']}\n{caption['text']}",
            language="text",
        )

    if st.button(
        "🚀 Translate Captions",
        type="primary",
        use_container_width=True,
    ):
        progress = st.progress(0)
        status = st.empty()

        try:
            translated = translate_captions(
                captions,
                detected,
                target_names,
                progress_callback=progress.progress,
            )
            progress.progress(1.0)
            status.success("✅ Translation complete!")

            st.subheader("📥 Download Results")

            if output_mode == "Combined SRT":
                combined = make_combined_srt(
                    captions, translated, detected, target_names
                )

                st.download_button(
                    "⬇️ Download Combined SRT",
                    data=combined.encode("utf-8"),
                    file_name=f"{Path(uploaded.name).stem}_multilingual.srt",
                    mime="application/x-subrip",
                    use_container_width=True,
                )

            else:
                for target in target_names:
                    if input_format == "vtt":
                        output = write_vtt(translated[target])
                        mime = "text/vtt"
                        extension = "vtt"
                    else:
                        output = write_srt(translated[target])
                        mime = "application/x-subrip"
                        extension = "srt"

                    st.download_button(
                        f"⬇️ Download {LANGUAGES.get(target, target)}",
                        data=output.encode("utf-8"),
                        file_name=(
                            f"{Path(uploaded.name).stem}_"
                            f"{target}.{extension}"
                        ),
                        mime=mime,
                        key=f"caption_download_{target}",
                        use_container_width=True,
                    )

            st.success("Your translated files are ready.")

        except Exception as exc:
            st.error(
                "Translation could not be completed. "
                "This usually means the selected Argos language pair "
                "is not available or the model could not be downloaded."
            )
            st.exception(exc)


if __name__ == "__main__":
    main()
