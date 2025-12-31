# Resources Directory

This folder contains application resources:

- `icon.ico` - Application icon (add your own)
- `icon.png` - PNG version of icon
- Other assets as needed

## Adding Icons

To add a custom application icon:

1. Create a 256x256 PNG image
2. Convert to ICO format using online tools or:
   ```
   pip install pillow
   python -c "from PIL import Image; Image.open('icon.png').save('icon.ico')"
   ```
3. Place `icon.ico` in this folder
4. Run the build script
