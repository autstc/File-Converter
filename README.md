# Nexus File Converter

A starter Python file converter framework for converting common formats from compatible categories.

## What it does

- Provides a plugin-style conversion framework
- Supports text-based conversions between hundreds of text-like extensions such as `.txt`, `.md`, `.py`, `.js`, `.css`, `.html`, `.json`, `.yaml`, `.csv`, `.xml`, `.toml`, `.ini` and more
- Supports image conversions between common image types like `.png`, `.jpg`, `.jpeg`, `.bmp`, `.webp`, `.gif`, `.tiff`, `.ico`, `.svg`, and more
- Supports archive recognition for formats such as `.zip`, `.tar`, `.gz`, `.tgz`, `.bz2`, `.7z`, and `.rar`
- Supports binary same-type copy for any extension when source and target match
- Shows compatible target types with `--list`

## Installation

1. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```

## Usage

### Command line

```bash
python file_converter.py input_file output_file
```

Example:

```bash
python file_converter.py data.json data.yaml
python file_converter.py picture.png picture.jpg
python file_converter.py archive.zip archive.tar
```

### GUI mode

```bash
python file_converter.py --gui
```

or

```bash
python gui.py
```

## List supported conversions

```bash
python file_converter.py --list
```

## Build standalone EXE

Install `pyinstaller` and run:

```bash
python -m PyInstaller --onefile --windowed gui.py
```

Or use the helper script on Windows:

```bash
build_exe.bat
```

The executable will be available at `dist\gui.exe`.

## Extending

Add new converters under `converter/converters/` and register them in `converter/registry.py`.
