from setuptools import setup, find_packages

setup(
    name='lightning-whisper-mlx',
    version='0.0.10',
    packages=find_packages(),
    package_data={
        'lightning_whisper_mlx': ['assets/*']
    },
    entry_points={
        'console_scripts': [
            'lightning-whisper-mlx=lightning_whisper_mlx.__main__:main',
        ],
    },
    install_requires=[
        'huggingface_hub',
        "mlx",
        "numba",
        "numpy",
        "torch",
        "tqdm",
        "more-itertools",
        "tiktoken==0.3.3",
        "scipy"
    ],
)