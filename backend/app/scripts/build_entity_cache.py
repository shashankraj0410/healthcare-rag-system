from app.ingestion.toc_extractor import (
    TOCExtractor
)

from app.utils.entity_cache import (
    EntityCache
)

PDF_PATH = (
    "../docs/"
    "The-Gale-Encyclopedia-of-Medicine-3rd-Edition.pdf"
)


def main():

    toc = TOCExtractor(
        PDF_PATH
    )

    entries = (
        toc.build_page_ranges()
    )

    entity_names = [
        entry["entry_name"]
        for entry in entries
    ]

    EntityCache.save(
        entity_names
    )

    print(
        f"Cached "
        f"{len(entity_names)} "
        f"medical entities"
    )


if __name__ == "__main__":
    main()