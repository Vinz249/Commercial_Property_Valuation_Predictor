# **Commercial_Property_Valuation_Predictor**

Developed a **Machine Learning solution** to support the **commercial property valuation process** for **government taxation purposes in Ireland**.  

## **Problem**
In Ireland, the valuation of every **non-residential (commercial) property** is carried out by the government to determine the **commercial rates** that businesses are required to pay. This process is managed by the **Valuation Office of Ireland (VOI)** and involves extensive **annual audits**, resulting in an official **Commercial Valuation** metric for each property.

The current valuation process is **highly time- and effort-intensive**. It relies on multiple **domain-specific factors** such as **property location, size, category, and local economic conditions**, and often requires **physical inspections** by **subject-matter experts**. As a result, the workflow is **resource-heavy** and difficult to **scale efficiently**.

This project proposes a **machine learning–based system** to estimate **commercial property valuations** using **structured property attributes** such as **floor area, property category, location information, and Net Annual Value (NAV)**. The objective is **not to replace human auditors or valuation experts**, but to **support them** by providing an **early-stage valuation estimate**. Such a system can help **identify potential outliers**, **prioritize inspections**, and make the overall auditing workflow more **efficient and data-driven**.  

## **Dataset**

The dataset used in this project is sourced from the **Valuation Office Ireland (VOI)** and is publicly available via the Irish government’s **open data portal (data.gov.ie)**. It is published by **Tailte Éireann**, the government body responsible for **property mapping and valuation in Ireland**.

The data is extracted from the **VOI API** and provided in **CSV format**, containing approximately **48,000 commercial property records**. Each row represents a **property unit at a specific floor level**, while the columns capture a range of **structural, usage-based, and location-specific attributes**.

The **target variable** is the **rateable valuation**, which represents the **official commercial valuation** assigned by the VOI and is used for **taxation purposes**.

### **Feature Overview**

The dataset contains a mix of **numerical** and **categorical** features, including:

- **Property features:** floor area, floor level, car parking availability, etc.  
- **Usage features:** property usage categories and classification types  
- **Location features:** county, Eircode, and other geographic identifiers  

Due to the size of the full dataset (**~20 MB**), the complete raw data is **not included** in this repository. A **smaller representative sample** is provided to ensure **reproducibility**, and instructions to access the **full dataset** are included below.

### 📌 **Dataset link**
https://data.gov.ie/dataset/valuation-office-api/resource/cf9e03b7-8eeb-4de9-af00-653ae9062352  

## **Data Cleaning & Preprocessing**

### **Missing Values & Duplicates**

The dataset exhibited varying levels of **missing values** across features, ranging from **<10% to >70%** in some columns. Different strategies were applied based on **feature relevance**:

- Columns such as **Address 1, Address 2, and Eircode** had minimal missing values and were handled by **dropping affected rows**.  
- Columns with **very high missing rates** (e.g., **Address 3, Address 4**) were **removed entirely** due to limited contribution to model performance.  
- Only **three duplicate records** were identified and removed without affecting **data integrity**.

### **Text Standardization**

All **text-based columns** were standardized by:

- **Stripping unnecessary whitespace**  
- **Replacing spaces with underscores (_)**  

This ensured **consistent feature naming** and prevented **downstream parsing errors**.

### **Invalid Values**

Numerical features were inspected for **invalid values**. A small number of **negative values** (~200–300 rows) were found in features such as **area, NAV, and valuation**, which are **physically impossible** in this domain. These records were treated as **corrupted** and removed.

### **Outlier Analysis**

Outlier detection was performed using the **Interquartile Range (IQR)** method. Features such as **area, valuation, and car park capacity** showed approximately **10–15% extreme values**.

After **manual inspection**, these were confirmed to be **legitimate large commercial properties**, and were therefore **retained** to preserve **real-world variability**.

## **Feature Engineering & Transformation**

### **Encoding Categorical Features**

- **Property category** (12 unordered values) → **One-hot encoding**  
- **Usage type** (781 unique values) → **Target encoding**  
- **Floor level** → **Domain-based normalization**  

### **Capping & Log Transformation**

Highly skewed numerical features (**valuation, area, car park, additional items**) were handled by:

- **Upper-bound capping**  
- **Log1p transformation**  

This reduced skewness while preserving **high-value signals**.

## **Modeling**

### **Data Splitting & Cross-Validation**

- Final dataset: **46,441 rows**, **17 features**, **1 target**  
- **70% training / 30% testing split**  
- **Stratified 10-fold cross-validation**  
- **Standard scaling** applied where required  

### **Models Implemented**

- **Linear Regression** – baseline model  
- **Random Forest Regressor** – ensemble model (100 estimators, max depth 20)  
- **Neural Network** – 3 hidden layers (128, 64, 32) with **early stopping**  

### **Evaluation Metrics**

- **Root Mean Squared Error (RMSE)**  
- **Cross-validation standard deviation**  

RMSE was chosen for its ability to **penalize large errors** and provide **interpretable error magnitudes**.

## **Conclusion**

This project demonstrates how **machine learning** can support the **government-led commercial property valuation process in Ireland**. Multiple regression models were trained using **structured property features** to estimate valuations traditionally derived through **manual audits**.

- **Linear Regression:** R² = **0.67**  
- **Random Forest Regressor:** R² = **0.79**, RMSE = **120,282**  
- **Neural Network:** R² ≈ **0.76**

Feature selection did not significantly improve performance, indicating that **ensemble and neural models** effectively leverage **weak correlations** across the full feature set.

This system is **not intended to replace valuation experts**, but to act as an **early-stage decision-support tool** that improves **efficiency**, **prioritization**, and **anomaly detection**.

## **Future Work**

- Incorporate **temporal data** to capture market trends  
- Experiment with **gradient boosting models** (XGBoost, LightGBM)  
- Introduce **geospatial features** for richer location modeling  
- Explore **uncertainty estimation** for anomaly detection  
