# AI-Based Sales Prediction and Business Analytics System

## Project Overview

This project is a machine learning-based Sales Prediction and Business Analytics System developed using Python, Scikit-Learn, Jupyter Notebook, and Power BI.

The system analyzes historical sales data, performs exploratory data analysis (EDA), applies machine learning techniques to predict future sales, and visualizes business insights through an interactive Power BI dashboard.

---

## Objectives

* Analyze sales trends and business performance.
* Identify top-performing brands and locations.
* Study the impact of advertisement spending on sales.
* Predict future sales using machine learning models.
* Create interactive business dashboards for decision-making.

---

## Dataset Features

The dataset contains the following attributes:

| Feature        | Description               |
| -------------- | ------------------------- |
| Date           | Transaction date          |
| Brand Name     | Product/Brand name        |
| Country        | Sales location            |
| Gross Sales    | Sales before deductions   |
| Net Sales      | Final sales value         |
| Total Sales    | Overall sales amount      |
| Total Ad Spend | Advertisement expenditure |
| Order Count    | Number of orders          |
| Return Amount  | Returned items/amount     |

Additional engineered features:

* Season
* Month
* Year

---

## Technologies Used

### Programming & Analysis

* Python
* Jupyter Notebook
* Pandas
* NumPy

### Visualization

* Matplotlib
* Seaborn
* Power BI

### Machine Learning

* Scikit-Learn

### Models Implemented

* Linear Regression
* Random Forest Regressor

---

## Project Workflow

1. Data Collection
2. Data Cleaning
3. Missing Value Handling
4. Date Conversion
5. Feature Engineering
6. Exploratory Data Analysis (EDA)
7. Data Encoding
8. Train-Test Split
9. Model Training
10. Model Evaluation
11. Sales Prediction
12. Power BI Dashboard Creation

---

## Exploratory Data Analysis

The following analyses were performed:

* Brand-wise Sales Analysis
* Sales Trend Analysis
* Seasonal Sales Analysis
* Country-wise Sales Analysis
* Advertisement Spending vs Sales
* Correlation Heatmap
* KPI Analysis

---

## Machine Learning Models

### Linear Regression

Used as the primary regression model for sales prediction.

### Random Forest Regressor

Implemented for performance comparison.

---

## Model Evaluation

Evaluation Metrics:

* Mean Absolute Error (MAE)
* R² Score

### Results

| Model                   | R² Score |
| ----------------------- | -------- |
| Linear Regression       | 0.94     |
| Random Forest Regressor | 0.83     |

Linear Regression achieved the best performance and was selected as the final prediction model.

---

## Power BI Dashboard Features

### Executive Dashboard

* Total Sales KPI
* Total Orders KPI
* Total Advertisement Spend KPI
* Average Sales KPI

### Business Analytics

* Brand-wise Sales Analysis
* Seasonal Sales Analysis
* Country-wise Sales Analysis
* Sales Trend Visualization
* Interactive Filters

---

## Future Enhancements

* Streamlit Web Application
* Sales Forecasting using Time Series Models
* Advanced Feature Engineering
* Deployment on Cloud Platforms
* Interactive Prediction Dashboard

---

## Project Structure

SalesPredictionSystem/

├── Sales_Prediction_System.ipynb

├── Brand_Sales_AdSpend_Data.csv

├── sales_prediction_model.pkl

├── brand_encoder.pkl

├── location_encoder.pkl

├── season_encoder.pkl

├── PowerBI_Dashboard.pbix

├── requirements.txt

└── README.md

---

## Author

Developed as part of a Data Science Internship Project focusing on Machine Learning, Data Analytics, and Business Intelligence.
