from decimal import Decimal

def clean_amount(text):
    text = text.strip()
    text = text.replace("$", "")
    text = text.replace(",", "")
    if not (text):
        return None
    return Decimal(text)

print(clean_amount("38900.25")) # return 38900.25
print(clean_amount("  60000 ")) # return 60000
print(clean_amount("")) # only retun 
print(clean_amount("$1,500.00")) # retun 1500.00