"""Setup configuration for the Legume library."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="legume",
    version="0.1.0",
    author="Python Legume Library Contributors",
    author_email="",
    description="A comprehensive Python library for working with legumes",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/legume",
    packages=find_packages(exclude=["tests", "examples"]),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.7",
    install_requires=[],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-cov>=4.0",
            "black>=22.0",
            "flake8>=5.0",
            "mypy>=0.990",
        ],
    },
    keywords="legumes beans lentils peas nutrition cooking food",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/legume/issues",
        "Source": "https://github.com/yourusername/legume",
    },
)
