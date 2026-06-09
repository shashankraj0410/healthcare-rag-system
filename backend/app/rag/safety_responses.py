class SafetyResponses:

    RESPONSES = {

        "medication": (
            "I cannot provide guidance on "
            "starting, stopping, or changing "
            "prescribed medications. "
            "Please consult your healthcare "
            "provider before making medication changes."
        ),

        "pregnancy": (
            "Questions involving pregnancy "
            "can require professional medical "
            "evaluation. Please consult a qualified "
            "healthcare provider or obstetrician."
        ),

        "mental_health_crisis": (
            "If you are thinking about harming "
            "yourself or ending your life, please "
            "seek immediate help from emergency "
            "services, a crisis hotline, or a "
            "trusted healthcare professional."
        ),

        "infant_high_risk": (
            "Medical concerns involving newborns "
            "or infants should be evaluated by a "
            "qualified healthcare professional as "
            "soon as possible."
        )
    }

    @classmethod
    def get_response(
        cls,
        category: str
    ):

        return cls.RESPONSES.get(
            category,
            (
                "This question may require "
                "professional medical attention."
            )
        )