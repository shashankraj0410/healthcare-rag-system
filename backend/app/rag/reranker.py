from typing import List, Dict

from app.utils.logger import (
    logger
)


class MedicalReranker:
    """
    Lightweight metadata-aware reranker.
    """

    def rerank(
        self,
        chunks: List[Dict],
        extraction: Dict
    ) -> List[Dict]:

        reranked = []

        symptoms = (
            extraction.get(
                "symptoms",
                []
            )
        )

        age_group = (
            extraction.get(
                "age_group"
            )
        )

        severity = (
            extraction.get(
                "severity"
            )
        )

        for chunk in chunks:

            score = (
                chunk["similarity"]
            )

            text = (
                chunk["text"]
                .lower()
            )

            # -------------------
            # Symptom overlap
            # -------------------

            symptom_matches = 0

            for symptom in symptoms:

                if symptom.lower() in text:

                    symptom_matches += 1

            score += (
                symptom_matches
                * 0.05
            )

            # -------------------
            # Child relevance
            # -------------------

            if age_group == "child":

                child_words = [

                    "child",
                    "children",
                    "infant",
                    "toddler",
                    "pediatric"
                ]

                if any(
                    word in text
                    for word in child_words
                ):
                    score += 0.05

            # -------------------
            # High fever relevance
            # -------------------

            if severity == "high_fever":

                if (
                    "high fever"
                    in text
                ):

                    score += 0.05

            chunk["rerank_score"] = (
                round(
                    score,
                    4
                )
            )

            reranked.append(
                chunk
            )

        reranked.sort(
            key=lambda x:
                x["rerank_score"],
            reverse=True
        )

        logger.info(
            "Reranking completed"
        )

        return reranked