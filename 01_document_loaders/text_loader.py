"""Load a plain-text file into LangChain Documents with TextLoader."""

from pathlib import Path

from langchain_community.document_loaders import TextLoader
from langchain_core.documents import Document

DATA_DIR = Path(__file__).parent / "data"
FILE_PATH = DATA_DIR / "transformers.txt"


def load_text(file_path: Path) -> list[Document]:
    """Read a text file and return it as a list of Documents (one per file)."""
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    loader = TextLoader(file_path, encoding="utf-8")
    return loader.load()


def main() -> None:
    documents = load_text(FILE_PATH)

    print(f"Loaded {len(documents)} document(s)")
    print(f"Type: {type(documents[0]).__name__}")

    doc = documents[0]
    print(f"Metadata: {doc.metadata}")
    print(f"Characters: {len(doc.page_content)}")
    print("-" * 40)
    print(doc.page_content[:500])


if __name__ == "__main__":
    main()
