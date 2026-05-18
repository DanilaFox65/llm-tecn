from pymilvus import connections, Collection
from core.settings import MILVUS_HOST, MILVUS_PORT, MILVUS_COLLECTION
import numpy as np

connections.connect(alias="default", host=MILVUS_HOST, port=MILVUS_PORT)
collection = Collection(MILVUS_COLLECTION)

def search_vectors(vector: list, top_k: int = 5):
    vector = np.array(vector, dtype=np.float32).tolist()
    results = collection.search(
        data=[vector],
        anns_field="embedding",
        param={"metric_type": "IP", "params": {"nprobe": 10}},
        limit=top_k
    )
    return [{"id": hit.id, "score": hit.distance} for hit in results[0]]
