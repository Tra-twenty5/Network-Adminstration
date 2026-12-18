from bson import ObjectId
from pymongo import MongoClient
import pymongo

PROTOCOL = "mongodb"
USERNAME = "admin"
PASSWORD = "adminadmin"
HOST = "mongodb"
PORT = 27017
DATABASE = "database"

client = MongoClient(f"{PROTOCOL}://{USERNAME}:{PASSWORD}@{HOST}:{PORT}")
db = client[DATABASE]

def create_collection(name: str):
     collections = db.list_collection_names()
     if name not in collections:
         db.create_collection(name)

def create_user(username: str, password: str):
    db["user"].insert_one({
        "username": username,
        "password": password
        })
    print("created")

def read_user():
    result = []
    for doc in db["user"].find():
        result.append(doc)
        print("read")
        return result


def delete_user(id):
    db["user"].delete_one({
        "_id": ObjectId(id),
        })
    print("deleted")


def update_user(id, username, password):
    db["user"].update_one({
        "_id": ObjectId(id),
        }, {
            "$set": {
                "username": username,
                "password": password
                }
            })
    print("updated")


if __name__ == "__main__":
    #create_collection("user")
    #create_user("mengly", "mengly123")
    #read_user()
    #delete_user("6b2100c3b5c77971e0babc0b")
    #update_user("6b2100a6974b2513135f1a97", "OEB MENGLY", "0976792272")
    print(db.list_collection_names())
