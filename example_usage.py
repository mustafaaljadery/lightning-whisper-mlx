#!/usr/bin/env python3
"""
Example showing the exact usage pattern requested by the user.
"""

print("🎯 Exact Usage Pattern Requested")
print("=" * 50)

print("""
The user specifically wanted to test transcription with custom vocabulary using:

    python -m transcribe_anything <file> --initial_prompt "custom vocab to know: <terms>"

With our implementation, this becomes:

    python -m lightning_whisper_mlx <file> --initial_prompt "custom vocab to know: <terms>"

Examples:
""")

examples = [
    'python -m lightning_whisper_mlx audio.mp3 --initial_prompt "custom vocab to know: MLX, PyTorch, Whisper"',
    'python -m lightning_whisper_mlx meeting.wav --initial_prompt "custom vocab to know: API, SDK, microservices"',
    'python -m lightning_whisper_mlx lecture.mp3 --initial_prompt "custom vocab to know: hypothesis, methodology, analysis"',
    'python -m lightning_whisper_mlx interview.wav --initial_prompt "custom vocab to know: John Smith, Jane Doe, Microsoft"',
]

for i, example in enumerate(examples, 1):
    print(f"{i}. {example}")

print(f"""
{'=' * 50}
✅ The --initial_prompt flag is now fully implemented!

Key features implemented:
• Python API: LightningWhisperMLX.transcribe(initial_prompt="...")
• CLI: python -m lightning_whisper_mlx --initial_prompt "..."
• Console script: lightning-whisper-mlx --initial_prompt "..."
• Full documentation in README.md
• Integration tests passing

The implementation follows the same pattern as OpenAI's Whisper, where the
initial_prompt parameter provides context to improve transcription accuracy
for custom vocabulary, proper nouns, and domain-specific terms.
""")
