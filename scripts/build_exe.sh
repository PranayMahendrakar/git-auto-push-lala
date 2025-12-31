#!/bin/bash
# Git Auto Push Lala - Linux/macOS Build Script
# Creates a standalone executable using PyInstaller

echo "========================================"
echo "  Git Auto Push Lala - Build Script"
echo "========================================"
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python3 is not installed"
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "ERROR: pip3 is not installed"
    exit 1
fi

# Install PyInstaller if not present
if ! pip3 show pyinstaller &> /dev/null; then
    echo "Installing PyInstaller..."
    pip3 install pyinstaller
fi

# Install PySide6 if not present
if ! pip3 show PySide6 &> /dev/null; then
    echo "Installing PySide6..."
    pip3 install PySide6
fi

echo
echo "Building executable..."
echo

# Navigate to project root
cd "$(dirname "$0")/.."

# Build the executable
pyinstaller \
    --onefile \
    --windowed \
    --name "GitAutoPushLala" \
    --add-data "src:src" \
    --hidden-import "PySide6.QtCore" \
    --hidden-import "PySide6.QtGui" \
    --hidden-import "PySide6.QtWidgets" \
    main.py

if [ $? -ne 0 ]; then
    echo
    echo "ERROR: Build failed!"
    exit 1
fi

echo
echo "========================================"
echo "  Build completed successfully!"
echo "  Output: dist/GitAutoPushLala"
echo "========================================"
echo
