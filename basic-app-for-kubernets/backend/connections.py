#mongodb
from pymongo import MongoClient

client = MongoClient("mongodb://mongo-deployment:80/")
db = client["mydatabase"]
collection = db["mycollection"]