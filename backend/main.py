from fastapi import FastAPI
from pydantic import BaseModel
from pymongo import MongoClient
import os
import datetime

app = FastAPI()

# 1. Connect to MongoDB
# We use 'os.getenv' to grab the secret URL we put in docker-compose.yml
# If it can't find it, it falls back to localhost (useful for testing without Docker)
mongo_url = os.getenv("MONGO_URL", "mongodb://localhost:27017/")
client = MongoClient(mongo_url)

# Create/Select the database and collection
db = client.logs_database
logs_collection = db.logs

# 2. Define the "Shape" of a Log
# This ensures that whoever sends a log MUST send these 3 fields.
class LogItem(BaseModel):
    service_name: str
    level: str         # e.g., INFO, ERROR, WARNING
    message: str
    timestamp: str = str(datetime.datetime.now()) # Auto-fill time if not provided

# 3. Create the Endpoint to RECEIVE logs (POST)
@app.post("/logs/")
def create_log(log: LogItem):
    # Convert the log object to a dictionary
    log_dict = log.dict()
    # Insert into database
    result = logs_collection.insert_one(log_dict)
    return {"status": "Log received", "id": str(result.inserted_id)}

# 4. Create the Endpoint to READ logs (GET)
@app.get("/logs/")
def get_logs():
    # Fetch the last 100 logs, sorted by newest first
    # {"_id": 0} means "don't send back the confusing database ID"
    logs = list(logs_collection.find({}, {"_id": 0}).sort("_id", -1).limit(100))
    return logs
