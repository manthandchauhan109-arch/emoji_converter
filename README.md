# Emoji Converter

A simple Python utility using `demoji` and an `EmojiConverter` class to detect emojis in text and map each emoji to its text description.

## Features

- Extracts all emojis from a string along with their human-readable descriptions using `demoji.findall()`.
- Simple, reusable `EmojiConverter` class (`emoji_to_text_converter(input_text)`).
- Configures UTF-8 stdout encoding so emoji output prints cleanly on Windows terminals.

## Project Structure

```text
emoji_converter/
├── emoji_converter.py   # EmojiConverter class and example entrypoint
├── requirements.txt     # Python dependencies (demoji>=1.1.0)
├── .gitignore           # Git ignore rules
└── README.md            # Project documentation
```

## Getting Started

### Prerequisites

- Python 3.8 or higher

### Installation & Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/manthandchauhan109-arch/emoji_converter.git
   cd emoji_converter
   ```

2. (Optional) Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the script:
   ```bash
   python emoji_converter.py
   ```

### Example Usage

```python
from emoji_converter import EmojiConverter

converter = EmojiConverter()
result = converter.emoji_to_text_converter("Hello 😄! Ready soon 🔜")
print(result)
# {'😄': 'grinning face with smiling eyes', '🔜': 'SOON arrow'}
```

## Notes

- Removed the deprecated `demoji.download_codes()` call because `demoji >= 1.1.0` bundles emoji codes automatically and calling `download_codes()` only emits a `FutureWarning`.
- `demoji.findall()` returns a dictionary of `{emoji: description}`. If you want inline text replacement inside a sentence, `demoji.replace(text, ...)` can be used instead.
- Added `sys.stdout.reconfigure(encoding="utf-8")` when running as a script to avoid `UnicodeEncodeError` on Windows consoles.
