"""Offline translation engine for multi-language caption conversion.

Uses Argos Translate instead of a paid/cloud translation API.
Translation models are downloaded once and then run locally.
"""

import importlib

from langdetect import detect, LangDetectException


def import_module(name):
    return importlib.import_module(name)


class Translator:
    """Translate text locally with Argos Translate."""

    def __init__(self):
        try:
            self.package = import_module("argostranslate.package")
            self.translate_module = import_module("argostranslate.translate")
        except ImportError as exc:
            raise RuntimeError(
                "Argos Translate is not installed. Run: pip install -r requirements.txt"
            ) from exc
        self._available_packages_loaded = False

    def detect_language(self, text):
        try:
            return detect(text)
        except LangDetectException:
            return "en"

    def _load_package_index(self):
        if not self._available_packages_loaded:
            self.package.update_package_index()
            self._available_packages_loaded = True

    def _ensure_model(self, from_code, to_code):
        installed = self.translate_module.get_installed_languages()
        from_lang = next((x for x in installed if x.code == from_code), None)
        to_lang = next((x for x in installed if x.code == to_code), None)
        if from_lang and to_lang and from_lang.get_translation(to_lang):
            return True

        self._load_package_index()
        candidates = [
            pkg for pkg in self.package.get_available_packages()
            if pkg.from_code == from_code and pkg.to_code == to_code
        ]
        if not candidates:
            return False

        print(f"  Installing offline model: {from_code} -> {to_code} ...")
        package_path = candidates[0].download()
        self.package.install_from_path(package_path)
        return True

    def _translate_direct(self, text, from_code, to_code):
        installed = self.translate_module.get_installed_languages()
        from_lang = next((x for x in installed if x.code == from_code), None)
        to_lang = next((x for x in installed if x.code == to_code), None)
        if not from_lang or not to_lang:
            raise RuntimeError(f"Language model not available: {from_code} -> {to_code}")
        translation = from_lang.get_translation(to_lang)
        if translation is None:
            raise RuntimeError(f"Translation model not available: {from_code} -> {to_code}")
        return translation.translate(text)

    def translate_text(self, text, source_lang=None, target_lang="en"):
        """Translate locally, using English as a pivot if needed."""
        if not text or not text.strip():
            return text
        if source_lang is None:
            source_lang = self.detect_language(text)
        if source_lang == target_lang:
            return text
        try:
            if self._ensure_model(source_lang, target_lang):
                return self._translate_direct(text, source_lang, target_lang)
            if source_lang != "en" and target_lang != "en":
                if self._ensure_model(source_lang, "en") and self._ensure_model("en", target_lang):
                    english = self._translate_direct(text, source_lang, "en")
                    return self._translate_direct(english, "en", target_lang)
            raise RuntimeError(f"No free offline Argos model found for {source_lang} -> {target_lang}")
        except Exception as exc:
            print(f"Translation error ({source_lang} -> {target_lang}): {exc}")
            return text

    def translate_to_multiple_languages(self, text, source_lang=None, target_langs=("en", "hi")):
        if source_lang is None:
            source_lang = self.detect_language(text)
        translations = {"original": text, "source_lang": source_lang}
        for target_lang in target_langs:
            if target_lang != source_lang:
                translations[target_lang] = self.translate_text(text, source_lang, target_lang)
            else:
                translations[target_lang] = text
        return translations

