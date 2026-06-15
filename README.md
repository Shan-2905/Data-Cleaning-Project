# 🧹 Data Cleaning Project

## 📌 Oasis Infobyte Data Analytics Internship

### 📖 Project Overview

This project was completed as part of the **Oasis Infobyte Data Analytics Internship**. The objective is to clean and preprocess the **Airbnb New York City 2019** dataset by identifying and handling missing values, checking for duplicate records, and improving the overall quality of the data for further analysis.

---

## 🎯 Objectives

* Load and inspect the dataset.
* Identify missing values.
* Handle incomplete data appropriately.
* Check and remove duplicate records.
* Convert data into suitable formats.
* Save a cleaned version of the dataset.

---

## 📂 Dataset Information

* **Dataset Name:** AB_NYC_2019.csv
* **Total Records:** 48,895
* **Total Columns:** 16

The dataset contains Airbnb listing information such as property names, hosts, locations, prices, reviews, and availability.

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy

---

## 🔄 Data Cleaning Process

The following steps were performed:

1. Imported the dataset using Pandas.
2. Examined the dataset structure and column information.
3. Identified missing values.
4. Filled missing values in:

   * `name` → `"Unknown"`
   * `host_name` → `"Unknown"`
   * `reviews_per_month` → `0`
5. Converted `last_review` to datetime format.
6. Checked for duplicate records.
7. Saved the cleaned dataset as `cleaned_AB_NYC_2019.csv`.

---

## 📁 Project Structure

```text
Data-Cleaning-Project/
│
├── dataset/
│   └── AB_NYC_2019.csv
│
├── images/
│
├── cleaned_AB_NYC_2019.csv
│
├── main.py
│
├── README.md
│
└── requirements.txt
```

---

## ▶️ How to Run the Project

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Navigate to the project folder

```bash
cd Data-Cleaning-Project
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the program

```bash
python main.py
```

---

## 📤 Output

After successful execution, the cleaned dataset is generated as:

```text
cleaned_AB_NYC_2019.csv
```

---

## ✅ Conclusion

This project demonstrates essential data cleaning techniques such as handling missing values, checking duplicates, and preparing raw data for further analysis. Proper data preprocessing improves the reliability and quality of future analytics and machine learning tasks.

---

## 👨‍💻 Author

**Santhosh**

Completed as part of the **Oasis Infobyte Data Analytics Internship**.
