import os
import arxiv
import pandas as pd
import requests
from google.colab import drive

# 1. Mount Google Drive
drive.mount('/content/drive')

# 2. Define base directory in Google Drive
base_dir = '/content/drive/My Drive/Research_Papers_Dataset'
os.makedirs(base_dir, exist_ok=True)

# 3. Define domains and search queries
domains = {
    "Healthcare": "healthcare machine learning medical AI",
    "Agriculture": "smart agriculture crop yield prediction IoT",
    "Cyber Security": "cyber security intrusion detection network anomaly"
}

papers_per_domain = 100
dataset_records = []
client = arxiv.Client()

for domain_name, query in domains.items():
    print(f"\n[+] Downloading papers for Domain: {domain_name}...")
    
    domain_dir = os.path.join(base_dir, domain_name)
    os.makedirs(domain_dir, exist_ok=True)
    
    search_query = arxiv.Search(
        query=query,
        max_results=papers_per_domain,
        sort_by=arxiv.SortCriterion.Relevance
    )
    
    count = 0
    for result in client.results(search_query):
        count += 1
        paper_title = result.title
        paper_abstract = result.summary.replace("\n", " ")
        pdf_url = result.pdf_url
        
        safe_title = "".join([c if c.isalnum() or c in (' ', '_', '-') else '' for c in paper_title])
        safe_title = safe_title[:150]
        pdf_filename = f"{count}_{safe_title}.pdf"
        pdf_path = os.path.join(domain_dir, pdf_filename)
        
        print(f"({count}/100) Downloading: {paper_title[:60]}...")
        
        try:
            response = requests.get(pdf_url)
            if response.status_code == 200:
                with open(pdf_path, "wb") as f:
                    f.write(response.content)
            
            dataset_records.append({
                "Domain": domain_name,
                "Paper_Number": count,
                "Title": paper_title,
                "Abstract": paper_abstract,
                "PDF_File_Path": pdf_path,
                "ArXiv_URL": pdf_url
            })
            
        except Exception as e:
            print(f"Error downloading {paper_title}: {e}")

csv_path = os.path.join(base_dir, "research_papers_dataset.csv")
df = pd.DataFrame(dataset_records)
df.to_csv(csv_path, index=False, encoding="utf-8")

print(f"\n✨ All papers downloaded successfully! Check your Google Drive inside the folder: {base_dir}")
