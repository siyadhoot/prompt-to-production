"""
UC-0A — Complaint Classifier
Starter file. Build this using the RICE → agents.md → skills.md → CRAFT workflow.
"""
import argparse
import csv

def classify_complaint(row: dict) -> dict:
    """
    Analyzes a single citizen complaint to determine its category, priority, reason, and review flag.
    Returns: dict with keys: complaint_id, category, priority, reason, flag
    """
    description = row.get("description", "").lower()
    complaint_id = row.get("complaint_id", "")
    
    # Priority Enforcement
    urgent_keywords = ["injury", "child", "school", "hospital", "ambulance", "fire", "hazard", "fell", "collapse"]
    priority = "Standard"
    reason_words = []
    
    for kw in urgent_keywords:
        if kw in description:
            priority = "Urgent"
            reason_words.append(kw)
            
    # Category Enforcement
    category_mapping = {
        "pothole": "Pothole",
        "flood": "Flooding",
        "streetlight": "Streetlight",
        "light": "Streetlight",
        "garbage": "Waste",
        "waste": "Waste",
        "dead animal": "Waste",
        "noise": "Noise",
        "music": "Noise",
        "crack": "Road Damage",
        "surface": "Road Damage",
        "heritage": "Heritage Damage",
        "heat": "Heat Hazard",
        "drain": "Drain Blockage",
        "blocked": "Drain Blockage"
    }
    
    found_categories = set()
    for kw, cat in category_mapping.items():
        if kw in description:
            found_categories.add(cat)
            if kw not in reason_words:
                reason_words.append(kw)
                
    flag = ""
    if len(found_categories) == 1:
        category = list(found_categories)[0]
    else:
        # Ambiguous or no clear category
        category = "Other"
        flag = "NEEDS_REVIEW"
        
    # Reason Enforcement
    if reason_words:
        reason = f"The description contains specific keywords such as '{', '.join(reason_words)}'."
    else:
        reason = "The description lacked clear keywords for classification."
        
    return {
        "complaint_id": complaint_id,
        "category": category,
        "priority": priority,
        "reason": reason,
        "flag": flag
    }


def batch_classify(input_path: str, output_path: str):
    """
    Read input CSV, classify each row, write results CSV.
    """
    try:
        with open(input_path, mode="r", encoding="utf-8") as infile:
            reader = csv.DictReader(infile)
            results = []
            
            for row_num, row in enumerate(reader, start=1):
                try:
                    if not row.get("description"):
                        raise ValueError("Missing description")
                    classification = classify_complaint(row)
                    results.append(classification)
                except Exception as e:
                    print(f"Error processing row {row_num}: {e}")
                    results.append({
                        "complaint_id": row.get("complaint_id", f"unknown_{row_num}"),
                        "category": "Other",
                        "priority": "Standard",
                        "reason": f"Error occurred: {e}.",
                        "flag": "NEEDS_REVIEW"
                    })
                    
        with open(output_path, mode="w", encoding="utf-8", newline="") as outfile:
            fieldnames = ["complaint_id", "category", "priority", "reason", "flag"]
            writer = csv.DictWriter(outfile, fieldnames=fieldnames)
            writer.writeheader()
            for res in results:
                writer.writerow(res)
                
    except FileNotFoundError:
        print(f"Error: The input file '{input_path}' was not found.")
        raise

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="UC-0A Complaint Classifier")
    parser.add_argument("--input",  required=True, help="Path to test_[city].csv")
    parser.add_argument("--output", required=True, help="Path to write results CSV")
    args = parser.parse_args()
    batch_classify(args.input, args.output)
    print(f"Done. Results written to {args.output}")
