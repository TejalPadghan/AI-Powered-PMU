import json

# Define possible keywords for each mandatory criterion
keywords = {
    "Bid Fee": ["bid fee", "tender fee", "cost of document"],
    "EMD": ["emd", "earnest money", "earnest money deposit"],
    "Affidavits & Forms": ["affidavit", "form", "declaration", "undertaking"]
}

# Load your evaluation criteria
with open("evaluation_criteria.json", "r", encoding="utf-8") as f:
    criteria = json.load(f)

# Load your extracted RFP text
with open("rfp_extracted.txt", "r", encoding="utf-8") as f:
    doc_text = f.read().lower()

print("=== Mandatory Criteria Check ===")
for item in criteria:
    if item.get("type") == "mandatory":
        present = False
        # Try all possible keywords for this criterion
        for kw in keywords.get(item["name"], [item["name"].lower()]):
            if kw in doc_text:
                present = True
                break
        print(f"{item['name']}: {'PRESENT' if present else 'MISSING'}")
