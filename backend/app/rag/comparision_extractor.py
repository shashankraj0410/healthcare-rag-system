import re


class ComparisonExtractor:

    def extract(
        self,
        query: str
    ):

        query = query.lower()

        patterns = [

            r"compare (.+?) and (.+)",

            r"difference between (.+?) and (.+)",

            r"(.+?) vs (.+)",

            r"(.+?) versus (.+)"
        ]

        for pattern in patterns:

            match = re.search(
                pattern,
                query
            )

            if match:

                return (
                    match.group(1).strip(),
                    match.group(2).strip()
                )

        return None