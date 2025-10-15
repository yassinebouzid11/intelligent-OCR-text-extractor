# OCR Text Extractor

## Overview
The OCR Text Extractor is a Python project designed to extract text from images using Optical Character Recognition (OCR) technology. This project utilizes various libraries to facilitate the extraction process and manage file operations.

## Project Structure
```
ocr_text_extractor/
├── src/
│   ├── __init__.py
│   ├── ocr.py
│   ├── file_utils.py
│   └── config.py
├── input_images/
├── output_texts/
├── main.py
├── requirements.txt
└── README.md
```

## Installation
To set up the project, follow these steps:

1. Clone the repository:
   ```
   git clone <repository-url>
   cd ocr_text_extractor
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage
1. Place the images you want to process in the `input_images` directory.
2. Run the main application:
   ```
   python main.py
   ```
3. The extracted text will be saved in the `output_texts` directory.

## Configuration
You can modify the configuration settings in `src/config.py` to adjust parameters such as the path to the Tesseract executable and other OCR settings.

## Dependencies
This project requires the following Python libraries:
- [Tesseract](https://github.com/tesseract-ocr/tesseract)
- [Pillow](https://python-pillow.org/)
- [pytesseract](https://pypi.org/project/pytesseract/)
- [other dependencies as needed]

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.