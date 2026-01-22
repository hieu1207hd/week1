import fitz  # PyMuPDF
import os
from unidecode import unidecode

PDF_DIR = "PDF"
IMAGE_ROOT = "Images"

os.makedirs(IMAGE_ROOT, exist_ok=True)

def clean_name(name: str):
    """
    Bỏ dấu tiếng Việt + ký tự lạ
    """
    name = unidecode(name)
    name = name.replace(" ", "_")
    return name

for pdf_file in os.listdir(PDF_DIR):
    if not pdf_file.lower().endswith(".pdf"):
        continue

    pdf_path = os.path.join(PDF_DIR, pdf_file)

    base_name = os.path.splitext(pdf_file)[0]
    safe_name = clean_name(base_name)

    output_dir = os.path.join(IMAGE_ROOT, safe_name)
    os.makedirs(output_dir, exist_ok=True)

    doc = fitz.open(pdf_path)

    for i, page in enumerate(doc):
        output_path = os.path.join(output_dir, f"page_{i+1}.png")

        # Nếu ảnh đã tồn tại thì bỏ qua (tránh đọc lại)
        if os.path.exists(output_path):
            continue

        pix = page.get_pixmap(dpi=200)
        pix.save(output_path)

        print(f"Saved: {output_path}")

    doc.close()
