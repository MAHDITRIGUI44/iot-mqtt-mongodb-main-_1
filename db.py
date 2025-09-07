from pymongo import MongoClient
from config import MONGO_URI

client = MongoClient(MONGO_URI)
db = client["solar_project"]
collection = db["sensor_data"]

def save_sensor_data(data):
    collection.insert_one(data)
