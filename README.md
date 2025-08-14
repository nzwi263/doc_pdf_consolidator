# PDF Merger

A simple Python script to merge multiple PDF files in a folder into a single PDF file.

## Requirements

- Python 3.6 or higher
- PyPDF2 library

## Installation

1. Clone this repository or download the files
2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the script from the command line with the following syntax:

```bash
python pdf_merger.py /path/to/pdf/folder [-o output_filename]
```

### Arguments:

- `folder`: (Required) Path to the folder containing PDF files to merge
- `-o, --output`: (Optional) Name of the output merged PDF file (default: merged.pdf)

### Examples:

1. Merge all PDFs in a folder using default output name:
```bash
python pdf_merger.py /path/to/pdfs
```

2. Merge all PDFs in a folder with custom output name:
```bash
python pdf_merger.py /path/to/pdfs -o combined.pdf
```

## Notes

- The script will merge PDFs in alphabetical order
- Only files with .pdf extension (case-insensitive) will be processed
- The merged PDF will be saved in the same folder as the input PDFs
- If a file with the same name as the output already exists, it will be overwritten 