import pandas as pd

# Load the dataset using pandas.
df = pd.read_excel('Dataset for Data Analytics.xlsx')

# Make a backup copy
df_original = df.copy()

# Display the first rows.
print(df.head())
print("="*60)

print(df.describe())
print("="*60)

# Check column names and data types.
print(df.info())
print("="*60)

#Check if there are missing values in the dataset.
print("Missing values before cleaning:\n", df.isnull().sum())
print("="*60)


# ==========================================
# PHASE 1: STRATEGIC IMPUTATION
# ==========================================
df['CouponCode']= df['CouponCode'].fillna("No_Coupon")
assert df['CouponCode'].isnull().sum() == 0

df['UnitPrice'] = df['UnitPrice'].fillna(df.groupby('Product')['UnitPrice'].transform('median'))
assert df['UnitPrice'].isnull().sum() == 0

df['Quantity'] = df['Quantity'].fillna(df.groupby('Product')['Quantity'].transform('median'))
assert df['Quantity'].isnull().sum() == 0


# ==========================================
# PHASE 2: THE INTEGRITY AUDIT
# ==========================================
print("Duplicate rows:", df.duplicated("OrderID").sum())
df = df.drop_duplicates(subset=['OrderID'], keep='first')
assert df.duplicated("OrderID").sum() == 0, "There are still duplicate IDs!"


# ==========================================
#PHASE 3: SPEAK ONE LANGUAGE
# ==========================================
assert (df['Quantity'] > 0).all()
assert (df['UnitPrice'] > 0).all()
assert (df['ItemsInCart'] > 0).all()

df['UnitPrice'] = df['UnitPrice'].round(2)
df['TotalPrice'] = (df['Quantity'] * df['UnitPrice']).round(2)
assert (df['TotalPrice'] == (df['Quantity'] * df['UnitPrice']).round(2)).all()

df['Date'] = pd.to_datetime(df['Date']).dt.strftime('%Y-%m-%d')

for col in df.select_dtypes(include=['object']).columns:
    df[col] = df[col].astype(str).str.strip()


# ==========================================
# FINAL EXPORT
# ==========================================
print("="*60)
print("Data Cleaned Successfully according to DecodeLabs standards!")
print("Total records preserved:", len(df))

# Export data
df.to_excel("cleaned_dataset.xlsx", index=False)