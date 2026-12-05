import os
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "change-this-development-secret")
    DATABASE = str(Path(__file__).parent / "database" / "resume_builder.db")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
