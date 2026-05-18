from fastapi import APIRouter, UploadFile, File, HTTPException
from schemas.ingest import IngestText
import io
import pypdf
from services.ingest import extract_concepts
from services.neo4j import store_graph
from services.qdrant import store_embeddings

router = APIRouter()

@router.post("/ingest/text")
async def ingest_text(request: IngestText):
    result = await extract_concepts(request.text)
    await store_graph(result["concepts"], result["relationships"])
    await store_embeddings(request.text)
    return {"message": result}

@router.post("/ingest/file")
async def ingest_file(file: UploadFile = File(...)):
    content = await file.read()

    if file.filename.endswith(".txt"):
        text = content.decode("utf-8")

    elif file.filename.endswith(".pdf"):
        pdf_file = io.BytesIO(content)
        reader = pypdf.PdfReader(pdf_file)
        text = ""
        for page in reader.pages:
            text += page.extract_text()

    else:
        raise HTTPException(status_code=400, detail="Only .txt and .pdf files are supported")

    result = await extract_concepts(text)
    await store_graph(result["concepts"], result["relationships"])
    await store_embeddings(text)
    return {"extracted_text": result}