from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017/')
db = client.place_finder
places_collection = db.places

center_point = {
    "type": "Point",
    "coordinates": [-50.3263, -27.8160]
}

query = {
    "location": {
        "$near":{
            "$geometry": center_point,
            "$maxDistance": 10
        }
    }
}

print("Places within 1 km of the center point:")
nearby_places = places_collection.find(query)

print("Found theses places nearby:")
count = 0
for place in nearby_places:
    print(f"- {place['name']} ({place['category']})")
    count += 1

if count == 0:
    print("No places found within the specified distance.")