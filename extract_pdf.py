#!/usr/bin/env python3
"""Extract text and images from the PDF file."""

import os
import sys
from PyPDF2 import PdfReader

PDF_PATH = "/mnt/c/Users/brene/Documents/TIKE/Para minden (1).pdf"
OUTPUT_DIR = "/mnt/c/Users/brene/Documents/TIKE/extracted"
TEXT_FILE = os.path.join(OUTPUT_DIR, "content.txt")
IMAGES_DIR = os.path.join(OUTPUT_DIR, "images")

def main():
    # Create output directories
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(IMAGES_DIR, exist_ok=True)

    print("Opening PDF: {}".format(PDF_PATH))
    reader = PdfReader(PDF_PATH)

    num_pages = len(reader.pages)
    print("Total pages: {}".format(num_pages))

    # Extract text
    print("\nExtracting text...")
    with open(TEXT_FILE, 'w', encoding='utf-8') as f:
        for i, page in enumerate(reader.pages):
            try:
                text = page.extract_text()
                if text:
                    f.write("\n" + "="*60 + "\n")
                    f.write("PAGE {}\n".format(i+1))
                    f.write("="*60 + "\n\n")
                    f.write(text)
            except Exception as e:
                print("  Error on page {}: {}".format(i+1, e))
            if (i + 1) % 50 == 0:
                print("  Processed {}/{} pages...".format(i+1, num_pages))

    print("\nText saved to: {}".format(TEXT_FILE))

    # Extract images
    print("\nExtracting images...")
    image_count = 0
    for i, page in enumerate(reader.pages):
        try:
            if hasattr(page, 'images'):
                for j, image in enumerate(page.images):
                    try:
                        image_path = os.path.join(IMAGES_DIR, "page{}_img{}_{}".format(i+1, j+1, image.name))
                        with open(image_path, 'wb') as img_file:
                            img_file.write(image.data)
                        image_count += 1
                    except Exception as e:
                        print("  Error saving image on page {}: {}".format(i+1, e))
        except Exception as e:
            pass  # Page might not have images attribute

        if (i + 1) % 50 == 0:
            print("  Scanned {}/{} pages for images...".format(i+1, num_pages))

    print("\nExtracted {} images to: {}".format(image_count, IMAGES_DIR))
    print("\nDone!")

if __name__ == "__main__":
    main()
