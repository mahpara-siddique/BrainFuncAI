import pandas as pd
import re
import os
from sklearn.model_selection import train_test_split
# ─────────────────────────────────────────────
# STEP 1: SET YOUR FILE PATHS HERE
# ─────────────────────────────────────────────
INPUT_TSV  = "data/raw/uniprotkb_glioblastoma_AND_reviewed_tru_2026_05_19.tsv"  # your downloaded file
OUTPUT_DIR = "data/"
TRAIN_FILE = "data/brain_tumor_train.txt"
TEST_FILE  = "data/brain_tumor_test.txt"
# ─────────────────────────────────────────────
# STEP 2: FUNCTION TO EXTRACT GO IDs FROM TEXT
# ─────────────────────────────────────────────
def extract_go_ids(go_text):
    """
    Input  : "regulation of cell growth [GO:0001558]; cell proliferation [GO:0042127]"
    Output : "0001558;0042127"
    """
    if pd.isna(go_text) or go_text.strip() == "":
        return ""
    # Find all GO:XXXXXXX patterns and extract only the 7-digit number
    ids = re.findall(r'GO:(\d{7})', go_text)
    return ";".join(ids)
# ─────────────────────────────────────────────
# STEP 3: LOAD AND PROCESS THE TSV FILE
# ─────────────────────────────────────────────
print("Loading TSV file...")
df = pd.read_csv(INPUT_TSV, sep='\t')
# Show columns so you can verify
print(f"Columns found: {list(df.columns)}")
print(f"Total proteins loaded: {len(df)}")
# Identify column names (UniProt sometimes changes exact naming)
# Adjust these if your column names differ slightly
entry_col    = "Entry"
sequence_col = "Sequence"
bp_col       = "Gene Ontology (biological process)"
mf_col       = "Gene Ontology (molecular function)"
cc_col       = "Gene Ontology (cellular component)"
# ─────────────────────────────────────────────
# STEP 4: EXTRACT AND COMBINE GO TERMS
# ─────────────────────────────────────────────
print("Extracting GO IDs...")
def combine_go_terms(row):
    """Combine BP + MF + CC GO terms into one semicolon-separated string."""
    bp = extract_go_ids(row.get(bp_col, ""))
    mf = extract_go_ids(row.get(mf_col, ""))
    cc = extract_go_ids(row.get(cc_col, ""))
    # Merge all, remove empty strings, remove duplicates, keep order
    all_terms = []
    for term_str in [bp, mf, cc]:
        if term_str:
            all_terms.extend(term_str.split(";"))
    # Remove duplicates while preserving order
    seen = set()
    unique_terms = []
    for t in all_terms:
        if t not in seen:
            seen.add(t)
            unique_terms.append(t)
    return ";".join(unique_terms)
df["GO_combined"] = df.apply(combine_go_terms, axis=1)
# ─────────────────────────────────────────────
# STEP 5: REMOVE PROTEINS WITH NO GO TERMS OR NO SEQUENCE
# ─────────────────────────────────────────────
before = len(df)
df = df[df["GO_combined"].str.len() > 0]
df = df[df[sequence_col].notna()]
df = df[df[sequence_col].str.len() > 0]
after = len(df)
print(f"Proteins removed due to missing GO terms or sequence: {before - after}")
print(f"Proteins remaining: {after}")
# ─────────────────────────────────────────────
# STEP 6: WRITE IN CAFA5 FORMAT
# ─────────────────────────────────────────────
def write_cafa5_format(dataframe, filepath):
    """Write proteins in CAFA5 format: >ID\tGO_terms\nSEQUENCE"""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w") as f:
        for _, row in dataframe.iterrows():
            protein_id  = row[entry_col]
            go_terms    = row["GO_combined"]
            sequence    = row[sequence_col]
            f.write(f">{protein_id}\t{go_terms}\n")
            f.write(f"{sequence}\n")
    print(f"Saved: {filepath} ({len(dataframe)} proteins)")
# ─────────────────────────────────────────────
# STEP 7: SPLIT INTO TRAIN AND TEST (80/20)
# ─────────────────────────────────────────────
train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)
print(f"\nTrain set: {len(train_df)} proteins")
print(f"Test  set: {len(test_df)}  proteins")
write_cafa5_format(train_df, TRAIN_FILE)
write_cafa5_format(test_df,  TEST_FILE)
print("\n✅ Done! Your data is ready for ProtGO.")
print(f"   Train → {TRAIN_FILE}")
print(f"   Test  → {TEST_FILE}")
# ─────────────────────────────────────────────
# STEP 8: QUICK SANITY CHECK - Print first entry
# ─────────────────────────────────────────────
print("\n── First entry preview (train set) ──")
with open(TRAIN_FILE) as f:
    for i, line in enumerate(f):
        print(line.strip())
        if i >= 1:  # Show only first protein (2 lines)
            break