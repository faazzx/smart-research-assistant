from pydantic_settings import BaseSettings , SettingsConfigDict
class Settings(BaseSettings):
    GROQ_API_KEY:str
    NEO4J_URL:str
    NEO4J_USER:str
    NEO4J_PASSWORD:str
    QDRANT_URL:str
    
    model_config=SettingsConfigDict(env_file=".env")
    
    
settings=Settings()    