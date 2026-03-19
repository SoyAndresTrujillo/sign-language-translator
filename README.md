# ASL Sign Language Translator

Translate any text into American Sign Language (ASL) fingerspelling images. Type a word or phrase, and the translator maps each letter to its corresponding ASL hand gesture, producing a combined image of the full translation.

![ASL Alphabet Reference](Assets/Chunk.jpg)

## Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/getting-started/installation/) (Python package manager)

## Setup

1. Clone the repository:

```bash
git clone https://github.com/your-username/sign-language-translator.git
cd sign-language-translator
```

2. Install dependencies:

```bash
uv sync
```

## Usage

**With a command-line argument:**

```bash
uv run translator.py "HELLO WORLD"
```

**Interactive mode:**

```bash
uv run translator.py
# Enter text to translate to ASL: HELLO WORLD
```

The translator will:
1. Display the ASL translation in a matplotlib window
2. Save the image to `output/translation.jpg`

## Example Output

Running `uv run translator.py "HELLO WORLD"`:

![HELLO WORLD in ASL](Assets/hello_worl_example.jpg)

## How It Works

1. Individual ASL hand gesture images (`A.jpg`–`Z.jpg`) are stored in `Assets/single_chunk/`.
2. **`translator.py`** — Takes text input, loads each letter's ASL image, concatenates them horizontally using Pillow, and displays/saves the result with matplotlib.

## Credits

ASL alphabet illustrations designed by [freepik.com](https://www.freepik.com).

Inspired by [Create Your Own Sign Language Translator on Python!](https://medium.com/design-bootcamp/create-your-own-sign-language-translator-on-python-66616ac575ac) by Sumit Tripathi.
