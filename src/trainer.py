import pandas as pd
import numpy as np
import joblib
import os
import sys

# Add the project root to sys.path to resolve 'src' imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report

from src.data_loader import DataLoader
from src.text_cleaner import TextCleaner

def train_model():
    print("--- Starting AI Training Phase ---")
    
    # 1. Load Data
    # Get the project root directory
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    csv_path = os.path.join(base_dir, "data", "Dataset", "Resume", "Resume.csv")
    
    print(f"Loading dataset from {csv_path}...")
    df = DataLoader.load_csv_dataset(csv_path)
    
    if df is None:
        print("Error: Could not load dataset. Training aborted.")
        return

    print(f"Total records found: {len(df)}")

    # 2. Preprocessing
    print("Cleaning and preparing text data (this may take a minute)...")
    df['clean_text'] = df['text'].apply(TextCleaner.clean_for_modeling)
    
    # 3. Split Data
    X = df['clean_text']
    y = df['category']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # 4. Create Training Pipeline (TF-IDF + SVM)
    # Using LinearSVC because it's exceptionally fast and accurate for text
    print("Vectorizing and training the Support Vector Machine (SVM) model...")
    pipeline = Pipeline([
        ('tfidf', TfidfVectorizer(
            ngram_range=(1, 2), 
            max_features=10000, 
            stop_words='english'
        )),
        ('clf', LinearSVC(C=1.0, max_iter=2000))
    ])

    # 5. Execute Training
    pipeline.fit(X_train, y_train)
    print("Training complete!")

    # 6. Evaluate
    print("\nModel Evaluation Report:")
    y_pred = pipeline.predict(X_test)
    print(classification_report(y_test, y_pred))

    # 7. Save the Model
    model_dir = "models"
    if not os.path.exists(model_dir):
        os.makedirs(model_dir)
        
    model_path = os.path.join(model_dir, "resume_classifier.joblib")
    joblib.dump(pipeline, model_path)
    print(f"\nModel saved successfully at: {model_path}")

if __name__ == "__main__":
    train_model()
