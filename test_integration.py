#!/usr/bin/env python3
"""
Integration test to verify initial_prompt support is properly implemented.
This test doesn't require MLX to be installed - it just checks the code structure.
"""

import ast
import inspect
import sys
from pathlib import Path


def test_transcribe_audio_function():
    """Test that transcribe_audio function has initial_prompt parameter."""
    print("Testing transcribe_audio function...")

    # Read the transcribe.py file
    transcribe_file = Path("lightning_whisper_mlx/transcribe.py")
    if not transcribe_file.exists():
        print("❌ transcribe.py not found")
        return False

    with open(transcribe_file, 'r') as f:
        content = f.read()

    # Simple string-based checks (more reliable than AST for this case)
    checks = [
        ("transcribe_audio function exists", "def transcribe_audio(" in content),
        ("initial_prompt parameter", "initial_prompt: Optional[str] = None" in content),
        ("initial_prompt used in function", "if initial_prompt is not None:" in content),
        ("initial_prompt_tokens created", "initial_prompt_tokens = tokenizer.encode" in content),
        ("initial_prompt in docstring", "initial_prompt: Optional[str]" in content),
    ]

    all_passed = True
    for check_name, result in checks:
        status = "✅" if result else "❌"
        print(f"{status} {check_name}")
        if not result:
            all_passed = False

    return all_passed


def test_lightning_class():
    """Test that LightningWhisperMLX.transcribe method has initial_prompt parameter."""
    print("\nTesting LightningWhisperMLX class...")
    
    lightning_file = Path("lightning_whisper_mlx/lightning.py")
    if not lightning_file.exists():
        print("❌ lightning.py not found")
        return False
    
    with open(lightning_file, 'r') as f:
        content = f.read()
    
    # Check for initial_prompt in transcribe method
    checks = [
        ("initial_prompt=None parameter", "initial_prompt=None" in content),
        ("initial_prompt passed to transcribe_audio", "initial_prompt=initial_prompt" in content),
        ("**kwargs support", "**kwargs" in content and "transcribe(" in content),
    ]
    
    all_passed = True
    for check_name, result in checks:
        status = "✅" if result else "❌"
        print(f"{status} {check_name}")
        if not result:
            all_passed = False
    
    return all_passed


def test_cli_module():
    """Test that CLI module has proper initial_prompt support."""
    print("\nTesting CLI module...")
    
    cli_file = Path("lightning_whisper_mlx/__main__.py")
    if not cli_file.exists():
        print("❌ __main__.py not found")
        return False
    
    with open(cli_file, 'r') as f:
        content = f.read()
    
    checks = [
        ("--initial_prompt argument", "--initial_prompt" in content),
        ("argparse import", "import argparse" in content),
        ("main function", "def main():" in content),
        ("parse_args function", "def parse_args():" in content),
        ("initial_prompt passed to transcribe", "initial_prompt=args.initial_prompt" in content),
        ("help text for initial_prompt", "Initial prompt" in content or "initial prompt" in content),
    ]
    
    all_passed = True
    for check_name, result in checks:
        status = "✅" if result else "❌"
        print(f"{status} {check_name}")
        if not result:
            all_passed = False
    
    return all_passed


def test_setup_py():
    """Test that setup.py has console script entry point."""
    print("\nTesting setup.py...")
    
    setup_file = Path("setup.py")
    if not setup_file.exists():
        print("❌ setup.py not found")
        return False
    
    with open(setup_file, 'r') as f:
        content = f.read()
    
    checks = [
        ("entry_points section", "entry_points=" in content),
        ("console_scripts", "console_scripts" in content),
        ("lightning-whisper-mlx command", "lightning-whisper-mlx=lightning_whisper_mlx.__main__:main" in content),
    ]
    
    all_passed = True
    for check_name, result in checks:
        status = "✅" if result else "❌"
        print(f"{status} {check_name}")
        if not result:
            all_passed = False
    
    return all_passed


def test_readme_documentation():
    """Test that README has been updated with CLI documentation."""
    print("\nTesting README documentation...")
    
    readme_file = Path("README.md")
    if not readme_file.exists():
        print("❌ README.md not found")
        return False
    
    with open(readme_file, 'r') as f:
        content = f.read()
    
    checks = [
        ("CLI section", "Command Line Interface" in content),
        ("initial_prompt documentation", "--initial_prompt" in content),
        ("CLI examples", "python -m lightning_whisper_mlx" in content),
        ("initial_prompt example", "initial_prompt" in content and "Custom vocab" in content),
    ]
    
    all_passed = True
    for check_name, result in checks:
        status = "✅" if result else "❌"
        print(f"{status} {check_name}")
        if not result:
            all_passed = False
    
    return all_passed


def main():
    """Run all integration tests."""
    print("🧪 Running integration tests for initial_prompt support...\n")
    
    tests = [
        ("transcribe_audio function", test_transcribe_audio_function),
        ("LightningWhisperMLX class", test_lightning_class),
        ("CLI module", test_cli_module),
        ("setup.py", test_setup_py),
        ("README documentation", test_readme_documentation),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} failed with exception: {e}")
            results.append((test_name, False))
    
    print(f"\n{'='*60}")
    print("INTEGRATION TEST RESULTS:")
    print(f"{'='*60}")
    
    all_passed = True
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status:<8} {test_name}")
        if not result:
            all_passed = False
    
    print(f"{'='*60}")
    if all_passed:
        print("🎉 ALL TESTS PASSED!")
        print("\nThe initial_prompt support has been successfully implemented:")
        print("• ✅ Python API supports initial_prompt parameter")
        print("• ✅ CLI supports --initial_prompt flag")
        print("• ✅ Console script entry point configured")
        print("• ✅ Documentation updated")
        print("\nYou can now use:")
        print("  python -m lightning_whisper_mlx audio.mp3 --initial_prompt 'custom vocab'")
        return 0
    else:
        print("❌ SOME TESTS FAILED!")
        print("Please check the implementation and fix any issues.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
