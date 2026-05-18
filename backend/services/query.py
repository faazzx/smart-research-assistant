from groq import AsyncGroq
from core.config import settings
from services.neo4j import get_related_concepts

client = AsyncGroq(api_key=settings.GROQ_API_KEY)

async def answer_question(question: str, context_chunks: list):
    # extract simple keywords from question as concept names
    words = [w.strip("?.,") for w in question.split() if len(w) > 3]
    
    # get graph relationships for those words
    graph_context = await get_related_concepts(words)
    
    # combine both contexts
    vector_context = "\n\n".join(context_chunks)
    graph_context_str = "\n".join(graph_context) if graph_context else "No graph relationships found."
    
    response = await client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": """You are a research assistant.
Answer the question using the provided context.
You have two types of context:
1. Vector context: relevant text chunks
2. Graph context: knowledge graph relationships between concepts
Use both to give a comprehensive answer.
If the answer is not in the context, say 'I don't have enough information.'"""},
            {"role": "user", "content": f"""Vector Context:
{vector_context}

Graph Context (relationships):
{graph_context_str}

Question: {question}"""}
        ]
    )
    
    return response.choices[0].message.content