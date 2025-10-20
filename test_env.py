from dotenv import load_dotenv
import os

load_dotenv()
print("AIML_API_KEY:", os.getenv("AIML_API_KEY"))
