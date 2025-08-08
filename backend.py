from fastapi import FastAPI
from pydantic import Prophet
import pandas as pd
import json
from transformers import pipeline

client=MongoClient("mongodb://localhost:27017")
database=client["supply_chain_db"]
collection=database["sales_data"]

app=FastAPI()

@app.get("forecast/{product_id}")
def forecasting(product_id:str):
    data=list(collection.find({"product_id":product_id}))
    if not data:
        return{"error":"Product ID Not found"}
    
    