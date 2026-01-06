from pypdf import PdfReader
import sys
import os

def read_pdf(file_path):
    try:
        reader = PdfReader(file_path)
        print(f"--- Content of {file_path} ---")
        print(f"Total Pages: {len(reader.pages)}\n")
        
        for i, page in enumerate(reader.pages):
            print(f"--- Page {i+1} ---")
            print(page.extract_text())
            print("\n")
            
    except Exception as e:
        print(f"Error reading PDF: {e}")

if __name__ == "__main__":
    # Test with an existing PDF
    test_file = "Project_Test_Script.pdf"
    if os.path.exists(test_file):
        read_pdf(test_file)
    else:
        print(f"File {test_file} not found. Please run generate_test_script_pdf.py first.")

