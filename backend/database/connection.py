from pymongo import MongoClient
import os
from dotenv import load_dotenv


load_dotenv()
MONGO_URI = os.getenv('MONGO_URI') or 'mongodb://localhost:27017'
client = MongoClient(MONGO_URI)


db = client['ai_english_tutor']


# Example collection handles
users_col = db['users']
sessions_col = db['sessions']
lessons_col = db['lessons']