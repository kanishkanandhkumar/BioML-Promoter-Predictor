import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
from collections import Counter
import itertools
import os

def parse_uci_data(file_path):
    """
    Parses the UCI promoters.data file.
    Format is lines of: class, id, sequence
    Clean up sequence to remove tabs/spaces.
    """
    sequences = []
    labels = []
    
    with open(file_path, 'r') as f:
        for line in f:
            line = line.strip()
            if not line: continue
            
            # The file format is slightly irregular but usually: +/-, name, sequence
            # Example: +, S1, tactagca...
            parts = line.split(',')
            if len(parts) >= 3:
                label_raw = parts[0].strip()
                seq_raw = parts[2].strip()
                
                # Convert label to 1 (+) or 0 (-)
                label = 1 if label_raw == '+' else 0
                
                # Clean sequence just in case
                seq = seq_raw.replace('\t', '').replace(' ', '').upper()
                
                sequences.append(seq)
                labels.append(label)
                
    return sequences, labels

def get_kmer_counts(sequence, k=3):
    kmers = [sequence[i:i+k] for i in range(len(sequence) - k + 1)]
    return Counter(kmers)

def generate_kmer_features(sequences, k=3):
    bases = ['A', 'C', 'G', 'T']
    all_kmers = [''.join(p) for p in itertools.product(bases, repeat=k)]
    
    feature_list = []
    for seq in sequences:
        counts = get_kmer_counts(seq, k)
        row = {kmer: counts.get(kmer, 0) for kmer in all_kmers}
        feature_list.append(row)
        
    return pd.DataFrame(feature_list)

def plot_confusion_matrix(y_true, y_pred, save_path):
    cm = confusion_matrix(y_true, y_pred)
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=['Non-Komoter', 'Promoter'], 
                yticklabels=['Non-Promoter', 'Promoter'])
    plt.xlabel('Predicted')
    plt.ylabel('Actual')
    plt.title('Confusion Matrix')
    plt.tight_layout()
    plt.savefig(save_path)
    print(f"Confusion matrix saved to {save_path}")

def plot_feature_importance(model, feature_names, save_path, top_n=20):
    importances = model.feature_importances_
    indices = np.argsort(importances)[::-1][:top_n]
    
    plt.figure(figsize=(10, 6))
    plt.title(f'Top {top_n} Most Important K-mers')
    plt.bar(range(top_n), importances[indices], align='center')
    plt.xticks(range(top_n), [feature_names[i] for i in indices], rotation=45)
    plt.tight_layout()
    plt.savefig(save_path)
    print(f"Feature importance saved to {save_path}")

def main():
    data_path = "data/promoters.data"
    results_dir = "results"
    os.makedirs(results_dir, exist_ok=True)
    
    if not os.path.exists(data_path):
        print(f"Error: {data_path} not found. Running download script...")
        # Fallback if user forgot to run previous script (though we will run it via command)
        return

    print("Loading Real E. coli Data...")
    sequences, y = parse_uci_data(data_path)
    print(f"Loaded {len(sequences)} sequences.")

    # Using k=3 or 4. Dataset is small (106 samples), so k=3 (64 features) might be safer to avoid overfitting than k=4 (256 features).
    k = 3
    print(f"Extracting {k}-mer features...")
    X = generate_kmer_features(sequences, k=k)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training Random Forest on Real Data...")
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)
    
    y_pred = clf.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print(f"Accuracy: {acc:.4f}")
    print(classification_report(y_test, y_pred))

    # Visualization
    plot_confusion_matrix(y_test, y_pred, os.path.join(results_dir, "confusion_matrix.png"))
    plot_feature_importance(clf, X.columns, os.path.join(results_dir, "feature_importance.png"))

if __name__ == "__main__":
    main()
