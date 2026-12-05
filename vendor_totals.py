import json
def load_invoices(filename):
    try:
        with open(filename) as file:
            fileJsonData=json.load(file)
            file.close()
            return fileJsonData
    except FileNotFoundError:
        print(f"File {filename} not found")
    except json.JSONDecodeError:
        print(f"File {filename} has invalid JSON")
    return []
totals={}
counts={}
grand_total=0
bad_count=0
fileInput="invoices_big.json"
invoice_data=load_invoices(fileInput)
for invoice in invoice_data:
    try:
        vendor=invoice['vendor']
        amount=float(invoice['amount'])
        totals[vendor]=totals.get(vendor,0)+amount
        counts[vendor]=counts.get(vendor,0)+1
    except(KeyError,ValueError,TypeError):
        bad_count=bad_count+1
sorted_totals=dict(sorted(totals.items(), key=lambda item: item[1], reverse=True))
print(f"Vendor - Total - Invoices")
print(f"_________________________")
print("")
for k,v in sorted_totals.items():
    grand_total=grand_total+float(v)
    print(f"{k} - {v} - {counts[k]}")
print(f"_________________________")
print("")
print(f"Grand Total: {grand_total}  , Bad Count: {bad_count}")
