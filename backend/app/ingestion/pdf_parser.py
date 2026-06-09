from pathlib import Path
from typing import List, Dict, Optional
import re
import fitz

from app.utils.logger import logger


class PDFParser:
    """
    Production-grade PDF parser for medical documents.

    Responsibilities:
    - Validate PDF path
    - Extract page text
    - Preserve page numbers
    - Basic text cleaning
    - Return structured page objects
    """

    def __init__(self, pdf_path: str):
        self.pdf_path = Path(pdf_path)

        if not self.pdf_path.exists():
            raise FileNotFoundError(
                f"PDF not found: {self.pdf_path}"
            )

    @staticmethod
    def _clean_text(text: str) -> str:

      if not text:
           return ""

      text = text.replace("\x00", " ")

    # Fix PDF hyphenation
      text = re.sub(
           r'(\w+)-\n(\w+)',
           r'\1\2',
           text
    )

    # Normalize newlines
      text = re.sub(
        r'\n{3,}',
        '\n\n',
          text
    )

      return text.strip()

    def extract_pages(
        self,
        start_page: Optional[int] = None,
        end_page: Optional[int] = None
    ) -> List[Dict]:
        """
        Extract pages from PDF.

        Parameters
        ----------
        start_page : int
            0-based page index

        end_page : int
            0-based page index

        Returns
        -------
        List[Dict]
        """

        pages = []

        logger.info(
            f"Opening PDF: {self.pdf_path}"
        )

        with fitz.open(self.pdf_path) as doc:

            total_pages = len(doc)

            start = start_page if start_page is not None else 0
            end = end_page if end_page is not None else total_pages

            logger.info(
                f"Extracting pages {start} to {end}"
            )

            for page_index in range(start, end):

                page = doc[page_index]

                raw_text = page.get_text()

                cleaned_text = self._clean_text(
                    raw_text
                )

                pages.append(
                    {
                        "page_number": page_index + 1,
                        "text": cleaned_text,
                        "char_count": len(cleaned_text),
                        "source_document": self.pdf_path.name
                    }
                )

        logger.info(
            f"Successfully extracted {len(pages)} pages"
        )

        return pages

    def get_metadata(self) -> Dict:
        """
        Return PDF metadata.
        """

        with fitz.open(self.pdf_path) as doc:

            metadata = doc.metadata

            return {
                "title": metadata.get("title"),
                "author": metadata.get("author"),
                "subject": metadata.get("subject"),
                "total_pages": len(doc),
                "document_name": self.pdf_path.name
            }