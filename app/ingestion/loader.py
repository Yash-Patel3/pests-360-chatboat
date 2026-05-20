import os

from app.ingestion.pdf_reader import extract_text_from_pdf
from app.ingestion.image_reader import extract_text_from_image

SUPPORTED_EXTENSIONS = [".pdf", ".png", ".jpg", ".jpeg"]

def load_documents(folder_path):

    documents = []

    for root, dirs, files in os.walk(folder_path):

        for file in files:

            file_path = os.path.join(root, file)

            ext = os.path.splitext(file)[1].lower()

            try:

                if ext == ".pdf":

                    text = extract_text_from_pdf(file_path)

                elif ext in [".png", ".jpg", ".jpeg"]:

                    text = extract_text_from_image(file_path)

                else:
                    continue

                documents.append({
                    "file_name": file,
                    "path": file_path,
                    "content": text
                })

                print(f"Loaded: {file}")

            except Exception as e:

                print(f"Error processing {file}: {e}")

    return documents