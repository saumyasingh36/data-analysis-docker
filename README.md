# Containerized Data Analysis Project

This project demonstrates a complete, containerized data analysis pipeline using Python, Pandas, and Docker. It is designed to be easily reproducible across any system.

## Project Overview

The objective of this project is to read a raw dataset (CSV format), process it using the `pandas` library, and extract actionable business insights. The entire application is containerized using Docker, which ensures that it runs consistently regardless of the host machine's environment.

### Key Features
- **Data Ingestion:** Reads structured data from a CSV file.
- **Data Transformation:** Calculates new derived metrics (e.g., Total Revenue = Quantity × Price).
- **Advanced Aggregation:** Groups data by category, product, and date to extract insights.
- **Descriptive Statistics:** Generates a statistical summary of the numerical data.
- **Containerization:** Packaged with Docker, making it easy to share and execute without installing Python dependencies locally.

---

## File Structure

- `data/sample_dataset.csv`: The raw input data containing sales transactions (Date, Product, Category, Quantity, Price).
- `analysis.py`: The core Python script containing all the pandas logic.
- `requirements.txt`: Python dependency file (specifying `pandas`).
- `Dockerfile`: Instructions for building the Docker image.

---

## The Code (`analysis.py`)

The script performs several operations:

1. **Loads Data:** Reads the dataset into a pandas DataFrame.
2. **Feature Engineering:** Adds a `Total_Revenue` column.
3. **Aggregations:**
   - Calculates **Total Revenue by Category**.
   - Identifies **Top Products by Quantity Sold**.
   - Identifies **Top Grossing Products by Revenue**.
   - Tracks the **Daily Revenue Trend**.
4. **Summary:** Outputs summary statistics (mean, standard deviation, min, max, etc.).

---

## Expected Output

When running the project, the terminal outputs the following insights:

```text
==================================================
Starting Data Analysis
==================================================
Dataset loaded successfully.

--- Total Revenue by Category ---
   Category  Total_Revenue
Electronics        12637.5
  Furniture         1650.0
 Stationery          500.0

--- Top Products by Quantity Sold ---
   Product  Quantity
       Pen       100
  Notebook        70
     Mouse        25
   Monitor        12
Desk Chair         8
    Laptop         7
      Desk         1

--- Top Products by Revenue ---
   Product  Total_Revenue
    Laptop         8400.0
   Monitor         3600.0
Desk Chair         1200.0
     Mouse          637.5
      Desk          450.0
  Notebook          350.0
       Pen          150.0

--- Daily Revenue Trend ---
      Date  Total_Revenue
2023-01-01         6000.0
2023-01-02          832.5
2023-01-03         2400.0
...
```

---

## How to Run

You have two options for running this project:

### Option 1: Run with Docker (Recommended)
You need Docker installed to run this method.
```bash
# Build the Docker image
docker build -t data-analysis-app .

# Run the container
docker run --rm data-analysis-app
```

### Option 2: Run with Python Locally
If you do not have Docker, you can run it directly using Python.
```bash
# Install dependencies
pip install -r requirements.txt

# Run the script
python analysis.py
```

---

## What This Project Demonstrates
This project serves as a strong portfolio piece demonstrating competency in:
- **Python & Data Science Libraries:** Practical use of `pandas` for data manipulation.
- **Software Engineering Best Practices:** Dependency management (`requirements.txt`) and relative path handling.
- **DevOps & Containerization:** Using `Docker` to create reproducible runtime environments.
