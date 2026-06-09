from app.utils.logger import (
    logger
)


class QueryExpander:
    """
    Convert extracted symptom
    information into an optimized
    retrieval query.
    """

    def expand(
        self,
        extraction: dict
    ) -> str:

        parts = []

        if extraction["age_group"]:

            parts.append(
                extraction["age_group"]
            )

        parts.extend(
            extraction["symptoms"]
        )

        parts.append(
            "symptoms"
        )

        if extraction["severity"]:

            parts.append(
                extraction["severity"]
                .replace("_", " ")
            )

        if extraction["duration"]:

            parts.append(
                extraction["duration"]
            )

        query = " ".join(parts)

        logger.info(
            f"Expanded query: "
            f"{query}"
        )

        return query