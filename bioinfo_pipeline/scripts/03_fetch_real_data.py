import requests
import os

def download_uci_data():
    url = "https://archive.ics.uci.edu/ml/machine-learning-databases/molecular-biology/promoter-gene-sequences/promoters.data"
    output_dir = "data"
    output_file = os.path.join(output_dir, "promoters.data")
    
    os.makedirs(output_dir, exist_ok=True)
    
    print(f"Downloading dataset from {url}...")
    try:
        response = requests.get(url)
        response.raise_for_status()
        
        with open(output_file, "w") as f:
            f.write(response.text)
        print(f"Successfully saved to {output_file}")
        
    except Exception as e:
        print(f"Failed to download data: {e}")

if __name__ == "__main__":
    download_uci_data()
