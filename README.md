# 🧠 BrainFuncAI
### Gene Ontology Function Prediction for Brain Tumor Proteins using Deep Learning

[![Python](https://img.shields.io/badge/Python-3.12-blue)](https://python.org)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.x-red)](https://pytorch.org)
[![ESM-2](https://img.shields.io/badge/ESM--2-150M-green)](https://github.com/facebookresearch/esm)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

---

## 📌 Overview

**BrainFuncAI** is a deep learning pipeline that predicts Gene Ontology (GO) functional annotations for brain tumor (glioblastoma) proteins. It adapts the **ProtGO** architecture — originally trained on the large-scale CAFA5 benchmark — to a specialized domain of 178 curated human brain tumor proteins from UniProt.

This project demonstrates:
- **Transfer of protein language models** (ESM-2, BiomedBERT) to rare disease contexts
- **Multi-label GO term prediction** across all three GO namespaces
- **Graph-based label propagation** using GO ontology structure
- **End-to-end ML pipeline**: data collection → preprocessing → training → evaluation

---

## 🧬 Biological Context

Glioblastoma Multiforme (GBM) is the most aggressive primary brain tumor in adults. Understanding the molecular functions of GBM-associated proteins is critical for:
- Identifying novel drug targets
- Understanding cancer signaling pathways
- Enabling precision medicine approaches

**Key biological findings from dataset analysis:**

| GO Term | Name | Proteins | Significance |
|---|---|---|---|
| GO:0005634 | Nucleus | 85 | Nuclear dysregulation in GBM |
| GO:0005524 | ATP binding | 53 | Kinase-mediated oncogenesis |
| GO:0004674 | Protein Ser/Thr kinase activity | 32 | Drug target class (e.g., EGFR) |
| GO:0035556 | Intracellular signal transduction | 27 | Cancer pathway activation |
| GO:0006468 | Protein phosphorylation | 24 | Core cancer mechanism |
| GO:0043066 | Negative reg. of apoptosis | 18 | Cancer hallmark — cell death evasion |

---

## 🏗️ Architecture

```
Protein Sequence
      ↓
ESM-2 (150M) ← Protein Language Model (Meta AI)
      ↓
Multimodal Fusion ← BiomedBERT GO term text embeddings
      ↓
Taxonomy Embedding ← Species context
      ↓
MLP Classifier + Graph Convolutional Network (GO ontology graph)
      ↓
Multi-label GO Prediction (BP / MF / CC)
```

---

## 📁 Repository Structure

```
BrainFuncAI/
├── data/
│   ├── brain_tumor_train.txt      # 140 training proteins (CAFA5 format)
│   ├── brain_tumor_test.txt       # 36 test proteins
│   └── brain_tumor_taxonomy.tsv  # Human taxonomy (TaxID: 9606)
├── model/
│   ├── ProtGO_linear.py           # Main model (adapted from ProtGO)
│   ├── graph.py                   # GO graph structure
│   ├── parser.py                  # OBO/annotation parsers
│   └── evaluation.py              # Evaluation metrics
├── scripts/
│   ├── prepare_data.py            # UniProt TSV → CAFA5 format converter
│   └── create_taxonomy.py         # Taxonomy file generator
├── results/
│   ├── metrics.txt                # Full training metrics (30 epochs × 3 namespaces)
│   ├── fig1_training_curves.png   # Training performance curves
│   ├── fig2_best_metrics.png      # Best F1/AUPR per namespace
│   ├── fig4_go_named.png          # Top 20 GO terms with names
│   └── fig5_biological_profile.png # Dataset GO namespace distribution
└── README.md
```

---

## 🚀 Quick Start

### 1. Clone & Setup
```bash
git clone https://github.com/mahpara-siddique/BrainFuncAI.git
cd BrainFuncAI
pip install torch fair-esm transformers scikit-learn pandas tqdm scipy
```

### 2. Prepare Your Data
```bash
# Convert UniProt TSV to CAFA5 format
python scripts/prepare_data.py

# Generate taxonomy file
python scripts/create_taxonomy.py
```

### 3. Train the Model (GPU recommended — use Google Colab T4)
```bash
cd model
python ProtGO_linear.py
```

---

## 📊 Results

| GO Namespace | Best Weighted F1 | Best Avg F1 | Best AUPR |
|---|---|---|---|
| Biological Process | 0.06 | 0.09 | 0.02 |
| Molecular Function | 0.10 | 0.14 | 0.06 |
| Cellular Component | 0.08 | 0.09 | 0.05 |

> **Note:** Performance is limited by the small dataset size (140 training proteins vs. ~100,000 in the original CAFA5 benchmark). This highlights a key challenge in rare disease bioinformatics: **data scarcity**. Future work includes data augmentation, semi-supervised learning, and integration of protein-protein interaction networks.

---

## 💡 Key Contributions

1. **Novel application** of ProtGO to a brain tumor-specific protein dataset
2. **Custom data pipeline** for converting UniProt annotations to CAFA5 training format
3. **Biological analysis** linking GO term distributions to known GBM biology
4. **Reproducible pipeline** deployable on free Google Colab GPU

---

## 🔭 Future Work

- Expand dataset using STRING protein interaction network
- Integrate mutation data from TCGA GBM cohort
- Add explainability (attention visualization for GO term prediction)
- Compare with BLAST-based baseline methods
- Evaluate on external GBM protein datasets

---

## 🛠️ Technologies

| Component | Technology |
|---|---|
| Protein Language Model | ESM-2 (150M) — Meta AI |
| NLP Model | BiomedBERT — Microsoft |
| GO Ontology | Gene Ontology Consortium |
| Framework | PyTorch |
| Training Platform | Google Colab (T4 GPU) |
| Data Source | UniProt / CAFA5 |

---

## 📖 References

1. Su, Y. et al. "ProtGO: Function Prediction of Proteins using a Combined Multi-Modal and Multi-Task Deep Learning Model." *CAFA5 Challenge* (2023)
2. Lin, Z. et al. "Evolutionary-scale prediction of atomic-level protein structure with a language model." *Science* 379.6637 (2023)
3. Luo, R. et al. "BiomedBERT: A Pre-trained Biomedical Language Model." *ACL* (2022)
4. Ashburner, M. et al. "Gene Ontology: tool for the unification of biology." *Nature Genetics* 25.1 (2000)

---

## 👩‍💻 Author

**Mahpara Siddique**
Self-directed research project | Bioinformatics & Deep Learning

[![GitHub](https://img.shields.io/badge/GitHub-mahpara--siddique-black)](https://github.com/mahpara-siddique)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue)](https://linkedin.com/in/mahpara-siddique)

---

*This project was completed independently as a portfolio project demonstrating applied deep learning in computational biology.*
