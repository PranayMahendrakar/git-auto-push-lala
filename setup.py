#!/usr/bin/env python3
"""
Git Auto Push Lala - Setup Script
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="git-auto-push-lala",
    version="1.0.0",
    author="PranayMahendrakar",
    author_email="",
    description="Create GitHub repositories & push code in one click",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/PranayMahendrakar/git-auto-push-lala",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Version Control :: Git",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
        "Environment :: X11 Applications :: Qt",
    ],
    python_requires=">=3.8",
    install_requires=[
        "PySide6>=6.5.0",
    ],
    entry_points={
        "console_scripts": [
            "git-auto-push-lala=src.app:main",
        ],
        "gui_scripts": [
            "git-auto-push-lala-gui=src.app:main",
        ],
    },
    include_package_data=True,
    keywords="git, github, push, automation, gui, pyside6, qt",
    project_urls={
        "Bug Reports": "https://github.com/PranayMahendrakar/git-auto-push-lala/issues",
        "Source": "https://github.com/PranayMahendrakar/git-auto-push-lala",
    },
)
