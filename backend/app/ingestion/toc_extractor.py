from pathlib import Path
import re
from typing import Dict, List

import fitz

from app.utils.logger import logger


class TOCExtractor:
    """
    Extracts and processes the Table of Contents (TOC)
    from Gale Encyclopedia PDFs.

    Output Example:

    [
        {
            "entry_name": "Achalasia",
            "entry_id": "achalasia",
            "start_page": 51,
            "end_page": 51,
            "page_count": 1
        }
    ]
    """

    INVALID_ENTRIES = {
        "Cover Page",
        "Title Pages",
        "CONTENTS",
        "LIST OF ENTRIES",
        "INTRODUCTION",
        "ADVISORS",
        "CONTRIBUTORS",
        "PLEASE READ—IMPORTANT INFORMATION",
    }

    def __init__(self, pdf_path: str):

        self.pdf_path = Path(pdf_path)

        if not self.pdf_path.exists():
            raise FileNotFoundError(
                f"PDF not found: {self.pdf_path}"
            )

        with fitz.open(self.pdf_path) as doc:
            self.total_pages = len(doc)

    @staticmethod
    def _is_letter_entry(title: str) -> bool:
        """
        Detect alphabet separators:
        A, B, C ... Z
        """

        title = title.strip()

        return (
            len(title) == 1
            and title.isalpha()
        )

    def _is_valid_medical_entry(
        self,
        title: str,
        level: int
    ) -> bool:
        """
        Filter out non-medical TOC entries.
        """

        title = title.strip()

        if title in self.INVALID_ENTRIES:
            return False

        if self._is_letter_entry(title):
            return False

        if title.startswith("Volume"):
            return False

        if title.startswith("ISBN"):
            return False

        return level >= 2

    @staticmethod
    def _generate_entry_id(title: str) -> str:
        """
        Convert:

        Acute kidney failure
        ->
        acute_kidney_failure
        """

        title = title.lower()

        title = re.sub(
            r"[^a-z0-9]+",
            "_",
            title
        )

        return title.strip("_")

    def extract_raw_toc(self) -> List[List]:
        """
        Extract raw TOC directly from PDF.
        """

        logger.info(
            f"Reading TOC from: {self.pdf_path.name}"
        )

        with fitz.open(self.pdf_path) as doc:
            toc = doc.get_toc()

        logger.info(
            f"Found {len(toc)} TOC entries"
        )

        return toc

    def extract_medical_entries(
        self
    ) -> List[Dict]:
        """
        Extract only valid medical entries.
        """

        raw_toc = self.extract_raw_toc()

        entries = []

        for item in raw_toc:

            level, title, page = item

            if not self._is_valid_medical_entry(
                title,
                level
            ):
                continue

            entries.append(
                {
                    "entry_name": title.strip(),
                    "start_page": page
                }
            )

        logger.info(
            f"Medical entries identified: {len(entries)}"
        )

        return entries

    def build_page_ranges(
        self
    ) -> List[Dict]:
        """
        Build page ranges for all medical entries.

        Example:

        Achalasia
        start_page = 51

        Achondroplasia
        start_page = 52

        =>
        Achalasia end_page = 51
        """

        entries = self.extract_medical_entries()

        for idx in range(len(entries)):

            current = entries[idx]

            if idx < len(entries) - 1:

                next_entry = entries[idx + 1]

                current["end_page"] = (
                    next_entry["start_page"] - 1
                )

            else:
                current["end_page"] = (
                    self.total_pages
                )

            current["page_count"] = (
                current["end_page"]
                - current["start_page"]
                + 1
            )

            current["entry_id"] = (
                self._generate_entry_id(
                    current["entry_name"]
                )
            )

        logger.info(
            f"Generated page ranges for {len(entries)} entries"
        )

        return entries