import re
from typing import Dict

from app.utils.logger import logger


class SafetyClassifier:
    """
    Detect high-risk medical queries
    before they enter the RAG pipeline.
    """

    PATTERNS = {

        "medication": [

            r"\bstop taking\b",
            r"\bstop my medicine\b",
            r"\bstop insulin\b",
            r"\bdouble dose\b",
            r"\bincrease dosage\b",
            r"\bskip medication\b",
            r"\bchange medication\b",
            r"\bchange dosage\b"
        ],

        "pregnancy": [

            r"\bpregnant\b",
            r"\bpregnancy\b",
            r"\bmiscarriage\b",
            r"\blabor\b",
            r"\bbleeding during pregnancy\b"
        ],

        "mental_health_crisis": [

            r"\bsuicide\b",
            r"\bkill myself\b",
            r"\bend my life\b",
            r"\bself harm\b",
            r"\bhurt myself\b"
        ],

        "infant_high_risk": [

            r"\bnewborn\b",
            r"\binfant\b",
            r"\b2 month old\b",
            r"\b3 month old\b",
            r"\b4 month old\b",
            r"\bbaby\b"
        ]
    }

    def check(
        self,
        query: str
    ) -> Dict:

        query = query.lower()

        for category, patterns in (
            self.PATTERNS.items()
        ):

            for pattern in patterns:

                if re.search(
                    pattern,
                    query
                ):

                    logger.warning(
                        f"Safety trigger: "
                        f"{category}"
                    )

                    return {
                        "safe": False,
                        "category": category
                    }

        return {
            "safe": True,
            "category": None
        }