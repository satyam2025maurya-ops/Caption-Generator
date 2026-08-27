#!/usr/bin/env python3
"""
Caption Generator CLI Tool
Converts captions from any language to Hindi and English
"""

import click
import os
from pathlib import Path
from caption_handler import CaptionParser, CaptionWriter, SRTCaption
from translator import Translator


@click.group()
def cli():
    """Caption Generator - Convert captions to Hindi and English"""
    pass


@cli.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('--output', '-o', type=click.Path(), help='Output file path')
@click.option('--format', '-f', type=click.Choice(['srt', 'vtt', 'combined']), 
              help='Output format (srt, vtt, or combined)')
@click.option('--languages', '-l', multiple=True, default=['en', 'hi'],
              help='Target languages (default: en, hi)')
def translate_captions(input_file, output, format, languages):
    """Translate caption file to multiple languages"""
    
    click.echo("🎬 Caption Generator - Starting translation...")
    
    # Detect input format
    input_format = CaptionParser.detect_format(input_file)
    click.echo(f"📋 Detected format: {input_format}")
    
    # Parse input file
    if input_format == 'srt':
        captions = CaptionParser.parse_srt(input_file)
    elif input_format == 'vtt':
        captions = CaptionParser.parse_vtt(input_file)
    else:
        click.echo("❌ Unsupported format. Please use .srt or .vtt files")
        return
    
    if not captions:
        click.echo("❌ No captions found in the file")
        return
    
    click.echo(f"✓ Parsed {len(captions)} captions")
    
    # Initialize translator
    try:
        translator = Translator()
    except Exception as e:
        click.echo(f"❌ Error initializing translator. Install dependencies with: pip install -r requirements.txt")
        click.echo(f"   Error: {e}")
        return
    
    # Translate captions
    click.echo("🔄 Translating captions...")
    translated_captions = {}
    languages_list = list(languages) if languages else ['en', 'hi']
    
    for i, caption in enumerate(captions):
        if i % max(1, len(captions) // 10) == 0:
            click.echo(f"  Progress: {i+1}/{len(captions)}")
        
        translations = translator.translate_to_multiple_languages(
            caption.text,
            target_langs=languages_list
        )
        translated_captions[i] = translations
    
    click.echo(f"✓ Translation complete!")
    
    # Determine output format
    if format is None:
        format = input_format if input_format != 'text' else 'srt'
    
    # Generate output filename if not provided
    if output is None:
        base_name = Path(input_file).stem
        output = f"{base_name}_translated.{format}"
    
    # Write output
    if format == 'combined':
        # Write combined SRT with all translations
        new_captions = []
        for i, caption in enumerate(captions):
            text_parts = [f"[Original] {caption.text}"]
            
            if i in translated_captions:
                source_lang = translated_captions[i].get('source_lang', 'unknown')
                for lang in languages_list:
                    if lang != source_lang:
                        lang_name = CaptionWriter.get_language_name(lang)
                        translated_text = translated_captions[i].get(lang, caption.text)
                        text_parts.append(f"[{lang_name}] {translated_text}")
            
            new_caption = SRTCaption(caption.index, caption.start, caption.end, '\n'.join(text_parts))
            new_captions.append(new_caption)
        
        CaptionWriter.write_srt(new_captions, output)
    else:
        # Write separate files for each language
        output_dir = Path(output).parent or Path('.')
        output_base = Path(output).stem
        output_ext = Path(output).suffix or ('.srt' if format == 'srt' else '.vtt')
        
        for lang in languages_list:
            lang_name = CaptionWriter.get_language_name(lang)
            lang_file = output_dir / f"{output_base}_{lang}{output_ext}"
            
            new_captions = []
            for i, caption in enumerate(captions):
                if i in translated_captions and lang in translated_captions[i]:
                    text = translated_captions[i][lang]
                else:
                    text = caption.text
                
                new_caption = SRTCaption(caption.index, caption.start, caption.end, text)
                new_captions.append(new_caption)
            
            if format == 'srt':
                CaptionWriter.write_srt(new_captions, str(lang_file))
            else:
                CaptionWriter.write_vtt(new_captions, str(lang_file))
    
    click.echo(f"\n✨ Done! Output saved to: {output}")


@cli.command()
@click.argument('text', required=False)
@click.option('--file', '-f', type=click.Path(exists=True), help='Read text from file')
@click.option('--languages', '-l', multiple=True, default=['en', 'hi'],
              help='Target languages (default: en, hi)')
def translate_text(text, file, languages):
    """Translate plain text to multiple languages"""
    
    # Read input text
    if file:
        try:
            with open(file, 'r', encoding='utf-8') as f:
                text = f.read()
        except Exception as e:
            click.echo(f"❌ Error reading file: {e}")
            return
    elif not text:
        click.echo("❌ Please provide text directly or use --file option")
        return
    
    click.echo("🔤 Text Translator - Starting translation...")
    
    # Initialize translator
    try:
        translator = Translator()
    except Exception as e:
        click.echo(f"❌ Error initializing translator: {e}")
        return
    
    languages_list = list(languages) if languages else ['en', 'hi']
    
    # Translate
    click.echo("🔄 Translating...")
    translations = translator.translate_to_multiple_languages(text, target_langs=languages_list)
    
    # Display results
    click.echo("\n📝 Translation Results:\n")
    source_lang = CaptionWriter.get_language_name(translations.get('source_lang', 'Unknown'))
    click.echo(f"[Original - {source_lang}]")
    click.echo(f"{translations['original']}\n")
    
    for lang in languages_list:
        if lang in translations and lang != translations.get('source_lang'):
            lang_name = CaptionWriter.get_language_name(lang)
            click.echo(f"[{lang_name}]")
            click.echo(f"{translations[lang]}\n")


@cli.command()
def version():
    """Show version information"""
    click.echo("Caption Generator v1.0.0")


if __name__ == '__main__':
    cli()
"""Name of agency that created this tool --   """
"""just a placeholder for the agency name. You can replace it with the actual name of the agency that developed this tool."""# 1. Activate environment



