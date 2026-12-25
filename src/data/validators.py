import re
import pandas as pd

def validate_supplier_id(supplier_id):
    pattern = r"^SUP\d{3}$"

    if re.match(pattern,supplier_id):
        return True
    return False

def validate_email(email):
    if pd.isna(email):
        return False

    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    if re.match(pattern, email):
        return True
    return False

def validate_country(country):
    if pd.isna(country):
        return False
    country = country.strip().title()
    allowed_countries = ["India", "USA", "UK"]
    if country in allowed_countries:
        return True
    return False


def validate_status(status):
    if pd.isna(status):
        return False
    allowed_status = ["Active","Inactive"]
    if status in allowed_status:
        return True
    return False

def validate_dataset(df):
    supplier_validation = df["supplier_id"].apply(validate_supplier_id)
    email_validation = df["email"].apply(validate_email)
    country_validation = df["country"].apply(validate_country)
    status_validation = df["status"].apply(validate_status)

    return {
    "Supplier ID": supplier_validation,
    "Email": email_validation,
    "Country": country_validation,
    "Status": status_validation
}