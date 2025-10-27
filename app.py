from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Access variables
db_url = os.getenv("DATABASE_URL")
api_key = os.getenv("API_KEY")
debug_mode = os.getenv("DEBUG")

print("Database URL:", db_url)
print("API Key:", api_key)
print("Debug Mode:", debug_mode)

