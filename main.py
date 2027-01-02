# from pathlib import Path

# from src.data.data_loader import load_csv
# from src.data.cleaner import clean_dataset
# from src.data.validators import validate_dataset
# from src.utils.report import print_validation_report
# from src.data.duplicate_detector import find_duplicate_candidates

# from src.ai.prompts import build_duplicate_prompt
# from src.ai.llm import analyze_duplicate

# # Define project directories
# BASE_DIR = Path(__file__).resolve().parent

# INPUT_FILE = BASE_DIR / "data" / "suppliers.csv"


# def main():

#     print("\n========== DataPilot AI ==========")
#     print("       Supplier Data Analysis")
#     print("==================================\n")

#     # Step 1: Load CSV
#     df = load_csv(INPUT_FILE)

#     if df is None:
#         return

#     # Step 2: Clean Dataset
#     cleaned_df = clean_dataset(df)

#     # Step 3: Validate Dataset
#     validation_results = validate_dataset(cleaned_df)

#     # Step 4: Generate Validation Report
#     print_validation_report(cleaned_df, validation_results)
#     print("\n--- Duplicate Candidates ---")

#     # Step 5: Generate Duplicate Detector Report
#     duplicates = find_duplicate_candidates(cleaned_df)

#     print("\n--- Duplicate Candidates ---")

#     if not duplicates:
#         print("No duplicate candidates found.")

#     for duplicate in duplicates:
#         print("----------------------------------")
#         print(f"Supplier 1 : {duplicate['supplier1_id']} - {duplicate['supplier1_name']}")
#         print(f"Supplier 2 : {duplicate['supplier2_id']} - {duplicate['supplier2_name']}")
#         print(f"Similarity : {duplicate['similarity']:.2f}%")

#     print("\n========== Analysis Completed ==========")

#     prompt = build_duplicate_prompt(
#     "ABC Technologies",
#     "ABC Technology",
#     86.67
# )

#     response = analyze_duplicate(prompt)
#     print(response["duplicate"])
#     print(response["confidence"])
#     print(response["reason"])

# if __name__ == "__main__":
#     main()


# from src.ai.rag import answer_question


# def main():

#     query = "Which suppliers are from India?"

#     answer = answer_question(query)

#     print("\n===== AI Response =====\n")
#     print(answer)


# if __name__ == "__main__":
#     main()


from src.agent.graph import graph

initial_state = {
    "question": "Compare ABC Technologies and ABC Technology",
    "context": "",
    "answer": "",
    "intent": "",
}

result = graph.invoke(initial_state)

print("\n===== FINAL ANSWER =====\n")
print(result["answer"])