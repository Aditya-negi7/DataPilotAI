def print_validation_report(df, validation_results):

    print("\n========== VALIDATION REPORT ==========\n")

    for field, result in validation_results.items():

        valid = result.sum()
        invalid = len(df) - valid

        print(f"{field:<15}: {valid} Valid | {invalid} Invalid")

    print("\n======================================")