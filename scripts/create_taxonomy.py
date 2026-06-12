"""
create_taxonomy.py
Creates a taxonomy TSV file for brain tumor proteins.
All proteins are Homo sapiens → TaxID = 9606
"""

TRAIN_FILE = "data/brain_tumor_train.txt"
TEST_FILE  = "data/brain_tumor_test.txt"
OUTPUT_TAX = "data/brain_tumor_taxonomy.tsv"

protein_ids = []

# Read protein IDs from both train and test files
for filepath in [TRAIN_FILE, TEST_FILE]:
    with open(filepath, "r") as f:
        for line in f:
            if line.startswith(">"):
                protein_id = line.strip().split()[0][1:]  # Remove ">"
                protein_ids.append(protein_id)

# Write taxonomy file
with open(OUTPUT_TAX, "w") as f:
    f.write("EntryID\tTaxID\n")
    for pid in protein_ids:
        f.write(f"{pid}\t9606\n")

print(f"✅ Taxonomy file created: {OUTPUT_TAX}")
print(f"   Total proteins: {len(protein_ids)}")
print(f"   First 3 entries preview:")
for pid in protein_ids[:3]:
    print(f"   {pid}\t9606")
