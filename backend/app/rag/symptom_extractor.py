import re

from app.utils.logger import (
    logger
)


class SymptomExtractor:
    """
    Extract structured information
    from symptom-based questions.

    Extracts:

    - symptoms
    - age_group
    - duration
    - severity
    """

    SYMPTOMS = {

        "fever",
        "cough",
        "headache",
        "vomiting",
        "nausea",
        "diarrhea",
        "rash",
        "fatigue",
        "weakness",
        "dizziness",
        "chest pain",
        "stomach pain",
        "sore throat",
        "runny nose",
        "shortness of breath",
        "itching",
        "swelling",
        "bleeding"
    }

    def extract_symptoms(
        self,
        question: str
    ) -> list[str]:

        q = question.lower()

        symptoms = []

        for symptom in self.SYMPTOMS:

            if symptom in q:

                symptoms.append(
                    symptom
                )

        return symptoms

    def extract_age_group(
        self,
        question: str
    ) -> str | None:

        q = question.lower()

        if any(
            word in q
            for word in [
                "child",
                "kid",
                "toddler",
                "baby",
                "infant"
            ]
        ):
            return "child"

        if any(
            word in q
            for word in [
                "elderly",
                "old age",
                "senior"
            ]
        ):
            return "elderly"

        return None

    def extract_duration(
        self,
        question: str
    ) -> str | None:
    
        q = question.lower()
    
        match = re.search(
            r"(\d+)\s*(day|days|week|weeks|month|months)",
            q
        )
    
        if match:
    
            return match.group(0)
    
        if "a week" in q:
            return "1 week"
    
        if "a month" in q:
            return "1 month"
    
        if "a day" in q:
            return "1 day"
    
        return None

    def extract_severity(
        self,
        question: str
    ) -> str | None:

        q = question.lower()

        fever_match = re.search(
            r"fever\s*(of)?\s*(\d+)",
            q
        )

        if fever_match:

            try:

                temp = int(
                    fever_match.group(2)
                )

                if temp >= 102:

                    return "high_fever"

            except Exception:
                pass

        return None

    def extract(
        self,
        question: str
    ) -> dict:

        result = {

            "symptoms":
                self.extract_symptoms(
                    question
                ),

            "age_group":
                self.extract_age_group(
                    question
                ),

            "duration":
                self.extract_duration(
                    question
                ),

            "severity":
                self.extract_severity(
                    question
                )
        }

        logger.info(
            f"Symptom extraction: "
            f"{result}"
        )

        return result