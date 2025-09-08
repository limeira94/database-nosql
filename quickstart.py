from pymongo import MongoClient

uri = "mongodb+srv://user:password@cluster0.qwybrxa.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
client = MongoClient(uri)

try:
    database = client.get_database("sample_mflix")
    collection = database.get_collection("movies")
    
    query = {"title": "Back to the Future"}
    movie = collection.find_one(query)
    
    print(movie)
    
    client.close()
    
except Exception as e:
    raise Exception("Unable to find the document due to the following error: ", e)