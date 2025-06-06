# Lightning Whisper MLX

An incredibly fast implementation of Whisper optimized for Apple Silicon.

![Whisper Decoding Speed](./speed_image.png)

10x faster than Whisper CPP, 4x faster than current MLX Whisper implementation.

## Features

- **Batched Decoding** -> Higher Throughput
- **Distilled Models** -> Faster Decoding (less layers)
- **Quantized Models** -> Faster Memory Movement
- _Coming Soon: Speculative Decoding -> Faster Decoding with Assistant Model_

## Installation

Install lightning whisper mlx using pip:

```bash
pip install lightning-whisper-mlx
```

## Usage

### Python API

Models

```
["tiny", "small", "distil-small.en", "base", "medium", distil-medium.en", "large", "large-v2", "distil-large-v2", "large-v3", "distil-large-v3"]
```

Quantization

```
[None, "4bit", "8bit"]
```

#### Basic Example

```python
from lightning_whisper_mlx import LightningWhisperMLX

whisper = LightningWhisperMLX(model="distil-medium.en", batch_size=12, quant=None)

text = whisper.transcribe(audio_path="/audio.mp3")['text']

print(text)
```

#### Using Initial Prompt for Custom Vocabulary

```python
from lightning_whisper_mlx import LightningWhisperMLX

whisper = LightningWhisperMLX(model="base", batch_size=12, quant=None)

# Provide context with custom vocabulary or proper nouns
result = whisper.transcribe(
    audio_path="/audio.mp3",
    initial_prompt="Custom vocabulary: MLX, PyTorch, Whisper, transcription"
)

print(result['text'])
```

### Command Line Interface

You can also use Lightning Whisper MLX from the command line:

```bash
# Basic usage
python -m lightning_whisper_mlx audio.mp3

# With custom vocabulary
python -m lightning_whisper_mlx audio.mp3 --initial_prompt "Custom vocab: AI, MLX, transcription"

# Specify model and language
python -m lightning_whisper_mlx audio.mp3 --model base --language en

# Save output to file
python -m lightning_whisper_mlx audio.mp3 --output transcript.txt

# JSON output with timestamps
python -m lightning_whisper_mlx audio.mp3 --output_format json --word_timestamps
```

#### CLI Options

- `--initial_prompt`: Provide context for better transcription accuracy
- `--model`: Choose the Whisper model (tiny, small, base, medium, large, etc.)
- `--language`: Specify audio language (auto-detect if not provided)
- `--batch_size`: Batch size for processing (default: 12)
- `--quant`: Quantization level (4bit, 8bit, or None)
- `--word_timestamps`: Extract word-level timestamps
- `--output`: Save output to file
- `--output_format`: Output format (text or json)
- `--verbose`: Enable verbose output

For full CLI options, run:
```bash
python -m lightning_whisper_mlx --help
```

## Notes

- The default batch_size is `12`, higher is better for throughput but you might run into memory issues. The heuristic is it really depends on the size of the model. If you are running the smaller models, then higher batch size, larger models, lower batch size. Also keep in mind your unified memory!

## Credits

- [Mustafa](https://github.com/mustafaaljadery) - Creator of Lightning Whisper MLX
- [Awni](https://github.com/awni) - Implementation of Whisper MLX (I built on top of this)
- [Vaibhav](https://github.com/Vaibhavs10) - Inspired me to build this (He created a version optimized for Cuda)
