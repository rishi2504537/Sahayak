import chromadb


def create_vector_store(chunks):
    client = chromadb.Client()
    collection = client.get_or_create_collection(
        name="hcltech_report"
    )

    batch_size = 100
    for start in range(0, len(chunks), batch_size):
        batch = chunks[start:start + batch_size]
        collection.add(
            documents=[chunk["text"] for chunk in batch],
            ids=[str(i) for i in range(start, start + len(batch))],
            metadatas=[{"page": chunk["page"]} for chunk in batch]
        )
    return collection
