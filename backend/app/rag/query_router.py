import re
from typing import Optional


class QueryRouter:
    """
    Detect medical section intent
    from user queries.
    """

    SECTION_PATTERNS = {

    "Symptoms": [

        r"\bsymptom\b",
        r"\bsymptoms\b",
        r"\bsign\b",
        r"\bsigns\b",

        r"\bmanifestation\b",
        r"\bmanifestations\b",

        r"\bpresentation\b"
    ],

    "Diagnosis": [

        r"\bdiagnosis\b",
        r"\bdiagnose\b",
        r"\bdiagnosed\b",

        r"\btest\b",
        r"\btests\b",

        r"\bscreening\b",

        r"\bdetected\b"
    ],

    "Treatment": [

        r"\btreat\b",
        r"\btreated\b",
        r"\btreatment\b",

        r"\btherapy\b",
        r"\btherapies\b",

        r"\bmanage\b",
        r"\bmanagement\b",

        r"\bcure\b",
        r"\bcured\b",

        r"\bmedication\b",
        r"\bmedications\b"
        
        r"\btreating\b"
    ],

    "Causes": [

        r"\bcause\b",
        r"\bcauses\b",

        r"\bwhy\b",

        r"\breason\b",
        r"\breasons\b",

        r"\borigin\b"
        
        r"\bcaused by\b"
    ],

    "Prevention": [

        r"\bprevent\b",

         r"\bprevention\b",
     
         r"\bprevented\b",
     
         r"\bpreventing\b",
     
         r"\bavoid\b",
     
         r"\breduce risk\b"
    ],

    "Prognosis": [

        r"\bprognosis\b",

        r"\boutlook\b",

        r"\brecovery\b",

        r"\bsurvival\b"
        
        r"\bfuture\b"
    ],

    "Definition": [

        r"\bwhat is\b",

        r"\bdefine\b",

        r"\bdefinition\b",

        r"\bmeaning\b"
    ]
}

    def detect_section(
        self,
        query: str
    ) -> Optional[str]:

        query = query.lower()

        for section, patterns in (
            self.SECTION_PATTERNS.items()
        ):

            for pattern in patterns:

                if re.search(
                    pattern,
                    query
                ):
                    return section

        return None