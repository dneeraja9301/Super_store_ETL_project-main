
import os
from extract import extract_data
from transform import transform_data
from load import load_data
from config import DB_CONFIG

# Define file path

#FILE_PATH = os.path.join("data", "sales_data.csv")
FILE_PATH=r"../data/sales_data.csv"

def main():
    # Step 1: Extract
    data = extract_data(FILE_PATH)

    if data is not None:
        # Step 2: Transform
        transformed_data = transform_data(data)

        if transformed_data is not None:
            # Step 3: Load
            load_data(transformed_data, DB_CONFIG)

if __name__ == "__main__":
    main()
