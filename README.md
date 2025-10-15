# OCR Text Extractor

## Overview
The OCR Text Extractor is a Python project designed to extract text from images using Optical Character Recognition (OCR) technology. This project utilizes various libraries to facilitate the extraction process and manage file operations, with an itegrated chatbot based on the Mistral model

## Project Structure
```
intelligent-OCR-text-extractor/
│
├── main.py
├── requirements.txt
│
├── src/
│   ├── ocr.py
│   ├── agent_openrouter.py
│   ├── file_utils.py
│   └── config.py
│
├── input_images/
└── output_texts/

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



## Configuration
You can modify the configuration settings in `src/config.py` to adjust parameters such as the path to the Tesseract executable and other OCR settings.


## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.
