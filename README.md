# DecodeLabs Internship - Project 1: Data Cleaning & Preparation

## 📌 Project Overview
In data analytics, 80% of the work is spent on cleaning and wrangling, while only 20% goes into modeling and analysis. This project serves as the foundational phase of my Data Analytics internship at **DecodeLabs (Batch 2026)**. 

The primary goal was to take a raw, messy dataset and transform it into a "Gold Standard" source of truth by enforcing strict **Data Integrity** standards. Before driving any business decisions or building dashboards, ensuring data accuracy is paramount.

---

## 🛠️ Tech Stack & Skills
* **Language:** Python
* **Library:** Pandas
* **Concepts Applied:** Strategic Imputation, Data Integrity Auditing, Format Standardization, Statistical Validation.

---

## 🏗️ Architecture of Data Integrity (Core Phases)

### 🧩 Phase 1: Strategic Imputation (Handling Gaps)
* **Problem:** Missing values found in the dataset (e.g., 309 missing values in `CouponCode`).
* **Solution:** Avoided dangerous *Listwise Deletion* (which reduces statistical power). Categorical missing data was filled with a standard default (`"No_Coupon"`).
* **Advanced Imputation:** Engineered a robust pipeline to handle missing numeric values (`UnitPrice`, `Quantity`) by dynamically calculating and filling them with the **Median** relative to each specific product group using `groupby().transform()`.

### 🛡️ Phase 2: The Integrity Audit (One Truth, One Record)
* **Problem:** Inflated transaction counts due to duplicate records.
* **Solution:** Audited the `OrderID` column to ensure every transaction identifier is truly unique. Successfully eliminated duplicate rows using `drop_duplicates()`, achieving the strict project target of **Zero duplicate IDs**.

### 🗣️ Phase 3: Speak One Language (Standardization)
* **Format Alignment:** Converted all transaction dates into the global **ISO 8601** format (`YYYY-MM-DD`), achieving **Zero incorrectly formatted dates**.
* **Text Scrubbing:** Cleaned text columns by stripping leading/trailing whitespaces and formatting them into `Title Case`.
* **Precision Control:** Rounded all financial metrics (`UnitPrice`, `TotalPrice`) to **2 decimal places** and filtered out any logical anomalies (negative numbers or zeros in quantities).

---

## 📊 The Change Log (Accountability Artifact)

To ensure full accountability and visibility for stakeholders, every single modification made to the raw data was meticulously documented in the artifact log below:

| Change ID | Description | Impact | Status |
| :--- | :--- | :--- | :--- |
| **CR001** | Imputed missing values in `CouponCode` with `"No_Coupon"`. | Preserved data completeness and prevented the loss of 309 rows. | **Resolved** |
| **CR002** | Imputed potential missing numeric gaps using Product-based **Median**. | Maintained statistical power and avoided data distortion. | **Resolved** |
| **CR003** | Eliminated duplicate rows based on `OrderID`. | Achieved **Zero duplicate IDs**, removing inflated transaction counts. | **Resolved** |
| **CR004** | Standardized transaction dates to ISO 8601 (`YYYY-MM-DD`). | Achieved compliance with **Zero incorrectly formatted dates**. | **Resolved** |
| **CR005** | Applied Text Trim/Title Case and rounded financial metrics to **2 decimals**. | Enforced a unified data structure ready for downstream BI tools. | **Resolved** |

---

## 🚀 How to Run
1. Clone this repository.
2. Ensure you have pandas installed: `pip install pandas openpyxl`
3. Place your `Dataset for Data Analytics.xlsx` in the root folder.
4. Run the cleaning script: `python clean_data.py`
5. The verified, clean dataset will be exported as `cleaned_dataset.xlsx`.