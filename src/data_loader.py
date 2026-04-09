try:
    import PyPDF2
    PYPDF_AVAILABLE = True
except ImportError:
    PYPDF_AVAILABLE = False

try:
    import pandas as pd
    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False

import os
import io

class DataLoader:
    """Loads and extracts text from various resume file formats."""

    SUPPORTED_EXTENSIONS = {'.pdf', '.txt', '.text', '.csv'}

    @staticmethod
    def extract_text(file_path=None, file_bytes=None, filename=None):
        """
        Universal text extractor — works with file paths or raw bytes.
        """
        if file_bytes and filename:
            ext = os.path.splitext(filename)[1].lower()
            if ext == '.pdf':
                return DataLoader._extract_pdf_bytes(file_bytes)
            return file_bytes.decode('utf-8', errors='ignore')

        if file_path:
            ext = os.path.splitext(file_path)[1].lower()
            if ext == '.pdf':
                return DataLoader._extract_pdf_file(file_path)
            return DataLoader._extract_txt(file_path)

        return ""

    @staticmethod
    def _extract_pdf_file(file_path):
        """Extracts text from a PDF file on disk."""
        if not PYPDF_AVAILABLE:
            print("Error: PyPDF2 not installed. Run 'pip install PyPDF2'")
            return ""
        
        if not os.path.exists(file_path):
            return ""

        text = ""
        try:
            with open(file_path, "rb") as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
        except Exception as e:
            print(f"Error reading PDF {file_path}: {e}")
        return text.strip()

    @staticmethod
    def _extract_pdf_bytes(file_bytes):
        """Extracts text from PDF bytes."""
        if not PYPDF_AVAILABLE:
            print("Error: PyPDF2 not installed.")
            return ""
        
        text = ""
        try:
            reader = PyPDF2.PdfReader(io.BytesIO(file_bytes))
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        except Exception as e:
            print(f"Error reading PDF bytes: {e}")
        return text.strip()

    @staticmethod
    def _extract_txt(file_path):
        """Reads text from a plain text file."""
        try:
            with open(file_path, "r", encoding="utf-8", errors='ignore') as f:
                return f.read().strip()
        except Exception as e:
            print(f"Error reading {file_path}: {e}")
            return ""

    @staticmethod
    def load_resumes_from_directory(directory_path):
        """Loads all supported resume files from a directory."""
        resumes = []
        if not os.path.isdir(directory_path):
            return resumes

        for filename in os.listdir(directory_path):
            ext = os.path.splitext(filename)[1].lower()
            if ext in DataLoader.SUPPORTED_EXTENSIONS:
                file_path = os.path.join(directory_path, filename)
                text = DataLoader.extract_text(file_path=file_path)
                if text:
                    resumes.append({"filename": filename, "text": text})
        return resumes

    @staticmethod
    def load_csv_dataset(csv_path, nrows=None):
        """Specialized loader for the Resume.csv dataset."""
        if not PANDAS_AVAILABLE:
            print("Error: pandas not installed. Run 'pip install pandas'")
            return None

        if not os.path.exists(csv_path):
            print(f"CSV not found: {csv_path}")
            return None
        
        try:
            df = pd.read_csv(csv_path, nrows=nrows)
            df = df.rename(columns={'Resume_str': 'text', 'Category': 'category', 'ID': 'id'})
            return df[['id', 'text', 'category']]
        except Exception as e:
            print(f"Error loading CSV: {e}")
            return None

if __name__ == "__main__":
    print(f"DataLoader ready. Pandas: {PANDAS_AVAILABLE}, PyPDF2: {PYPDF_AVAILABLE}")
