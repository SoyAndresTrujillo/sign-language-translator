"""
ASL Sign Language Translator
Translates text input into American Sign Language alphabet images.
"""

from PIL import Image
import matplotlib.pyplot as plt
import os
import sys


ASSETS_DIR = os.path.join(os.path.dirname(__file__), "Assets", "single_chunk")


def load_letter_image(letter):
    """Load the ASL image for a given letter."""
    img_path = os.path.join(ASSETS_DIR, f"{letter.upper()}.jpg")
    if os.path.exists(img_path):
        return Image.open(img_path)
    return None


def create_space_image(height):
    """Create a blank image to represent a space between words."""
    return Image.new("RGB", (height // 3, height), color="white")


def translate(text, save_path=None):
    """Translate text to ASL alphabet images. Shows plot and optionally saves to file."""
    if not text.strip():
        print("Please enter some text to translate.")
        return

    images = []
    for char in text:
        if char == " ":
            # We'll add spaces after we know the image height
            images.append("SPACE")
        elif char.isalpha():
            img = load_letter_image(char)
            if img:
                images.append(img)
            else:
                print(f"Warning: No image found for '{char}'")

    if not images:
        print("No translatable characters found.")
        return

    # Get consistent height from first real image
    ref_height = None
    for item in images:
        if isinstance(item, Image.Image):
            ref_height = item.height
            break

    if ref_height is None:
        return

    # Replace SPACE placeholders with blank images
    final_images = []
    for item in images:
        if item == "SPACE":
            final_images.append(create_space_image(ref_height))
        else:
            final_images.append(item)

    # Concatenate all images horizontally
    total_width = sum(img.width for img in final_images)
    max_height = max(img.height for img in final_images)

    combined = Image.new("RGB", (total_width, max_height), color="white")
    x_offset = 0
    for img in final_images:
        combined.paste(img, (x_offset, 0))
        x_offset += img.width

    # Save to file if requested
    if save_path:
        combined.save(save_path)
        print(f'Saved translation to: {save_path}')

    # Display
    fig_width = max(12, len(final_images) * 2)
    plt.figure(figsize=(fig_width, 4))
    plt.imshow(combined)
    plt.axis("off")
    plt.title(f'ASL Translation: "{text}"', fontsize=16, fontweight="bold")
    plt.tight_layout()
    plt.show()

    print(f'Translated "{text}" to ASL! ({len([c for c in text if c.isalpha()])} letters)')


def main():
    if len(sys.argv) > 1:
        text = " ".join(sys.argv[1:])
    else:
        text = input("Enter text to translate to ASL: ")

    output_dir = os.path.join(os.path.dirname(__file__), "output")
    os.makedirs(output_dir, exist_ok=True)
    save_path = os.path.join(output_dir, "translation.jpg")

    translate(text, save_path=save_path)


if __name__ == "__main__":
    main()
