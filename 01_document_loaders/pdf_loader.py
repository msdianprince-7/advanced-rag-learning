"""Load a PDF into LangChain Documents with PyPDFLoader (one Document per page)."""

from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document

DATA_DIR = Path(__file__).parent / "data"
FILE_PATH = DATA_DIR / "attention_is_all_you_need.pdf"


def load_pdf(file_path: Path, mode: str = "page") -> list[Document]:
    """Load a PDF.

    mode="page"   -> one Document per page (page number kept in metadata)
    mode="single" -> the whole PDF as a single Document
    """
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    loader = PyPDFLoader(file_path.as_posix(), mode=mode)
    return loader.load()


def main() -> None:
    pages = load_pdf(FILE_PATH, mode="page")

    print(f"Loaded {len(pages)} page(s)")

    first_page = pages[0]
    print(f"Metadata: {first_page.metadata}")
    print("-" * 40)
    print(first_page.page_content[:500])


if __name__ == "__main__":
    main()
