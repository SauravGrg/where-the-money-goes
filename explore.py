import csv

with open("data/contracts.csv", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    
    count = 0
    big = 0
    empty = 0
    for row in reader:
        # print(row["vendor_name"], "|", row["contract_value"], "|", row["contract_date"], "|", row["owner_org_title"])
        count = count + 1

        # print(row["contract_value"])

        if not row["contract_value"]:
            empty = empty + 1
            continue

        try:
            if float(row["contract_value"]) > 1000000:
                big = big + 1
        except ValueError as e:
            print("Invalid value ", row["contract_value"])
            print("Reason: ", e)

        # if count == 20:
        #     break

print("Total rows: ", count)
print("Contracts greater than $1 million: ", big)
print("Contracts that are empty: ", empty)