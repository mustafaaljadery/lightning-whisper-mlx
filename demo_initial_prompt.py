#!/usr/bin/env python3
"""
Demonstration of initial_prompt functionality in Lightning Whisper MLX.

This script shows how to use the initial_prompt feature both through the Python API
and the command line interface.
"""

import sys
from pathlib import Path


def demo_python_api():
    """Demonstrate initial_prompt usage through Python API."""
    print("🐍 Python API Demo")
    print("=" * 50)
    
    print("""
# Basic usage without initial prompt
from lightning_whisper_mlx import LightningWhisperMLX

whisper = LightningWhisperMLX(model="tiny", batch_size=12, quant=None)
result = whisper.transcribe(audio_path="audio.mp3")
print(result['text'])
""")
    
    print("""
# Using initial prompt for custom vocabulary
from lightning_whisper_mlx import LightningWhisperMLX

whisper = LightningWhisperMLX(model="base", batch_size=12, quant=None)

# Provide context with custom vocabulary or proper nouns
result = whisper.transcribe(
    audio_path="audio.mp3",
    initial_prompt="Custom vocabulary: MLX, PyTorch, Whisper, transcription, AI"
)
print(result['text'])
""")
    
    print("""
# Advanced usage with multiple parameters
result = whisper.transcribe(
    audio_path="audio.mp3",
    initial_prompt="Names: John Smith, Jane Doe. Technical terms: API, SDK, MLX",
    language="en",
    word_timestamps=True,
    temperature=0.1
)
print(result['text'])
for segment in result.get('segments', []):
    print(f"[{segment['start']:.2f}s - {segment['end']:.2f}s] {segment['text']}")
""")


def demo_cli():
    """Demonstrate initial_prompt usage through CLI."""
    print("\n💻 Command Line Interface Demo")
    print("=" * 50)
    
    examples = [
        ("Basic transcription", "python -m lightning_whisper_mlx audio.mp3"),
        ("With custom vocabulary", 'python -m lightning_whisper_mlx audio.mp3 --initial_prompt "Custom vocab: AI, MLX, transcription"'),
        ("Specify model and language", "python -m lightning_whisper_mlx audio.mp3 --model base --language en"),
        ("With proper nouns", 'python -m lightning_whisper_mlx audio.mp3 --initial_prompt "Names: John Smith, Jane Doe"'),
        ("Technical vocabulary", 'python -m lightning_whisper_mlx audio.mp3 --initial_prompt "Technical terms: API, SDK, MLX, PyTorch"'),
        ("Save to file", "python -m lightning_whisper_mlx audio.mp3 --output transcript.txt"),
        ("JSON output with timestamps", "python -m lightning_whisper_mlx audio.mp3 --output_format json --word_timestamps"),
        ("Verbose output", "python -m lightning_whisper_mlx audio.mp3 --verbose --initial_prompt \"Debug session\""),
    ]
    
    for description, command in examples:
        print(f"\n# {description}")
        print(f"{command}")


def demo_use_cases():
    """Show practical use cases for initial_prompt."""
    print("\n🎯 Practical Use Cases")
    print("=" * 50)
    
    use_cases = [
        ("Medical transcription", "Medical terms: stethoscope, diagnosis, patient, symptoms"),
        ("Legal transcription", "Legal terms: plaintiff, defendant, objection, sustained"),
        ("Technical meetings", "Technical terms: API, database, deployment, microservices"),
        ("Academic lectures", "Academic terms: hypothesis, methodology, analysis, conclusion"),
        ("Business meetings", "Business terms: revenue, quarterly, stakeholders, ROI"),
        ("Proper nouns", "Names: Dr. Sarah Johnson, Microsoft, San Francisco, GitHub"),
        ("Brand names", "Brands: iPhone, Tesla, Google, Amazon, Netflix"),
        ("Acronyms", "Acronyms: AI, ML, API, SDK, UI, UX, CEO, CTO"),
    ]
    
    print("\nThe initial_prompt parameter helps Whisper better recognize:")
    for category, example in use_cases:
        print(f"\n• {category}:")
        print(f'  --initial_prompt "{example}"')


def main():
    """Run the demonstration."""
    print("🎤 Lightning Whisper MLX - Initial Prompt Feature Demo")
    print("=" * 60)
    
    print("""
The initial_prompt feature allows you to provide context to improve transcription
accuracy, especially for:
• Custom vocabulary and technical terms
• Proper nouns (names, places, brands)
• Domain-specific language
• Acronyms and abbreviations

This feature is now available in both the Python API and CLI!
""")
    
    demo_python_api()
    demo_cli()
    demo_use_cases()
    
    print(f"\n{'=' * 60}")
    print("🎉 Initial prompt support is now fully implemented!")
    print("\nFor more information, run:")
    print("  python -m lightning_whisper_mlx --help")
    print("\nOr check the updated README.md for complete documentation.")


if __name__ == "__main__":
    main()
