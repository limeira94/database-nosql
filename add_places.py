from pymongo import MongoClient


client = MongoClient('mongodb://localhost:27017/')
db = client.place_finder
places_collection = db.places

places_collection.create_index([("location", "2dsphere")])
print("Geospatial index is ready.")

places_to_insert = [
    {
        "name": "Lages Cathedral",
        "category": "Historic Site",
        "location": { "type": "Point", "coordinates": [-50.3255, -27.8163] }
    },
    {
        "name": "Nox Coffee",
        "category": "Cafe",
        "location": { "type": "Point", "coordinates": [-50.3320, -27.8175] }
    },
    {
        "name": "Jonas Ramos Park",
        "category": "Park",
        "location": { "type": "Point", "coordinates": [-50.3227, -27.8155] }
    }
]

try:
    result = places_collection.insert_many(places_to_insert)
    
    print(f"Inserted place IDs: {result.inserted_ids}")
    db.client.close()
except Exception as e:
    raise Exception("Unable to insert places due to the following error: ", e)


