from typing import Dict, List, Optional
import re

from app.utils.logger import logger


class MedicalEntryExtractor:
    """
    Reconstruct clean encyclopedia articles
    using TOC-derived boundaries.
    """

    def __init__(
        self,
        pages: List[Dict]
    ):
        self.pages = pages

        self.page_lookup = {
            page["page_number"]: page
            for page in pages
        }

    def _collect_pages(
        self,
        start_page: int,
        end_page: int
    ) -> str:

        parts = []

        for page_num in range(
            start_page,
            end_page + 1
        ):

            page = self.page_lookup.get(
                page_num
            )

            if page:
                parts.append(
                    page["text"]
                )

        return "\n".join(parts)

    @staticmethod
    def _find_title_position(
        text: str,
        title: str
    ) -> Optional[int]:

        pattern = re.escape(title)

        match = re.search(
            pattern,
            text,
            flags=re.IGNORECASE
        )

        if match:
            return match.start()

        return None

    def _trim_article(
        self,
        merged_text: str,
        current_title: str,
        next_title: Optional[str]
    ) -> str:

        start_pos = self._find_title_position(
            merged_text,
            current_title
        )

        if start_pos is not None:
            merged_text = merged_text[start_pos:]

        if next_title:

            end_pos = self._find_title_position(
                merged_text,
                next_title
            )

            if end_pos is not None:
                merged_text = merged_text[:end_pos]

        return merged_text.strip()

    def build_article(
        self,
        current_entry: Dict,
        next_entry: Optional[Dict]
    ) -> Dict:

        merged_text = self._collect_pages(
            current_entry["start_page"],
            current_entry["end_page"]
        )

        next_title = None

        if next_entry:
            next_title = next_entry["entry_name"]

        clean_text = self._trim_article(
            merged_text=merged_text,
            current_title=current_entry["entry_name"],
            next_title=next_title
        )

        return {
            "entry_name": current_entry["entry_name"],
            "entry_id": current_entry["entry_id"],
            "start_page": current_entry["start_page"],
            "end_page": current_entry["end_page"],
            "page_count": current_entry["page_count"],
            "raw_text": merged_text,
            "clean_text": clean_text,
            "char_count": len(clean_text)
        }

    def build_articles(
        self,
        toc_entries: List[Dict]
    ) -> List[Dict]:

        logger.info(
            f"Building {len(toc_entries)} articles"
        )

        articles = []

        for idx in range(len(toc_entries)):

            current = toc_entries[idx]

            next_entry = None

            if idx < len(toc_entries) - 1:
                next_entry = toc_entries[idx + 1]

            article = self.build_article(
                current_entry=current,
                next_entry=next_entry
            )

            articles.append(article)

        logger.info(
            f"Successfully built {len(articles)} articles"
        )

        return articles