# pip install python-dotenv

from dotenv import load_dotenv
import os

load_dotenv()

name=os.getenv('NAME')
print("Name is:",name)