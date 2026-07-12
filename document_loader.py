import os
from llama_index.core import SimpleDirectoryReader, Document


def load_documents(data_dir: str):
    """Load files from data_dir and return a list of LlamaIndex Document objects."""
    import fitz  # PyMuPDF -- pip install pymupdf

    docs = []
    for fname in os.listdir(data_dir):
        fpath = os.path.join(data_dir, fname)
        if not os.path.isfile(fpath):
            continue

        if fname.lower().endswith(".pdf"):
            pdf = fitz.open(fpath)
            for page_num, page in enumerate(pdf, start=1):
                text = page.get_text().strip()
                if text:
                    docs.append(
                        Document(
                            text=text,
                            metadata={"file_name": fname, "page_label": str(page_num)},
                        )
                    )
            pdf.close()
        else:
            docs.extend(SimpleDirectoryReader(input_files=[fpath]).load_data())
    return docs
