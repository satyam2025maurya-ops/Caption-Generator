"""Caption parsing and handling module."""
import re
from datetime import timedelta


class SRTCaption:
    """Represents a single SRT caption."""
    
    def __init__(self, index, start, end, text):
        self.index = index
        self.start = start
        self.end = end
        self.text = text
    
    def __str__(self):
        return f"{self.index}\n{self.start} --> {self.end}\n{self.text}\n"


class CaptionParser:
    """Parser for different caption formats (SRT, VTT, Plain text)."""
    
    @staticmethod
    def parse_srt(file_path):
        """Parse SRT file and return list of captions."""
        captions = []
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Split by double newline to get individual caption blocks
            blocks = content.strip().split('\n\n')
            
            for block in blocks:
                lines = block.strip().split('\n')
                if len(lines) >= 3:
                    index = lines[0]
                    time_range = lines[1]
                    text = '\n'.join(lines[2:])
                    
                    # Parse timecode
                    start, end = time_range.split(' --> ')
                    
                    caption = SRTCaption(index, start.strip(), end.strip(), text)
                    captions.append(caption)
            
            return captions
        except Exception as e:
            print(f"Error parsing SRT file: {e}")
            return []
    
    @staticmethod
    def parse_vtt(file_path):
        """Parse VTT file and return list of captions."""
        captions = []
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                lines = f.readlines()
            
            # Skip VTT header
            start_idx = 0
            for i, line in enumerate(lines):
                if line.startswith('WEBVTT'):
                    start_idx = i + 1
                    break
            
            i = start_idx
            index = 1
            while i < len(lines):
                line = lines[i].strip()
                
                if ' --> ' in line:
                    time_range = line
                    text_lines = []
                    i += 1
                    
                    while i < len(lines) and lines[i].strip() and ' --> ' not in lines[i]:
                        text_lines.append(lines[i].strip())
                        i += 1
                    
                    start, end = time_range.split(' --> ')
                    caption = SRTCaption(str(index), start.strip(), end.strip(), '\n'.join(text_lines))
                    captions.append(caption)
                    index += 1
                else:
                    i += 1
            
            return captions
        except Exception as e:
            print(f"Error parsing VTT file: {e}")
            return []
    
    @staticmethod
    def parse_text_file(file_path):
        """Parse plain text file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                text = f.read()
            return text
        except Exception as e:
            print(f"Error reading text file: {e}")
            return ""
    
    @staticmethod
    def detect_format(file_path):
        """Detect the caption format from file extension."""
        if file_path.endswith('.srt'):
            return 'srt'
        elif file_path.endswith('.vtt'):
            return 'vtt'
        elif file_path.endswith('.txt'):
            return 'text'
        else:
            return 'text'


class CaptionWriter:
    """Write captions in different formats."""
    
    @staticmethod
    def write_srt(captions, output_path):
        """Write captions to SRT file."""
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                for caption in captions:
                    f.write(str(caption))
            print(f"✓ Written to {output_path}")
        except Exception as e:
            print(f"Error writing SRT file: {e}")
    
    @staticmethod
    def write_vtt(captions, output_path):
        """Write captions to VTT file."""
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write("WEBVTT\n\n")
                for caption in captions:
                    f.write(f"{caption.start} --> {caption.end}\n")
                    f.write(f"{caption.text}\n\n")
            print(f"✓ Written to {output_path}")
        except Exception as e:
            print(f"Error writing VTT file: {e}")
    
    @staticmethod
    def write_text(text, output_path):
        """Write plain text to file."""
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(text)
            print(f"✓ Written to {output_path}")
        except Exception as e:
            print(f"Error writing text file: {e}")
    
    @staticmethod
    def write_combined_srt(original_captions, translations_dict, output_path, lang_codes):
        """Write combined SRT with translations side by side."""
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                for i, caption in enumerate(original_captions):
                    f.write(f"{caption.index}\n")
                    f.write(f"{caption.start} --> {caption.end}\n")
                    
                    # Original text
                    lines = [f"[Original] {caption.text}"]
                    
                    # Add translations
                    if i in translations_dict:
                        for lang_code in lang_codes:
                            if lang_code in translations_dict[i]:
                                lang_name = CaptionWriter.get_language_name(lang_code)
                                lines.append(f"[{lang_name}] {translations_dict[i][lang_code]}")
                    
                    f.write('\n'.join(lines))
                    f.write("\n\n")
            
            print(f"✓ Written combined captions to {output_path}")
        except Exception as e:
            print(f"Error writing combined SRT: {e}")
    
    @staticmethod
    def get_language_name(lang_code):
        """Get full language name from language code."""
        lang_names = {
            'en': 'English',
            'hi': 'Hindi',
            'es': 'Spanish',
            'fr': 'French',
            'de': 'German',
            'zh': 'Chinese',
            'ja': 'Japanese',
            'pt': 'Portuguese',
            'ru': 'Russian',
            'ar': 'Arabic',
        }
        return lang_names.get(lang_code, lang_code.upper())
