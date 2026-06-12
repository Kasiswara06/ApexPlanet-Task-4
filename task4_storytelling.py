import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import ttest_ind

# -----------------------------
# LOAD DATASET
# -----------------------------

df = pd.read_csv("customer_churn_data.csv")

print("Dataset Loaded Successfully!\n")

# -----------------------------
# DATA STORYTELLING
# -----------------------------

print("========== DATA STORY ==========\n")

total_customers = len(df)

print(f"Total Customers: {total_customers}")

# Churn Analysis
if 'Churn' in df.columns:

    churn_counts = df['Churn'].value_counts()

    print("\nCustomer Churn Distribution:")
    print(churn_counts)

    churn_rate = (churn_counts.get('Yes', 0) / total_customers) * 100

    print(f"\nCustomer Churn Rate: {round(churn_rate,2)}%")

# -----------------------------
# VISUALIZATION
# -----------------------------

if 'Churn' in df.columns:

    churn_counts.plot(kind='bar')

    plt.title("Customer Churn Distribution")
    plt.xlabel("Churn")
    plt.ylabel("Count")

    plt.show()

# -----------------------------
# HYPOTHESIS TESTING
# -----------------------------

print("\n========== HYPOTHESIS TESTING ==========\n")

numeric_cols = df.select_dtypes(include=np.number).columns

if len(numeric_cols) >= 1 and 'Churn' in df.columns:

    column = numeric_cols[0]

    churn_yes = df[df['Churn'] == 'Yes'][column]
    churn_no = df[df['Churn'] == 'No'][column]

    # T-Test
    t_stat, p_value = ttest_ind(
        churn_yes,
        churn_no,
        nan_policy='omit'
    )

    print(f"Testing Column: {column}")

    print(f"T-Statistic: {round(t_stat,4)}")
    print(f"P-Value: {round(p_value,4)}")

    # Interpretation
    if p_value < 0.05:
        print("\nResult: Statistically Significant Difference Found")
    else:
        print("\nResult: No Statistically Significant Difference Found")

# -----------------------------
# BUSINESS CONCLUSION
# -----------------------------

print("\n========== BUSINESS CONCLUSION ==========\n")

print("The analysis helps identify customer behavior patterns,")
print("understand churn trends, and support data-driven decisions.")
print("Statistical testing validates whether observed differences")
print("are significant for business strategy.")

print("\nTask 4 Completed Successfully!")