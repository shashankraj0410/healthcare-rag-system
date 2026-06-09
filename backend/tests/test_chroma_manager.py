from app.vectorstore.chroma_manager import (
    ChromaManager
)

manager = ChromaManager(
    persist_directory="./chroma_db"
)

print()
print("HEALTH CHECK")
print("=" * 60)

print(
    manager.health_check()
)

print()
print("CREATING COLLECTION")
print("=" * 60)

collection = (
    manager.get_or_create_collection(
        "medical_knowledge"
    )
)

print(
    collection.name
)

print()
print("COLLECTIONS")
print("=" * 60)

collections = (
    manager.list_collections()
)

for item in collections:

    print(item)

print()
print("DOCUMENT COUNT")
print("=" * 60)

print(
    manager.count_documents(
        "medical_knowledge"
    )
)