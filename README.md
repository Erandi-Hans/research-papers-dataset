# Automated Research Paper Downloader & Dataset Creator

An automated Python-based pipeline designed to query, download, and structure research papers from **ArXiv** across multiple domains to build custom text datasets for machine learning, natural language processing (NLP), and semantic computing research.

---

## 🚀 Features

* **Automated Retrieval:** Connects directly with the official ArXiv API (`arxiv` package) to fetch relevant papers based on custom queries.
* **Multi-Domain Organization:** Automatically filters and categorizes papers into distinct domains (Healthcare, Agriculture, and Cyber Security).
* **PDF Archiving:** Programmatically downloads full PDF files and structures them into organized directory folders.
* **Metadata Extraction:** Extracts essential metadata (Title, Abstract, PDF URL, File Path) and compiles them into a structured CSV dataset.
* **Google Drive Integration:** Seamlessly mounts Google Drive within Google Colab to safely store and persist large collections of downloaded documents.

---

## 📂 Project Structure

```text
Research_Papers_Dataset/
│
├── Healthcare/                 # Contains 100 downloaded PDF papers for Healthcare
├── Agriculture/                # Contains 100 downloaded PDF papers for Agriculture
├── Cyber Security/             # Contains 100 downloaded PDF papers for Cyber Security
│
└── research_papers_dataset.csv # Comprehensive metadata record of all 300 papers
