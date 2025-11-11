#!/bin/bash

# This script automates the process of building the ImageBorderApp installer for macOS.
# To run it, open your Terminal, navigate to the project directory, and execute: ./build_macos.sh

echo "--- Setting up Python virtual environment ---"
python3 -m venv venv
source venv/bin/activate

echo "--- Installing dependencies ---"
pip install --upgrade pip
pip install -r requirements.txt
pip install pyinstaller

echo "--- Building the .app bundle with PyInstaller ---"
pyinstaller --onefile --windowed --name ImageBorderApp main.py --collect-all customtkinter --clean

echo "--- Creating staging directory for the installer ---"
# Define paths for clarity
APP_BUNDLE_PATH="dist/ImageBorderApp.app"
PKG_OUTPUT_PATH="dist/ImageBorderApp.pkg"
STAGING_DIR="staging"

# Check if the .app bundle exists
if [ ! -d "$APP_BUNDLE_PATH" ]; then
    echo "Error: The application bundle was not found at $APP_BUNDLE_PATH"
    exit 1
fi

# Create a clean staging directory that mirrors the final installation structure
rm -rf "$STAGING_DIR"
mkdir -p "$STAGING_DIR/Applications"

# Move the app bundle into the staging directory
mv "$APP_BUNDLE_PATH" "$STAGING_DIR/Applications/"

echo "--- Creating the .pkg installer from the staging directory ---"
# Build the package from the staging directory root.
# This ensures the file hierarchy is preserved during installation.
pkgbuild --root "$STAGING_DIR" \
         --identifier com.user.imageborderapp \
         "$PKG_OUTPUT_PATH"

# Clean up the staging directory
rm -rf "$STAGING_DIR"

echo "--- Build complete! ---"
echo "The installer can be found at: $PKG_OUTPUT_PATH"
