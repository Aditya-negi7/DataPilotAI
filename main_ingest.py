from src.data.data_loader import load_csv
from src.ai.embeddings import get_embedding
from src.retrieval.vector_store import (
    create_collection,
    add_supplier,
)


def main():

    print("Loading supplier data...")

    df = load_csv("data/suppliers.csv")

    print(f"Loaded {len(df)} suppliers.")

    collection = create_collection()

    for index, (_, row) in enumerate(df.iterrows(), start=1):

        supplier_id = str(row["supplier_id"])
        supplier_name = row["supplier_name"]
        country = row["country"]
        status = row["status"]

        print(f"{index}/{len(df)} : {supplier_name}")

        embedding = get_embedding(supplier_name)

        metadata = {
            "country": country,
            "status": status,
        }

        add_supplier(
            collection=collection,
            supplier_id=supplier_id,
            document=supplier_name,
            embedding=embedding,
            metadata=metadata,
        )

    print("\n✅ Bulk ingestion completed successfully.")


if __name__ == "__main__":
    main()