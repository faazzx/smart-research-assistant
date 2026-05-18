from sentence_transformers import SentenceTransformer
from qdrant_client import AsyncQdrantClient
from core.config import settings
from qdrant_client.models import Distance , VectorParams, PointStruct



model = SentenceTransformer("all-MiniLM-L6-v2")  # for embeddings
client = AsyncQdrantClient(url=settings.QDRANT_URL)  # for storing


def chunk_text(text : str , chunk_size:int , overlap:int):
    chunks=[]
    start=0
    while start < len(text):
        end= start + chunk_size
        chunks.append(text[start:end])
        start= end - overlap
    
    return chunks    
    
   



async def store_embeddings(text : str, filename: str = "default"):    
    
   chunks = chunk_text(text, 500, 50)
   vectors = model.encode(chunks)
   await client.recreate_collection(
    collection_name="research",
    vectors_config=VectorParams(size=384, distance=Distance.COSINE)
) 
   
   for i , chunk in enumerate(chunks):
     await client.upsert(
     collection_name="research",
     points=[
        PointStruct(id=i, vector=vectors[i].tolist(), payload={"text": chunk})
    ]
)
     
async def search_embeddings(question: str):
    question_vector = model.encode(question).tolist()
    
    results = await client.query_points(
        collection_name="research",
        query=question_vector,
        limit=3
    )
    print(type(results))
    print(dir(results)) 
    
    return [hit.payload["text"] for hit in results.points]     