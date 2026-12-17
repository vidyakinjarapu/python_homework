from datetime import datetime


raw = [
    {"txn_id": "T1", "customer": "asha",  "amount": "45.00",   "date": "2026-11-01", "status": "settled"},
    {"txn_id": "T2", "customer": "Asha",  "amount": "$120.50", "date": "11/03/2026", "status": "SETTLED"},
    {"txn_id": "",   "customer": "ben",   "amount": "60",      "date": "2026-11-03", "status": "settled"},
    {"txn_id": "T3", "customer": "Ben ",  "amount": "80",      "date": "2026-11-05", "status": "Settled"},
    {"txn_id": "T4", "customer": "carla", "amount": "abc",     "date": "2026-11-10", "status": "settled"},
    {"txn_id": "T5", "customer": "Carla", "amount": "200",     "date": "12/01/2026", "status": "pending"},
]


def to_iso(date_str):
    if "/" in date_str:
        d = datetime.strptime(date_str, "%m/%d/%Y")
    else:
        d = datetime.strptime(date_str, "%Y-%m-%d")
    return d.strftime("%Y-%m-%d")

def clean_records(records):
    clean = []
    rejected = []

    for row in raw:
        if row['txn_id'] == "":
            rejected.append({**row, "error": "missing txn_id"})
            continue
        if row['amount']:
            try: 
                row['amount'] = float(row['amount'].replace('$', ""))
            except ValueError:
                rejected.append({**row, "error": "invalid amount"})
                continue

        # if row['customer']:
        #     row['customer'] = row['customer'].title()
        # if row['date']:
        #     row['date'] = datetime.strptime("%m/%d/%Y").strftime("%Y-%m-%d")
        # if row['status']:
        #     row['status'] = row['status'].upper()
        # clean.append(row)

        # Better way 
        clean.append({
            "txn_id" : row["txn_id"],
            "customer" : row["customer"].strip().title(),
            "amount" : row["amount"],
            "date" : to_iso(row["date"]),
            "status" : row["status"].upper()
        })

    return clean, rejected


clean, rejected = clean_records(raw)
# print('rejected:', rejected)
# print('cleaned:', clean)



records = [
    {"txn_id": "T1", "customer": "Asha",  "amount": 45.0,  "date": "2026-11-01", "status": "SETTLED"},
    {"txn_id": "T2", "customer": "Asha",  "amount": 120.5, "date": "2026-11-03", "status": "SETTLED"},
    {"txn_id": "T3", "customer": "Ben",   "amount": 80.0,  "date": "2026-11-05", "status": "SETTLED"},
    {"txn_id": "T5", "customer": "Carla", "amount": 200.0, "date": "2026-12-01", "status": "PENDING"},
    {"txn_id": "T6", "customer": "Asha",  "amount": 30.0,  "date": "2026-12-02", "status": "SETTLED"},
    {"txn_id": "T7", "customer": "Ben",   "amount": 45.0,  "date": "2026-12-05", "status": "SETTLED"},
    {"txn_id": "T8", "customer": "Ben",   "amount": 25.5,  "date": "2026-12-09", "status": "SETTLED"},
    {"txn_id": "T9", "customer": "Carla", "amount": 60.0,  "date": "2026-11-20", "status": "SETTLED"},
]

'''
[
    {"customer": "Asha",  "month": "2026-11", "total": 165.5, "txn_count": 2},
    {"customer": "Asha",  "month": "2026-12", "total": 30.0,  "txn_count": 1},
    {"customer": "Ben",   "month": "2026-11", "total": 80.0,  "txn_count": 1},
    {"customer": "Ben",   "month": "2026-12", "total": 70.5,  "txn_count": 2},
    {"customer": "Carla", "month": "2026-11", "total": 60.0,  "txn_count": 1},
]
'''

def monthly_spend(records):
    groups = {}

    for record in records:
        if record["status"] != "SETTLED":
            continue

        month = record['date'][:7]
        key = (record["customer"], month)

        if key not in groups:
            groups[key] = {
                "customer" : record["customer"],
                "month" : month,
                "total" : 0.0,
                "txn_count" : 1 
            }
        groups[key]['total'] += record['amount']
        groups[key]["txn_count"] += 1

    return [groups[key] for key in sorted(groups)]

print(monthly_spend(records))

