# query.py
import chromadb
from sentence_transformers import SentenceTransformer
from config import DB_PATH, COLLECTION_NAME, MODEL_NAME


def main():

    print("加载模型...")
    model = SentenceTransformer(MODEL_NAME)

    print("连接向量库...")

    client = chromadb.PersistentClient(path=str(DB_PATH))
    print("DB PATH:", DB_PATH.resolve())

    collection = client.get_collection(name=COLLECTION_NAME)

    while True:

        query = input("\n请输入查询（q退出）：")

        if query == "q":
            break

        query_embedding = model.encode([query])

        results = collection.query(
            query_embeddings=query_embedding.tolist(),
            n_results=3
        )

        print("\n===== 查询结果 =====\n")

        docs = results["documents"][0]
        ids = results["ids"][0]

        for i in range(len(docs)):

            print(ids[i])
            print(docs[i])
            print()


if __name__ == "__main__":
    main()