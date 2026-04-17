skills:
  - name: classify_complaint
    description: Analyzes a single citizen complaint description to determine its category, priority, reason, and review flag.
    input: A single string representing the complaint description.
    output: A dictionary containing exactly four keys: category, priority, reason, and flag.
    error_handling: If the description is ambiguous, missing, or cannot be categorized confidently, set the flag to NEEDS_REVIEW and return safe fallback values (e.g., category: Other).

  - name: batch_classify
    description: Reads an input CSV of complaints, applies classify_complaint to each row, and writes the results to an output CSV.
    input: File path string pointing to the input CSV file.
    output: File path string pointing to the generated output CSV file.
    error_handling: If the input file is missing or unreadable, halt execution with an error. If an individual row is malformed, log an error and output empty fields with the flag set to NEEDS_REVIEW for that row.
