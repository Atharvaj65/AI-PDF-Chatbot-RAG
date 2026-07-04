import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Get Google API Key
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")