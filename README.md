# Enterprise Retail Data Warehouse & Analytics

## Project Overview
An end-to-end Enterprise Retail Data Warehouse project built using the Olist Brazilian E-Commerce dataset.

This project demonstrates data engineering, data cleaning, dimensional modelling, ETL pipeline development, and business intelligence reporting.

## Technologies Used
- Python
- Microsoft SQL Server
- SQL
- Power BI
- DAX

## Data Warehouse Architecture

The project follows a three-layer architecture:

1. **Bronze Layer** – Stores raw source data.
2. **Silver Layer** – Cleans and standardizes data.
3. **Gold Layer** – Contains dimensional models and fact tables for analytics.

## Gold Data Model

### Dimension Tables
- DimCustomer
- DimProduct
- DimSeller
- DimDate
- DimPaymentType
- DimOrderStatus

### Fact Tables
- FactOrder
- FactOrderItem
- FactPayment
- FactReview

The Gold layer contains **452,897 records** across its 10 dimension and fact tables.

## Data Quality & Validation
- Duplicate and missing-value analysis
- Data type standardization
- Geolocation deduplication
- Referential integrity validation
- Foreign key relationship checks

## Power BI Dashboard

The report contains 8 analytical pages:

1. Retail Sales Performance
2. Geographic Analysis
3. Product Performance
4. Customer Analysis
5. Payment & Order Analysis
6. Delivery & Logistics
7. Review & Customer Satisfaction
8. Seller Performance

## Key Business Insights
- Revenue and order performance
- Geographic sales distribution
- Product and category performance
- Customer purchasing behaviour
- Payment method analysis
- Delivery performance
- Customer satisfaction
- Seller performance

## Project Objective

To build an industry-oriented retail data warehouse that transforms raw e-commerce data into structured, reliable, and actionable business insights.

## Author
Data Analytics & Data Engineering Portfolio Project

## 📊 Power BI Dashboard Preview

### 1. Retail Sales Performance
![Retail Sales](Dashboard%20png/Retail%20sales.PNG)

### 2. Geographic Analysis
![Geographic](Dashboard%20png/Geographic.PNG)

### 3. Product Performance
![Product](Dashboard%20png/Product%20performance.PNG)

### 4. Customer Analysis
![Customer](Dashboard%20png/Customer.PNG)

### 5. Payment & Order Analysis
![Payment](Dashboard%20png/Payment%20and%20order.PNG)

### 6. Delivery & Logistics
![Delivery](Dashboard%20png/Delivery.PNG)

### 7. Seller Performance
![Seller](Dashboard%20png/Saller%20Performance.PNG)

## 🏗️ Data Warehouse Architecture

![Retail Data Warehouse Architecture](Dashboard%20png/Retail_Data_Warehouse_Architecture.png)
