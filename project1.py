# Step 1: Mount Google Drive and locate the dataset automatically
from google.colab import drive
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

drive.mount('/content/drive')

file_name = 'Subhradeep_Mahapatra.xlsx'
file_path = None

# Search inside My Drive so it works regardless of subfolder nesting
for root, dirs, files in os.walk('/content/drive/MyDrive'):
    if file_name in files:
        file_path = os.path.join(root, file_name)
        break

if file_path is None:
    raise FileNotFoundError(
        f"'{file_name}' was not found in your Google Drive. "
        "Please make sure it is uploaded to My Drive."
    )

print("Using file:", file_path)

# Step 2: Load the dataset
df = pd.read_excel(file_path, sheet_name='Data')

print("\n--- Before Cleaning ---")
print("Shape:", df.shape)
print("Duplicate rows:", df.duplicated().sum())
print("Null values per column:\n", df.isnull().sum())

# Step 3: Clean the dataset (drop duplicate rows and null values)
df_clean = df.drop_duplicates().dropna().copy()

print("\n--- After Cleaning ---")
print("Shape:", df_clean.shape)
print("Remaining duplicate rows:", df_clean.duplicated().sum())
print("Remaining null values:\n", df_clean.isnull().sum())

# Set plot style
sns.set_theme(style="whitegrid")

# (1) Box plot of Membership_Fee grouped by Membership_Type
plt.figure(figsize=(8, 5))
sns.boxplot(data=df_clean, x='Membership_Type', y='Membership_Fee',
            hue='Membership_Type', palette='Set2', legend=False)
plt.title('Box Plot of Membership Fee by Membership Type')
plt.xlabel('Membership Type')
plt.ylabel('Membership Fee')
plt.tight_layout()
plt.savefig('plot1_boxplot_membership_fee.png', dpi=150)
plt.show()

# (2) Scatter plot of Calories_Burned (x-axis) vs Age (y-axis)
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df_clean, x='Calories_Burned', y='Age',
                alpha=0.6, color='steelblue')
plt.title('Scatter Plot of Calories Burned vs Age')
plt.xlabel('Calories Burned')
plt.ylabel('Age')
plt.tight_layout()
plt.savefig('plot2_scatter_calories_age.png', dpi=150)
plt.show()

# (3) Strip plot of Age grouped by Membership_Type
plt.figure(figsize=(8, 5))
sns.stripplot(data=df_clean, x='Membership_Type', y='Age',
              hue='Membership_Type', palette='Set1',
              jitter=True, alpha=0.6, legend=False)
plt.title('Strip Plot of Age by Membership Type')
plt.xlabel('Membership Type')
plt.ylabel('Age')
plt.tight_layout()
plt.savefig('plot3_stripplot_age.png', dpi=150)
plt.show()

# (4) Histogram of Calories_Burned
plt.figure(figsize=(8, 5))
sns.histplot(data=df_clean, x='Calories_Burned', bins=25, kde=True, color='teal')
plt.title('Histogram of Calories Burned')
plt.xlabel('Calories Burned')
plt.ylabel('Frequency')
plt.tight_layout()
plt.savefig('plot4_histogram_calories.png', dpi=150)
plt.show()