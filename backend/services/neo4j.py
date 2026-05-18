from neo4j import AsyncGraphDatabase
from core.config import settings

driver = AsyncGraphDatabase.driver(
    settings.NEO4J_URL,
    auth=(settings.NEO4J_USER, settings.NEO4J_PASSWORD)
)

async def store_graph(concepts, relationships):
    async with driver.session() as session:
        
        for concept in concepts:
            await session.run(
                "MERGE (n:Concept {name: $name})",
                name=concept
            )
        
        for rel in relationships:
            await session.run(
                """
                MERGE (a:Concept {name: $from_node})
                MERGE (b:Concept {name: $to_node})
                MERGE (a)-[:RELATES {type: $relation}]->(b)
                """,
                from_node=rel["from"],
                to_node=rel["to"],
                relation=rel["relation"]
            )
            
            


async def get_related_concepts(concepts: list):
    graph_context = []
    async with driver.session() as session:
        for concept in concepts:
            result = await session.run(
                """
                MATCH (a:Concept {name: $name})-[r]->(b)
                RETURN a.name, r.type, b.name
                """,
                name=concept
            )
            records = await result.data()
            for record in records:
                graph_context.append(
                    f"{record['a.name']} --[{record['r.type']}]--> {record['b.name']}"
                )
    return graph_context       