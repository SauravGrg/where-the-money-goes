import csv
from clean import clean_amount, clean_organization_name, clean_vendor_name

with open("data/contracts.csv", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    count = 0

    for row in reader:
        count = count + 1

        vendor = clean_vendor_name(row["vendor_name"])
        amount = clean_amount(row["contract_value"])
        organization = clean_organization_name(row["owner_org_title"])

        print("Vendor name: ", vendor, "Amount: ", amount, "Organization:", organization)

        if count == 20:
            break
            