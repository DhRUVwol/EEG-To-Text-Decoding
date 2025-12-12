#!/usr/bin/env python3
"""
Generate ternary dataset from Stanford Sentiment Treebank (SST).
This script creates a ternary_dataset.json file with filtered sentences.
"""

import json
import os
import re

def clean_text(text):
    """Clean and normalize text."""
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text.strip())
    # Remove special characters that might cause issues
    text = re.sub(r'[^\w\s\.\,\!\?\;\:\-\'\"]', '', text)
    return text

def create_mock_sst_dataset():
    """
    Create a mock SST dataset since the actual SST data might not be available.
    In a real implementation, you would load the actual Stanford Sentiment Treebank.
    """
    mock_sentences = [
        {"sentence": "This movie is absolutely fantastic and entertaining.", "label": "positive"},
        {"sentence": "The film was boring and poorly executed.", "label": "negative"},
        {"sentence": "The movie was okay, nothing special.", "label": "neutral"},
        {"sentence": "Outstanding performance by the lead actor.", "label": "positive"},
        {"sentence": "Terrible plot and bad acting throughout.", "label": "negative"},
        {"sentence": "The cinematography was decent but the story lacked depth.", "label": "neutral"},
        {"sentence": "Brilliant direction and excellent screenplay.", "label": "positive"},
        {"sentence": "Disappointing sequel that fails to deliver.", "label": "negative"},
        {"sentence": "Average movie with some good moments.", "label": "neutral"},
        {"sentence": "Masterpiece of modern cinema.", "label": "positive"},
    ]
    
    return mock_sentences

def filter_sentences_by_length(sentences, min_length=5, max_length=50):
    """Filter sentences by word count."""
    filtered = []
    for sent in sentences:
        word_count = len(sent['sentence'].split())
        if min_length <= word_count <= max_length:
            filtered.append(sent)
    return filtered

def main():
    print("Generating ternary dataset from Stanford Sentiment Treebank...")
    
    # In a real implementation, you would load the actual SST data here
    # For now, we'll create a mock dataset
    print("Note: Using mock SST data. Replace with actual SST loading in production.")
    
    sst_data = create_mock_sst_dataset()
    
    # Filter sentences
    filtered_data = filter_sentences_by_length(sst_data)
    
    # Convert to ternary format
    ternary_dataset = {
        'positive': [],
        'negative': [],
        'neutral': []
    }
    
    for item in filtered_data:
        sentence = clean_text(item['sentence'])
        label = item['label']
        
        if label in ternary_dataset:
            ternary_dataset[label].append(sentence)
    
    # Save the dataset
    output_path = './dataset/ternary_dataset.json'
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w') as f:
        json.dump(ternary_dataset, f, indent=2)
    
    print(f"Ternary dataset saved to: {output_path}")
    
    # Print statistics
    total_sentences = sum(len(sentences) for sentences in ternary_dataset.values())
    print(f"\nStatistics:")
    print(f"Total sentences: {total_sentences}")
    for label, sentences in ternary_dataset.items():
        print(f"{label.capitalize()}: {len(sentences)} sentences")
    
    print("\nNote: This is a mock implementation. For production use:")
    print("1. Download the actual Stanford Sentiment Treebank dataset")
    print("2. Replace the mock data loading with actual SST data parsing")
    print("3. Ensure sentences don't overlap with ZuCo task1-SR sentences")

if __name__ == "__main__":
    main()