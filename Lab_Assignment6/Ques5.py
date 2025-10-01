from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["cryptoDB"]
col = db["cryptos"]

# Dummy crypto data
cryptos = [
    {"name": "Bitcoin", "symbol": "BTC", "price": 60000},
    {"name": "Ethereum", "symbol": "ETH", "price": 4000},
    {"name": "Cardano", "symbol": "ADA", "price": 2.3},
    {"name": "Solana", "symbol": "SOL", "price": 150},
]

col.insert_many(cryptos)

# Query crypto with highest price
max_price_doc = col.find_one(sort=[("price", -1)])
print("Crypto with highest price:")
print(max_price_doc)
