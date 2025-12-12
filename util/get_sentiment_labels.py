#!/usr/bin/env python3
"""
Generate sentiment labels for ZuCo task1-SR dataset.
This script creates a ternary sentiment_labels.json file.
"""

import json
import os
import pickle
import re

def get_sentiment_polarity(text):
    """
    Simple rule-based sentiment analysis.
    Returns: 'positive', 'negative', or 'neutral'
    """
    # Simple keyword-based sentiment analysis
    positive_words = ['good', 'great', 'excellent', 'amazing', 'wonderful', 'fantastic', 'love', 'best', 'perfect', 'outstanding']
    negative_words = ['bad', 'terrible', 'awful', 'horrible', 'hate', 'worst', 'disappointing', 'failed', 'poor', 'sad']
    
    text_lower = text.lower()
    positive_count = sum(1 for word in positive_words if word in text_lower)
    negative_count = sum(1 for word in negative_words if word in text_lower)
    
    if positive_count > negative_count:
        return 'positive'
    elif negative_count > positive_count:
        return 'negative'
    else:
        return 'neutral'

def main():
    # Load the ZuCo task1-SR dataset
    dataset_path = './dataset/ZuCo/task1-SR/pickle/task1-SR-dataset_wRaw.pickle'
    
    if not os.path.exists(dataset_path):
        print(f"Dataset file not found: {dataset_path}")
        print("Please run the dataset construction script first.")
        return
    
    with open(dataset_path, 'rb') as f:
        dataset = pickle.load(f)
    
    sentiment_labels = {}
    
    print("Generating sentiment labels for ZuCo task1-SR dataset...")
    
    for subject, sentences in dataset.items():
        sentiment_labels[subject] = []
        
        for sent_data in sentences:
            if sent_data is None:
                sentiment_labels[subject].append(None)
                continue
                
            content = sent_data['content']
            sentiment = get_sentiment_polarity(content)
            
            sentiment_labels[subject].append({
                'content': content,
                'sentiment': sentiment
            })
    
    # Save sentiment labels
    output_path = './dataset/ZuCo/task1-SR/sentiment_labels.json'
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    with open(output_path, 'w') as f:
        json.dump(sentiment_labels, f, indent=2)
    
    print(f"Sentiment labels saved to: {output_path}")
    
    # Print statistics
    total_sentences = 0
    sentiment_counts = {'positive': 0, 'negative': 0, 'neutral': 0}
    
    for subject, labels in sentiment_labels.items():
        for label in labels:
            if label is not None:
                total_sentences += 1
                sentiment_counts[label['sentiment']] += 1
    
    print(f"\nStatistics:")
    print(f"Total sentences: {total_sentences}")
    print(f"Positive: {sentiment_counts['positive']} ({sentiment_counts['positive']/total_sentences*100:.1f}%)")
    print(f"Negative: {sentiment_counts['negative']} ({sentiment_counts['negative']/total_sentences*100:.1f}%)")
    print(f"Neutral: {sentiment_counts['neutral']} ({sentiment_counts['neutral']/total_sentences*100:.1f}%)")

if __name__ == "__main__":
    main()