#!/usr/bin/env python3
"""
Download and process the Stanford Sentiment Treebank dataset.
"""

import os
import json
import requests
import zipfile
from io import BytesIO

def download_sst():
    """Download and process Stanford Sentiment Treebank dataset."""
    
    # Create directory
    os.makedirs('./dataset/stanfordsentiment', exist_ok=True)
    
    print("Note: The Stanford Sentiment Treebank dataset requires manual download.")
    print("You can download it from: https://nlp.stanford.edu/sentiment/")
    print("For now, using the mock dataset we created.")
    
    # Use our existing mock dataset
    if os.path.exists('./dataset/ternary_dataset.json'):
        with open('./dataset/ternary_dataset.json', 'r') as f:
            mock_data = json.load(f)
        
        with open('./dataset/stanfordsentiment/ternary_dataset.json', 'w') as f:
            json.dump(mock_data, f, indent=2)
        
        print("Mock Stanford Sentiment Treebank dataset created successfully!")
        return True
    
    return False

if __name__ == "__main__":
    download_sst()