import sys
from pypdf import PdfReader

def read_pdf(file_path, out_path):
    try:
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            t = page.extract_text()
            if t: text += t + "\n"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except Exception as e:
        print(f"Error reading {file_path}: {e}")

if __name__ == "__main__":
    read_pdf(sys.argv[1], sys.argv[2])
