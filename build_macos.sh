#!/bin/bash

# This script automates the process of building the ImageBorderApp installer for macOS.
# To run it, open your Terminal, navigate to the project directory, and execute: ./build_macos.sh

# IMPORTANT: This script assumes that the Python application in `main.py` is already
# functional on your macOS machine. It is recommended to test the application first
# by running `python3 main.py` in your terminal after installing dependencies.

echo "--- Setting up Python virtual environment ---"
python3 -m venv venv
source venv/bin/activate

echo "--- Installing dependencies ---"
pip install --upgrade pip
pip install -r requirements.txt
pip install pyinstaller

echo "--- Building the .app bundle with PyInstaller ---"
# We add '--clean' to ensure a fresh build and '--collect-all customtkinter' to include necessary files.
pyinstaller --onefile --windowed --name ImageBorderApp main.py --collect-all customtkinter --clean

echo "--- Creating the .pkg installer ---"
# Define paths for clarity
APP_BUNDLE_PATH="dist/ImageBorderApp.app"
PKG_OUTPUT_PATH="dist/ImageBorderApp.pkg"

# Check if the .app bundle exists
if [ ! -d "$APP_BUNDLE_PATH" ]; then
    echo "Error: The application bundle was not found at $APP_BUNDLE_PATH"
    exit 1
fi

# Create the package
# The identifier should be unique, like com.yourcompany.appname
pkgbuild --install-location /Applications \
         --component "$APP_BUNDLE_PATH" \
         --identifier com.user.imageborderapp \
         "$PKG_OUTPUT_PATH"

echo "--- Build complete! ---"
echo "The installer can be found at: $PKG_OUTPUT_PATH"
