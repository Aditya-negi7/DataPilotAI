from rapidfuzz import fuzz


def calculate_similarity(name1, name2):
    return fuzz.ratio(name1, name2)


def find_duplicate_candidates(df, threshold=85):

    duplicate_candidates = []

    for i in range(len(df)):
        for j in range(i + 1, len(df)):

            supplier1 = df.loc[i, "supplier_name"]
            supplier2 = df.loc[j, "supplier_name"]

            score = calculate_similarity(supplier1, supplier2)

            if score >= threshold:

                duplicate_candidates.append({
                    "supplier1_id": df.loc[i, "supplier_id"],
                    "supplier2_id": df.loc[j, "supplier_id"],
                    "supplier1_name": supplier1,
                    "supplier2_name": supplier2,
                    "similarity": score
})

    return duplicate_candidates