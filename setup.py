"""
Setup configuration for Aetius Python3 package
"""
from setuptools import setup, find_packages

# Try to read README, but continue if it doesn't exist
try:
    with open("README.md", "r", encoding="utf-8") as fh:
        long_description = fh.read()
except FileNotFoundError:
    long_description = "Financial analysis and portfolio management application"

setup(
    name="aetius",
    version="3.0.0",
    author="mente371",
    description="Financial analysis and portfolio management application",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/mente371/aetius",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Financial and Insurance Industry",
        "Topic :: Office/Business :: Financial :: Investment",
    ],
    python_requires=">=3.8",
    install_requires=[
        "SQLAlchemy>=2.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-cov>=4.0",
            "black>=22.0",
            "flake8>=4.0",
        ],
        "ml": [
            "scikit-learn>=1.0",
            "numpy>=1.20",
            "pandas>=1.3",
        ],
    },
)