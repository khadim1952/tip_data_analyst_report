import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create images folder
os.makedirs("images", exist_ok=True)

# Load dataset
df = sns.load_dataset('tips')

# Numerical and categorical columns
numerical_columns = df.select_dtypes(include=['float64', 'int64']).columns
categorical_columns = df.select_dtypes(include=['category', 'object']).columns

# Histograms
for col in numerical_columns:
    plt.figure(figsize=(6, 4))
    df[col].hist(bins=10, color='skyblue')
    plt.title(f"Histogram of {col}")
    plt.savefig(f"images/histogram_{col}.png", dpi=300, bbox_inches="tight")
    plt.close()

# Boxplots
for col in numerical_columns:
    plt.figure(figsize=(6, 4))
    sns.boxplot(data=df, x=col, color='lightgreen')
    plt.title(f"Boxplot of {col}")
    plt.savefig(f"images/boxplot_{col}.png", dpi=300, bbox_inches="tight")
    plt.close()

# Bar plots
for cat_col in categorical_columns:
    for num_col in numerical_columns:
        plt.figure(figsize=(8, 5))
        sns.barplot(data=df, x=cat_col, y=num_col, ci=None, palette='viridis')
        plt.title(f"{num_col} by {cat_col}")
        plt.savefig(f"images/barplot_{num_col}_by_{cat_col}.png", dpi=300, bbox_inches="tight")
        plt.close()

# Violin plots
for cat_col in categorical_columns:
    for num_col in numerical_columns:
        plt.figure(figsize=(8, 5))
        sns.violinplot(data=df, x=cat_col, y=num_col, palette='muted')
        plt.title(f"{num_col} distribution by {cat_col}")
        plt.savefig(f"images/violinplot_{num_col}_by_{cat_col}.png", dpi=300, bbox_inches="tight")
        plt.close()

# Pairwise scatter plots
sns.pairplot(df, diag_kind='kde', corner=True)
plt.savefig("images/pairwise_scatter_plots.png", dpi=300, bbox_inches="tight")
plt.close()

# Correlation heatmap
plt.figure(figsize=(8, 6))
numeric_df = df.select_dtypes(include=['float64', 'int64'])
correlation_matrix = numeric_df.corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f")
plt.title("Correlation Heatmap")
plt.savefig("images/correlation_heatmap.png", dpi=300, bbox_inches="tight")
plt.close()
