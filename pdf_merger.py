#!/usr/bin/env python3

import os
import argparse
from PyPDF2 import PdfMerger
from pathlib import Path

def merge_pdfs(input_folder, output_filename="merged.pdf"):
    """
    Merge all PDF files in the specified folder into a single PDF.
    
    Args:
        input_folder (str): Path to the folder containing PDF files
        output_filename (str): Name of the output merged PDF file
    """
    # Create a PDF merger object
    merger = PdfMerger()
    
    # Get all PDF files in the input folder
    pdf_files = sorted([f for f in os.listdir(input_folder) if f.lower().endswith('.pdf')])
    
    if not pdf_files:
        print(f"No PDF files found in {input_folder}")
        return
    
    # Add each PDF to the merger
    for pdf_file in pdf_files:
        file_path = os.path.join(input_folder, pdf_file)
        try:
            merger.append(file_path)
            print(f"Added {pdf_file} to merger")
        except Exception as e:
            print(f"Error processing {pdf_file}: {str(e)}")
    
    # Create output path
    output_path = os.path.join(input_folder, output_filename)
    
    # Write the merged PDF to the output file
    try:
        merger.write(output_path)
        merger.close()
        print(f"\nSuccessfully merged {len(pdf_files)} PDF files into {output_path}")
    except Exception as e:
        print(f"Error saving merged PDF: {str(e)}")

def main():
    # Set up argument parser
    parser = argparse.ArgumentParser(description='Merge PDF files in a specified folder')
    parser.add_argument('folder', help='Path to the folder containing PDF files')
    parser.add_argument('-o', '--output', default='merged.pdf',
                      help='Name of the output merged PDF file (default: merged.pdf)')
    
    # Parse arguments
    args = parser.parse_args()
    
    # Validate folder path
    if not os.path.isdir(args.folder):
        print(f"Error: {args.folder} is not a valid directory")
        return
    
    # Merge PDFs
    merge_pdfs(args.folder, args.output)

if __name__ == '__main__':
    main() 