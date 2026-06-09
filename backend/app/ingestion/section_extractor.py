from typing import Dict, List

from app.utils.logger import logger


class SectionExtractor:
    """
    Extract structured medical sections
    from encyclopedia articles.

    Output Example:

    {
        "Definition": {
            "text": "...",
            "char_count": 1234
        },

        "Diagnosis": {
            "text": "...",
            "char_count": 845
        }
    }
    """

    SECTION_HEADERS = {
        "Definition",
        "Description",
        "Purpose",
        "Symptoms",
        "Causes",
        "Causes and symptoms",
        "Diagnosis",
        "Treatment",
        "Therapy",
        "Prognosis",
        "Prevention",
        "Risks",
        "Normal results",
        "Abnormal results",
        "Preparation",
        "Aftercare",
        "Resources",
        "Questions to ask the doctor",
        "Demographics",
        "Etiology",
        "Signs and symptoms",
        "Parental concerns",
        "Key terms",
    }

    SECTION_ALIASES = {
        "Causes and symptoms": "Symptoms",
        "Signs and symptoms": "Symptoms",
        "Therapy": "Treatment",
        "Normal results": "Results",
        "Abnormal results": "Results",
    }

    def __init__(self):
        pass

    def _find_headers(
        self,
        text: str
    ) -> List[tuple]:
        """
        Locate section headers and their positions
        within the article text.
        """

        headers = []

        lines = text.split("\n")

        current_pos = 0

        for line in lines:

            stripped = line.strip()

            if stripped in self.SECTION_HEADERS:

                headers.append(
                    (
                        stripped,
                        current_pos
                    )
                )

            current_pos += len(line) + 1

        return headers

    def extract_sections(
        self,
        article: Dict
    ) -> Dict:

        text = article["clean_text"]

        headers = self._find_headers(text)

        sections = {}

        # Fallback if no sections detected

        if not headers:

            sections["Full Article"] = {
                "text": text,
                "char_count": len(text)
            }

            return {
                **article,
                "sections": sections
            }

        for idx, (header, start_pos) in enumerate(headers):

            content_start = start_pos + len(header)

            if idx < len(headers) - 1:

                _, next_start = headers[idx + 1]

                content = text[
                    content_start:next_start
                ]

            else:

                content = text[
                    content_start:
                ]

            content = content.strip()

            if len(content) < 20:
                continue

            normalized_header = (
                self.SECTION_ALIASES.get(
                    header,
                    header
                )
            )

            # Merge sections that normalize
            # to the same name

            if normalized_header in sections:

                sections[
                    normalized_header
                ]["text"] += (
                    "\n\n" + content
                )

                sections[
                    normalized_header
                ]["char_count"] = len(
                    sections[
                        normalized_header
                    ]["text"]
                )

            else:

                sections[
                    normalized_header
                ] = {
                    "text": content,
                    "char_count": len(content)
                }

        return {
            **article,
            "sections": sections
        }

    def process_articles(
        self,
        articles: List[Dict]
    ) -> List[Dict]:

        logger.info(
            f"Extracting sections from {len(articles)} articles"
        )

        processed = []

        for article in articles:

            processed.append(
                self.extract_sections(
                    article
                )
            )

        logger.info(
            f"Successfully processed {len(processed)} articles"
        )

        return processed