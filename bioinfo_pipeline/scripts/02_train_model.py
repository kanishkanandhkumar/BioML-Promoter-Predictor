import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
from collections import Counter
import itertools
import os

def get_kmer_counts(sequence, k=4):
    """
    Generate k-mer features for a single sequence.
    Returns a dictionary of k-mer counts.
    """
    kmers = [sequence[i:i+k] for i in range(len(sequence) - k + 1)]
    return Counter(kmers)

def generate_kmer_features(sequences, k=4):
    """
    Convert a list of sequences into a k-mer frequency matrix (DataFrame).
    """
    # Generate all possible k-mers to ensure consistent columns
    bases = ['A', 'C', 'G', 'T']
    all_kmers = [''.join(p) for p in itertools.product(bases, repeat=k)]
    
    print(f"Extracting {k}-mer features...")
    feature_list = []
    
    for seq in sequences:
        counts = get_kmer_counts(seq, k)
        # Normalize counts by sequence length (optional but good practice)
        row = {kmer: counts.get(kmer, 0) for kmer in all_kmers}
        feature_list.append(row)
        
    return pd.DataFrame(feature_list)

def main():
    data_path = "data/dataset.csv"
    if not os.path.exists(data_path):
        print(f"Error: {data_path} not found. Please run 01_generate_data.py first.")
        return

    # 1. Load Data
    print("Loading data...")
    df = pd.read_csv(data_path)
    X_seq = df['sequence']
    y = df['label']

    # 2. Feature Engineering (K-mer counting)
    # Using k=4 (4^4 = 256 features)
    k = 4
    X = generate_kmer_features(X_seq, k=k)

    # 3. Split Data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 4. Train Model
    print("Training Random Forest Classifier...")
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)
    
    # 5. Evaluate
    print("\n--- Model Evaluation ---")
    y_pred = clf.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print(f"Accuracy: {acc:.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

    # 6. Save Model (Optional demonstration)
    # import joblib
    # joblib.dump(clf, 'models/rf_model.pkl')

if __name__ == "__main__":
    main()
