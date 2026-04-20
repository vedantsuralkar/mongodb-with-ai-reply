from pymongo import MongoClient

def get_collection():
    client = MongoClient("localhost", 27017)
    db = client["doubt_23july24"]
    return db["Students"]