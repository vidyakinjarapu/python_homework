records = [
    {"txn_id": "T1", "customer": "Asha",  "amount": 45.0,  "date": "2026-11-01", "status": "SETTLED"},
    {"txn_id": "T2", "customer": "Asha",  "amount": 120.5, "date": "2026-11-03", "status": "SETTLED"},
    {"txn_id": "T3", "customer": "Ben",   "amount": 80.0,  "date": "2026-11-05", "status": "SETTLED"},
    {"txn_id": "T2", "customer": "Asha",  "amount": 120.5, "date": "2026-11-03", "status": "SETTLED"},
    {"txn_id": "T5", "customer": "Carla", "amount": 200.0, "date": "2026-12-01", "status": "PENDING"},
    {"txn_id": "T3", "customer": "Ben",   "amount": 80.0,  "date": "2026-11-05", "status": "SETTLED"},
]

def dedupe(raw_data):
    unique = []
    duplicates = []
    seen = set()
    for row in raw_data:
        if row["txn_id"] in seen:
            duplicates.append(row)
        else:
            unique.append(row)
            seen.add(row["txn_id"])
    return unique, duplicates

unique, duplicates = dedupe(records)
print("unique: \n", unique)
print("duplicates: \n", duplicates)