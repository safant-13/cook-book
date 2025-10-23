import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Google Gemini API Key (you'll need to set this in your .env file)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Database settings
CHROMA_PERSIST_DIRECTORY = "./chroma_db"

# App settings
APP_NAME = "CookBook RAG"
APP_VERSION = "1.0.0"
DEBUG = True
