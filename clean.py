from decimal import Decimal

def clean_amount(amount):
    amount = amount.strip()
    amount = amount.replace("$", "")
    amount = amount.replace(",", "")
    if not (amount):
        return None
    return Decimal(amount)

def clean_organization_name(name):
    eng_french_name = name.split("|")
    english_name = eng_french_name[0].strip()

    # Checking if it contains more than one name
    if len(eng_french_name) > 1:
        french_name = eng_french_name[1].strip()
    else:
        french_name = None

    # If I want to return both English and French name
    # return english_name, french_name

    # For now only returning the English name
    return english_name

def clean_vendor_name(name):
    name = name.upper()
    name = name.replace(",", " ")
    name = name.replace(".", "")
    name = name.split()
    name = " ".join(name)
    return name

if __name__ == "__main__":
    print(clean_amount("38900.25")) # return 38900.25
    print(clean_amount("  60000 ")) # return 60000
    print(clean_amount("")) # only retun 
    print(clean_amount("$1,500.00")) # retun 1500.00

    print(clean_organization_name("Parks Canada | Parcs Canada"))
    print(clean_organization_name("Parks Canada"))

    print(clean_vendor_name("Simzer  Design, Inc."))
    print(clean_vendor_name("  csa group  "))
    print(clean_vendor_name("Boardroom Metrics,Inc"))
    print(clean_vendor_name("I.B.M. Canada, Ltd."))
    print(clean_vendor_name(""))