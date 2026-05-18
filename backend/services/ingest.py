from groq import AsyncGroq
import json

from core.config import settings
client= AsyncGroq(api_key=settings.GROQ_API_KEY)

async def extract_concepts(text: str):
    response = await client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": """You are a knowledge extraction assistant.
Extract key concepts and relationships from the given text.
Respond ONLY in this JSON format, no explanation:
{
  "concepts": ["concept1", "concept2"],
  "relationships": [
    {"from": "concept1", "relation": "relatesTo", "to": "concept2"}
  ]
}"""},
            {"role": "user", "content": text}
        ]
    )
    result = json.loads(response.choices[0].message.content)
    
    return result