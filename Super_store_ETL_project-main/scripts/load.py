
from sqlalchemy import create_engine

def load_data(data, db_config):
    """
    Loads the transformed data into the PostgreSQL database.
    """
    try:
        engine = create_engine(f'postgresql://{db_config["user"]}:{db_config["password"]}@{db_config["host"]}:{db_config["port"]}/{db_config["database"]}')
        data.to_sql('sales_data', engine, if_exists='replace', index=False)
        print("Data loading successful.")
    except Exception as e:
        print(f"Error in data loading: {e}")
