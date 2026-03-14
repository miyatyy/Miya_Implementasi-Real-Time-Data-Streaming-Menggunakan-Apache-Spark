import json
import time
import random
import os
from datetime import datetime
from faker import Faker

fake = Faker()

OUTPUT_FOLDER = "stream_data"

products = [
    "Laptop",
    "Smartphone",
    "Headphones",
    "Keyboard",
    "Mouse",
    "Monitor"
]

cities = [
    "Jakarta",
    "Bandung",
    "Surabaya",
    "Medan",
    "Yogyakarta"
]

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

counter = 1

while True:

    transaction = {
        "transaction_id": counter,
        "timestamp": datetime.now().isoformat(),
        "product": random.choice(products),
        "city": random.choice(cities),
        "quantity": random.randint(1,5),
        "price": random.randint(100,1000)
    }

    filename = f"{OUTPUT_FOLDER}/transaction_{counter}.json"

    with open(filename,"w") as f:
        json.dump(transaction,f)

    print("Generated:", filename, transaction)

    counter += 1

    time.sleep(3)