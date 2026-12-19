
from pdf_reader import extract_text_from_pdf

pdf_path = input("Enter PDF file path: ")

text = extract_text_from_pdf(pdf_path)

if text.strip():
    print("\nPDF Text Extracted Successfully!\n")
    print(text)
else:
    print("No text found in this PDF.")
