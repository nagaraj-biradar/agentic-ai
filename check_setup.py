import os
from re import split
import sys
import groq
from dotenv import load_dotenv

load_dotenv()

print("Python:" ,sys.version.split()[0])
print("groq package:", groq.__version__)

if os.getenv("GROQ_API_KEY"):
    print("GROQ_API_KEY: found")
else:
    print("GROQ_API_KEY: missing, add it to your .env file")

print("Setup done, let's build agents from the very basics")