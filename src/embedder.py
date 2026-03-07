import json
import chromadb
from sentence_transformers import SentenceTransformer
from tqdm import tqdm

# ==============================
# 配置
# ==============================

CHUNK_FILE = "data/ccar25_chunks.json"
DB_PATH = "chroma_db"
COLLECTION_NAME = "ccar25"

EMBED_MODEL = "BAAI/bge-small-zh-v1.5"


# ==============================
# 加载chunk数据
# ==============================

def load_chunks(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    print(f"读取chunk数量: {len(data)}")
    return data


# ==============================
# 初始化 embedding 模型
# ==============================

def load_model():
    print("加载Embedding模型...")
    model = SentenceTransformer(EMBED_MODEL)
    return model


# ==============================
# 初始化 Chroma
# ==============================

def init_chroma():

    client = chromadb.Client(
        chromadb.config.Settings(
            persist_directory=DB_PATH
        )
    )

    collection = client.get_or_create_collection(
        name=COLLECTION_NAME
    )

    return client, collection


# ==============================
# 写入向量库
# ==============================

def build_vector_db(chunks, model, collection):

    documents = []
    metadatas = []
    ids = []

    for i, chunk in enumerate(chunks):

        documents.append(chunk["text"])
        
        ids.append(f"{chunk['id']}_{i}")

    print("生成向量...")

    embeddings = model.encode(
        documents,
        show_progress_bar=True
    )

    print("写入Chroma数据库...")

    collection.add(
        documents=documents,
        embeddings=embeddings.tolist(),
        # metadatas=metadatas,
        ids=ids
    )


# ==============================
# 简单测试
# ==============================

def test_query(model, collection):

    query = "双发飞机起飞爬升梯度是多少"

    print("测试提问：{}".format(query))

    query_embedding = model.encode([query])

    results = collection.query(
        query_embeddings=query_embedding.tolist(),
        n_results=3
    )

    print("\n===== 查询结果 =====\n")

    for i, doc in enumerate(results["documents"][0]):
        print(f"Result {i+1}")
        print(doc[:300])
        print()


# ==============================
# main
# ==============================

def main():

    chunks = load_chunks(CHUNK_FILE)

    model = load_model()

    client, collection = init_chroma()

    build_vector_db(chunks, model, collection)

    print("\n向量库构建完成")

    test_query(model, collection)


if __name__ == "__main__":
    main()