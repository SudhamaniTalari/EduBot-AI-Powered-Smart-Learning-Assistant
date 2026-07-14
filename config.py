from dotenv import load_dotenv
import os

# Correct absolute path (includes OneDrive)
load_dotenv(r"C:\Users\dears\OneDrive\Documents\MINIPROJECT_CODE\edubot\.env")

DATABASE_URL = os.getenv("DATABASE_URL")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
SECRET_KEY = os.getenv("SECRET_KEY")

print("DATABASE_URL:", DATABASE_URL)
print("OPENAI_API_KEY:", OPENAI_API_KEY)
print("SECRET_KEY:", SECRET_KEY)
