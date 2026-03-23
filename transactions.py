import json

FILE ="data.json"

def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []
    
def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_transaction(amount, category, t_type):
    data = load_data()
    transaction = {
        "amount": amount,
        "category": category,
        "type": t_type
    }
    data.append(transaction)
    save_data(data)

def view_transactions():
    data = load_data()
    for t in data:
        print(t)