# ETL Project with Python, PostgreSQL, and Power BI

## 📌 Project Overview
This project demonstrates an **end-to-end ETL (Extract, Transform, Load) pipeline** using **Python**, **PostgreSQL**, and **Power BI**.

The pipeline:
1. **Extracts** sales data from a CSV file
2. **Transforms** the data by creating derived metrics
3. **Loads** the transformed data into a PostgreSQL database
4. **Visualizes** insights using Power BI

This project is suitable for learning ETL concepts, data engineering basics, and BI integration.

---

## 📂 Project Structure
```
etl_project/
│
├── data/
│   └── sales_data.csv        # Input sales data
│
├── scripts/
│   ├── extract.py            # Extract data from CSV
│   ├── transform.py          # Transform data (derived metrics)
│   ├── load.py               # Load data into PostgreSQL
│   └── main.py               # Orchestrates the ETL process
│
├── config.py                 # Database configuration
├── requirements.txt          # Python dependencies
├── README.md                 # Project documentation
```

---

## 🛠️ Technologies Used
- **Python 3.8+**
- **Pandas** – Data manipulation
- **SQLAlchemy** – Database connection
- **PostgreSQL 12+** – Data storage
- **Power BI Desktop** – Data visualization

---

## ⚙️ ETL Workflow

### 1️⃣ Extract
- Reads data from `sales_data.csv` using Pandas
- Handles file-level exceptions

### 2️⃣ Transform
- Adds derived columns:
  - **Profit Margin** = Profit / Sales
  - **Total Sales** (by Region & Category)
  - **Total Profit** (by Region & Category)

### 3️⃣ Load
- Loads transformed data into PostgreSQL
- Stores data in the `sales_data` table

---

## 🔧 Setup Instructions

### Step 1: Clone the Repository
```bash
git clone https://github.com/Vijay-8147/Super_store_ETL_project.git
cd Super_store_ETL_project
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Configure Database
Update `config.py` with your PostgreSQL credentials:
```python
DB_CONFIG = {
    "user": "your_user",
    "password": "your_password",
    "host": "localhost",
    "port": "5432",
    "database": "etl_project"
}
```

### Step 4: Run the ETL Pipeline
```bash
python scripts/main.py
```

---

## 📊 Power BI Integration
1. Open **Power BI Desktop**
2. Select **Get Data → PostgreSQL Database**
3. Enter database credentials
4. Load the `sales_data` table
5. Create dashboards and reports

---

## 📁 Data Source
- **File:** `data/sales_data.csv`
- Contains raw sales transaction data used for ETL processing

---

## 📈 Output
- Transformed data stored in **PostgreSQL** table: `sales_data`
- Interactive reports and dashboards created in **Power BI**

---

## ✅ Features
- Modular ETL architecture
- Error handling at each stage
- Easy PostgreSQL integration
- BI-ready data model

---

## 🚀 Future Enhancements
- Add logging instead of print statements
- Support incremental loads
- Add unit tests
- Dockerize the application

---

## 👤 Author
**Vijay Kumar Gupta**

---

## 📜 License
This project is for **educational purposes** and free to use.

