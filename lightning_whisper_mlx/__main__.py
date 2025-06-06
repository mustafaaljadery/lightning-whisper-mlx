#!/usr/bin/env python3
"""
Command-line interface for Lightning Whisper MLX.

Usage:
    python -m lightning_whisper_mlx audio.mp3 --initial_prompt "custom vocab to know: technical terms"
"""

import argparse
import sys
import json
from pathlib import Path
from typing import Optional

from .lightning import LightningWhisperMLX


def parse_args():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="Transcribe audio using Lightning Whisper MLX",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python -m lightning_whisper_mlx audio.mp3
  python -m lightning_whisper_mlx audio.mp3 --model base --language en
  python -m lightning_whisper_mlx audio.mp3 --initial_prompt "custom vocab: AI, MLX, transcription"
  python -m lightning_whisper_mlx audio.mp3 --initial_prompt "Names: John Smith, Jane Doe" --model medium
        """
    )
    
    parser.add_argument(
        "audio",
        type=str,
        help="Path to the audio file to transcribe"
    )
    
    parser.add_argument(
        "--model",
        type=str,
        default="base",
        choices=["tiny", "small", "distil-small.en", "base", "medium", "distil-medium.en", 
                "large", "large-v2", "distil-large-v2", "large-v3", "distil-large-v3"],
        help="Whisper model to use (default: base)"
    )
    
    parser.add_argument(
        "--language",
        type=str,
        default=None,
        help="Language of the audio (auto-detect if not specified)"
    )
    
    parser.add_argument(
        "--initial_prompt",
        type=str,
        default=None,
        help="Initial prompt to provide context for transcription (e.g., custom vocabulary, proper nouns)"
    )
    
    parser.add_argument(
        "--batch_size",
        type=int,
        default=12,
        help="Batch size for processing (default: 12)"
    )
    
    parser.add_argument(
        "--quant",
        type=str,
        default=None,
        choices=[None, "4bit", "8bit"],
        help="Quantization level (default: None)"
    )
    
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose output"
    )
    
    parser.add_argument(
        "--word_timestamps",
        action="store_true",
        help="Extract word-level timestamps"
    )
    
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.0,
        help="Temperature for sampling (default: 0.0)"
    )
    
    parser.add_argument(
        "--output",
        type=str,
        default=None,
        help="Output file path (prints to stdout if not specified)"
    )
    
    parser.add_argument(
        "--output_format",
        type=str,
        default="text",
        choices=["text", "json"],
        help="Output format (default: text)"
    )
    
    return parser.parse_args()


def main():
    """Main CLI entry point."""
    args = parse_args()
    
    # Validate audio file exists
    audio_path = Path(args.audio)
    if not audio_path.exists():
        print(f"Error: Audio file '{args.audio}' not found.", file=sys.stderr)
        sys.exit(1)
    
    try:
        # Initialize the model
        if args.verbose:
            print(f"Loading model: {args.model}", file=sys.stderr)
            if args.quant:
                print(f"Using quantization: {args.quant}", file=sys.stderr)
        
        whisper = LightningWhisperMLX(
            model=args.model,
            batch_size=args.batch_size,
            quant=args.quant
        )
        
        # Prepare transcription options
        transcribe_kwargs = {}
        if args.verbose is not None:
            transcribe_kwargs["verbose"] = args.verbose
        if args.word_timestamps:
            transcribe_kwargs["word_timestamps"] = True
        if args.temperature != 0.0:
            transcribe_kwargs["temperature"] = args.temperature
        
        # Perform transcription
        if args.verbose:
            print(f"Transcribing: {args.audio}", file=sys.stderr)
            if args.initial_prompt:
                print(f"Using initial prompt: {args.initial_prompt}", file=sys.stderr)
        
        result = whisper.transcribe(
            audio_path=str(audio_path),
            language=args.language,
            initial_prompt=args.initial_prompt,
            **transcribe_kwargs
        )
        
        # Format and output results
        if args.output_format == "json":
            output_text = json.dumps(result, indent=2, ensure_ascii=False)
        else:
            output_text = result["text"].strip()
        
        # Write output
        if args.output:
            output_path = Path(args.output)
            output_path.write_text(output_text, encoding="utf-8")
            if args.verbose:
                print(f"Output written to: {args.output}", file=sys.stderr)
        else:
            print(output_text)
            
    except KeyboardInterrupt:
        print("\nTranscription interrupted by user.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error during transcription: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
