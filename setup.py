"""Setup configuration for Caption Generator"""

# pyright: reportMissingModuleSource=false
from setuptools import setup, find_packages

setup(
    name="caption-generator",
    version="1.0.0",
    description="Multi-language caption translator (Hindi & English)",
    author="Your Name",
    python_requires=">=3.8",
    py_modules=['maker', 'translator', 'caption_handler'],
    install_requires=[
        "google-cloud-translate==3.14.1",
        "langdetect==1.0.9",
        "click==8.1.7",
        "pysrt==1.1.2",
    ],
    entry_points={
        'console_scripts': [
            'caption-gen=maker:cli',
        ],
    },
)


