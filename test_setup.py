from dotenv import load_dotenv
import os
load_dotenv()
print("News API key loaded:",bool(os.getenv('NEWS_API_KEY')))
print("Groq API key loaded:",bool(os.getenv('GROQ_API_KEY')))
