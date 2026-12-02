import json
def check_amount(amount):
    if amount>50000:
        return "Very high value - needs director approval"
    elif amount>10000:
        return "High value - needs review"
    else:
        return "Normal - auto approve"
try:
    total=0
    invalidamount=0
    invoicesFile=open("invoices.json")
    invoices=json.load(invoicesFile)
    for i in invoices:
        try:
            amount=float(i['amount'])
            i['status']=check_amount(amount)
            total+=amount
        except(ValueError,TypeError,KeyError):
            i['status'] = "Invalid amount"
            invalidamount+=1
    invoicesOutFile=open("invoices_out.json","w")
    invoicesOutFile.write(json.dumps(invoices,indent=2))
    invoicesFile.close()
    invoicesOutFile.close()
    print(f"Total Amount {total}")
    print(f"Invalid Amount {invalidamount}")
except FileNotFoundError:
    print(f"Invalid file is specified")
except json.JSONDecodeError:
    print(f"Given file has invalid JSON value")
    
