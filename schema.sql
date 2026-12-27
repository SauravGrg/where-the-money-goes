DROP TABLE IF EXISTS contracts;

CREATE TABLE contracts (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    reference_number TEXT,
    procurement_id TEXT,
    vendor_name TEXT,
    vendor_name_clean TEXT,
    organization TEXT,
    contract_date DATE,
    contract_value NUMERIC
);