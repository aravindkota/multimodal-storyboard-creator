import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

# Get the Google API key from the environment
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# You can add other configurations here as the project grows