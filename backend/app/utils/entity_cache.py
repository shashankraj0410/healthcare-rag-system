import json
from pathlib import Path

CACHE_FILE = Path(
    "cache/entity_names.json"
)


class EntityCache:

    @staticmethod
    def exists():

        return CACHE_FILE.exists()

    @staticmethod
    def save(entity_names):

        CACHE_FILE.parent.mkdir(
            exist_ok=True
        )

        with open(
            CACHE_FILE,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                entity_names,
                f,
                indent=2
            )

    @staticmethod
    def load():

        with open(
            CACHE_FILE,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)