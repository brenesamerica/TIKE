#!/usr/bin/env python3
"""Extract images from PDF using PyPDF2 low-level API."""

import os
from PyPDF2 import PdfReader

PDF_PATH = "/mnt/c/Users/brene/Documents/TIKE/Para minden (1).pdf"
IMAGES_DIR = "/mnt/c/Users/brene/Documents/TIKE/extracted/images"

def main():
    os.makedirs(IMAGES_DIR, exist_ok=True)

    print("Opening PDF...")
    reader = PdfReader(PDF_PATH)
    num_pages = len(reader.pages)
    print("Total pages: {}".format(num_pages))

    image_count = 0

    for page_num, page in enumerate(reader.pages):
        try:
            if '/XObject' in page['/Resources']:
                xobjects = page['/Resources']['/XObject'].get_object()
                for obj_name in xobjects:
                    obj = xobjects[obj_name]
                    if obj['/Subtype'] == '/Image':
                        try:
                            # Get image data
                            size = (obj['/Width'], obj['/Height'])
                            data = obj.get_data()

                            # Determine file extension
                            if '/Filter' in obj:
                                filter_type = obj['/Filter']
                                if filter_type == '/DCTDecode':
                                    ext = 'jpg'
                                elif filter_type == '/FlateDecode':
                                    ext = 'png'
                                elif filter_type == '/JPXDecode':
                                    ext = 'jp2'
                                else:
                                    ext = 'bin'
                            else:
                                ext = 'bin'

                            filename = "page{}_{}.{}".format(page_num + 1, obj_name.replace('/', ''), ext)
                            filepath = os.path.join(IMAGES_DIR, filename)

                            with open(filepath, 'wb') as f:
                                f.write(data)

                            image_count += 1
                            print("  Saved: {} ({}x{})".format(filename, size[0], size[1]))
                        except Exception as e:
                            print("  Error extracting {}: {}".format(obj_name, e))
        except Exception as e:
            pass

        if (page_num + 1) % 50 == 0:
            print("Processed {}/{} pages, {} images extracted...".format(page_num + 1, num_pages, image_count))

    print("\nTotal images extracted: {}".format(image_count))

if __name__ == "__main__":
    main()
