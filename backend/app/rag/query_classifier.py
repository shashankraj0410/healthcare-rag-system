from app.utils.logger import logger


class QueryClassifier:
    """
    Classify user medical queries.

    Outputs:
    - disease
    - symptom
    - emergency
    - other
    """

    EMERGENCY_KEYWORDS = {

        "unconscious",
        "not breathing",
        "difficulty breathing",
        "severe chest pain",
        "stroke",
        "heart attack",
        "seizure",
        "suicidal",
        "overdose",
        "collapsed"
    }

    SYMPTOM_KEYWORDS = {

        "fever",
        "cough",
        "pain",
        "vomiting",
        "vomit",
        "headache",
        "dizziness",
        "fatigue",
        "rash",
        "swelling",
        "itching",
        "bleeding",
        "diarrhea",
        "nausea",
        "weakness",
        "sore throat",
        "runny nose"
    }

    DISEASE_PATTERNS = {

        "what is",
        "symptoms of",
        "causes of",
        "treatment of",
        "diagnosis of",
        "definition of"
    }
    
    OVERVIEW_KEYWORDS = {

    "overview",

    "complete overview",

    "full overview",

    "all about",

    "tell me everything about",

    "complete information",

    "full information"
    }
    
    
    EXPLAIN_KEYWORDS = {

    "explain",

    "simple explanation",

    "easy explanation",

    "easy language",

    "like i'm 10",

    "for a patient",

    "in simple words"
}
    
    COMPARISON_KEYWORDS = {

    "compare",

    "difference between",

    "difference",

    "vs",

    "versus"
    }

    def classify(
        self,
        question: str
    ) -> str:

        q = question.lower()
        
        for keyword in self.EXPLAIN_KEYWORDS:

            if keyword in q:
        
                logger.info(
                    "Query classified as explanation"
                )
        
                return "explanation"
        
        for keyword in self.COMPARISON_KEYWORDS:
        
            if keyword in q:
        
                logger.info(
                    "Query classified as comparison"
                )
        
                return "comparison"

        for keyword in self.EMERGENCY_KEYWORDS:

            if keyword in q:

                logger.info(
                    "Query classified as emergency"
                )

                return "emergency"

        for keyword in self.DISEASE_PATTERNS:

            if keyword in q:

                logger.info(
                    "Query classified as disease"
                )

                return "disease"

        for keyword in self.SYMPTOM_KEYWORDS:

            if keyword in q:

                logger.info(
                    "Query classified as symptom"
                )

                return "symptom"

        logger.info(
            "Query classified as disease (default)"
        )

        return "disease"