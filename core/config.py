from pymongo import MongoClient
from urllib.parse import quote_plus

# JWT Configuration
SECRET_KEY = "1c9a8d9e6f7b4c6d8e3f2a4b5c7d9e6f1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

# MongoDB
username = "nitish4799"
password = quote_plus("FAST@api719")
uri = f"mongodb+srv://{username}:{password}@learnfastapi.eozxqgz.mongodb.net"

client = MongoClient(uri)
db = client["vibeme"]
users_collection = db["users"]