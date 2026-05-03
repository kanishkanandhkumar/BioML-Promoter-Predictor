import random
import os

def generate_dna(length=100):
    return ''.join(random.choice('ACGT') for _ in range(length))

def insert_motif(dna, motif="TATAAAA"):
    # Insert motif at a random position to simulate a signal (e.g. promoter)
    pos = random.randint(0, len(dna) - len(motif))
    return dna[:pos] + motif + dna[pos+len(motif):]

def main():
    output_dir = "data"
    os.makedirs(output_dir, exist_ok=True)
    
    num_samples = 1000
    data = []
    
    print(f"Generating {num_samples} synthetic DNA sequences...")
    
    with open(os.path.join(output_dir, "dataset.csv"), "w") as f:
        f.write("id,sequence,label\n")
        
        for i in range(num_samples):
            # 50% chance of being positive (Class 1)
            is_positive = random.choice([True, False])
            seq = generate_dna(length=100)
            
            if is_positive:
                seq = insert_motif(seq, motif="TATAAAA")
                label = 1
            else:
                label = 0
                
            f.write(f"seq_{i},{seq},{label}\n")
            
    print(f"Data saved to {os.path.join(output_dir, 'dataset.csv')}")

if __name__ == "__main__":
    main()
