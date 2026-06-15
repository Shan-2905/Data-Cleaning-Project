# ==========================================
# Oasis Infobyte Internship
# Project: Data Cleaning
# Dataset: AB_NYC_2019.csv
# Author: Santhosh
# ==========================================

# Import required libraries
import pandas as pd
import numpy as np

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("dataset/AB_NYC_2019.csv")

print("=" * 60)
print("DATASET LOADED SUCCESSFULLY")
print("=" * 60)

# -----------------------------
# Display basic information
# -----------------------------
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

# -----------------------------
# Handle Missing Values
# -----------------------------

# Replace missing names
df["name"] = df["name"].fillna("Unknown")

# Replace missing host names
df["host_name"] = df["host_name"].fillna("Unknown")

# Replace missing reviews_per_month with 0
df["reviews_per_month"] = df["reviews_per_month"].fillna(0)

# Convert last_review to datetime
df["last_review"] = pd.to_datetime(df["last_review"])

# -----------------------------
# Remove Duplicate Rows
# -----------------------------
df.drop_duplicates(inplace=True)

# -----------------------------
# Verify Cleaning
# -----------------------------
print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# -----------------------------
# Save Cleaned Dataset
# -----------------------------
df.to_csv("cleaned_AB_NYC_2019.csv", index=False)

print("\nCleaned dataset saved successfully!")