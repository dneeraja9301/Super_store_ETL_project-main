import pandas as pd

def extract_data(file_path):
    """
    Extracts data from the provided CSV file.
    """
    try:
        data = pd.read_csv(file_path)
        print("Data extraction successful.")
        return data
    except Exception as e:
        print(f"Error in data extraction: {e}")
        return None
