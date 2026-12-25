
def clean_whitespace(df):
    cleaned_df = df.copy()
    string_columns = cleaned_df.select_dtypes(include="object").columns

    for column in string_columns:
        cleaned_df[column] = cleaned_df[column].str.strip()
    return cleaned_df

def standardize_text(df):
    df["country"] = df["country"].str.title()
    df["status"] = df["status"].str.title()
    return df


def fill_missing_values(df):
    df["country"] = df["country"].fillna("Unknown")
    df["status"] = df["status"].fillna("Unknown")
    return df

def clean_dataset(df):
    cleaned_df = clean_whitespace(df)
    cleaned_df = standardize_text(cleaned_df)
    cleaned_df = fill_missing_values(cleaned_df)
    return cleaned_df