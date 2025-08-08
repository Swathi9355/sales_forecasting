from pymongo import MongoClient
import pandas as pd

client=MongoClient("mongodb://localhost:27017")
database=client["supply_chain_db"]
collection=database["sales_data"]

df=pd.read_csv("C:\\Users\\LENOVO\\Downloads\\sales-forecasing\\supply_chain_data_updated.csv")