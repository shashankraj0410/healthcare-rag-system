# PROTOTYPE CODE - NOT PRODUCTION READY
import re
from typing import List, Dict


class DocumentAnalyzer:
    """
    Extract medical entries from parsed PDF pages.
    """

    def __init__(self):
        pass

    @staticmethod
    def _is_entry_title(line: str) -> bool:
        """
        Heuristic for detecting article titles.
        """

        line = line.strip()

        if not line:
            return False

        if len(line) > 80:
            return False

        section_headers = {
            "Definition",
            "Description",
            "Causes",
            "Symptoms",
            "Diagnosis",
            "Treatment",
            "Prognosis",
            "Prevention",
            "Resources",
            "Purpose",
            "Aftercare",
            "Risks"
        }

        if line in section_headers:
            return False

        if re.search(r"[.:;]", line):
            return False

        words = line.split()

        if len(words) > 8:
            return False

        capitalized_words = sum(
            1 for w in words
            if w[:1].isupper()
        )

        return capitalized_words >= max(
            1,
            len(words) // 2
        )

    def extract_entries(
        self,
        pages: List[Dict]
    ) -> List[Dict]:

        entries = []

        current_entry = None

        for page in pages:

            page_num = page["page_number"]

            lines = page["text"].split("\n")

            for line in lines:

                line = line.strip()

                if not line:
                    continue

                if self._is_entry_title(line):

                    if current_entry:

                        entries.append(
                            current_entry
                        )

                    current_entry = {
                        "entry_name": line,
                        "start_page": page_num,
                        "end_page": page_num,
                        "content": ""
                    }

                    continue

                if current_entry:

                    current_entry["content"] += (
                        line + "\n"
                    )

                    current_entry["end_page"] = page_num

        if current_entry:
            entries.append(current_entry)

        return entries