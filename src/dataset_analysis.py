import pandas as pd
import pathlib

# Define the dataset path
BASE_DIR = pathlib.Path(__file__).parent.parent
DATA_PATH = BASE_DIR / "data" / "Dataset" / "Resume" / "Resume.csv"

def run_analysis():
    print(f"--- Analyzing Dataset: {DATA_PATH.name} ---")
    
    if not DATA_PATH.exists():
        print(f"Error: Dataset not found at {DATA_PATH}")
        return

    # Load only the first 10,000 rows for speed in initial analysis
    df = pd.read_csv(DATA_PATH, nrows=10000)
    
    print(f"\nTotal Records Analyzed (Initial Sample): {len(df)}")
    print(f"Columns: {', '.join(df.columns)}")
    
    # 1. Category Distribution
    print("\nTop 10 Job Categories in Dataset:")
    print(df['Category'].value_counts().head(10))
    
    # 2. Basic Text Stats
    df['text_length'] = df['Resume_str'].apply(lambda x: len(str(x)))
    print(f"\nAverage Resume Text Length: {df['text_length'].mean():.2f} characters")
    
    # 3. Check for missing values
    print("\nMissing Values Check:")
    print(df.isnull().sum())

if __name__ == "__main__":
    run_analysis()
