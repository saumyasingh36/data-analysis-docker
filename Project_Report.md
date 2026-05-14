# Project Report: Containerized Data Analysis Pipeline

**Date:** May 2026  
**Technologies Used:** Python 3.11, Pandas, Docker  

---

## 1. Executive Summary

This project demonstrates the design and implementation of a reproducible data analysis pipeline. The primary objective was to develop a robust, containerized application capable of ingesting raw structured data, performing complex feature engineering and aggregations, and outputting actionable business insights. By utilizing Docker, the application ensures a consistent runtime environment across all systems, eliminating dependency conflicts and simplifying deployment.

## 2. Problem Statement

Data analysis scripts often suffer from the "it works on my machine" problem due to varying local environments, missing dependencies, or conflicting Python versions. Furthermore, raw business data (such as sales transactions) lacks immediate value until processed and aggregated into readable metrics. 

This project solves both issues by:
1. Using **pandas** to automate the transformation of raw CSV data into summarized financial reports.
2. Using **Docker** to encapsulate the application and its dependencies into an isolated container.

## 3. Methodology & Architecture

The architecture of the project is broken down into three main components:

### 3.1 Data Ingestion
The application reads a CSV file containing sample sales transactions (`Date`, `Product`, `Category`, `Quantity`, `Price`). The system dynamically resolves the absolute path of the dataset to ensure it can be executed from any directory without throwing `FileNotFound` errors.

### 3.2 Data Processing (Pandas)
The Python script (`analysis.py`) acts as the analytical engine. The processing pipeline involves:
- **Feature Engineering:** Calculating a new metric, `Total_Revenue`, by multiplying `Quantity` by `Price`.
- **Dimensional Aggregation:** Applying `.groupby()` operations to slice the data across multiple dimensions:
  - Total Revenue by Category (Electronics vs. Furniture vs. Stationery)
  - Top Selling Products by physical volume.
  - Top Grossing Products by total revenue.
  - Time-series aggregation (Daily Revenue Trend).
- **Statistical Summary:** Utilizing `.describe()` to generate a statistical overview (mean, standard deviation, quartiles) of the numerical fields.

### 3.3 Containerization (Docker)
The entire runtime environment is defined via a `Dockerfile`. The container uses a lightweight Linux base image (`python:3.11-slim`), copies the `requirements.txt`, installs necessary dependencies (`pandas`), and securely packages the codebase. This guarantees that anyone can run the application with a single `docker run` command without needing to install Python locally.

## 4. Results & Insights

Upon execution, the application successfully processes the dataset and outputs the following key insights:

* **Revenue Distribution:** The `Electronics` category overwhelmingly dominates the revenue stream, generating **$12,637.50**, compared to Furniture ($1,650.00) and Stationery ($500.00).
* **Volume vs. Value:** High-volume items like `Pens` (100 sold) and `Notebooks` (70 sold) account for the vast majority of physical units moved. However, low-volume, high-ticket items like `Laptops` (7 sold) generate the highest total revenue ($8,400.00).
* **Sales Volatility:** The Daily Revenue Trend highlights significant sales spikes on specific days (e.g., $6,000.00 on 2023-01-01), followed by days of minimal activity (e.g., $100.00 on 2023-01-09). 

## 5. Conclusion

The project successfully achieved its goal of building an automated, reproducible data analysis tool. It demonstrates a practical implementation of modern software engineering practices applied to data science tasks. The use of Docker ensures seamless portability, while the `pandas` logic provides a scalable foundation that can easily be adapted to process much larger, real-world datasets in the future.
