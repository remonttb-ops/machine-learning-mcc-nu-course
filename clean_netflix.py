import pandas as pd
import numpy as np

# 1. Load the raw dataset
df = pd.read_csv("netflix_titles.csv")
print("Raw shape:", df.shape)
print("Missing values before:\n", df.isnull().sum()[df.isnull().sum() > 0])

# 2. Work on a copy and drop irrelevant free-text column
clean_df = df.copy()
clean_df = clean_df.drop(columns=["description"])

# 3. Fix the 3 rows where duration was stored in 'rating'
shifted = clean_df["duration"].isna() & clean_df["rating"].fillna("").str.contains("min", case=False)
clean_df.loc[shifted, "duration"] = clean_df.loc[shifted, "rating"]
clean_df.loc[shifted, "rating"] = np.nan

# 4. Handle missing values
for col in ["director", "cast", "country", "rating"]:
    clean_df[col] = clean_df[col].fillna("Unknown")

clean_df = clean_df.dropna(subset=["date_added"]).copy()

# 5. Strip extra spaces and stray commas in country
for col in clean_df.select_dtypes(include="object").columns:
    clean_df[col] = clean_df[col].str.strip()

clean_df["country"] = clean_df["country"].str.strip(", ")

# 6. Remove hidden duplicate (same metadata excluding show_id)
check_cols = [c for c in clean_df.columns if c != "show_id"]
clean_df = clean_df.drop_duplicates(subset=check_cols, keep="first").copy()

# 7. Fix date_added type and split mixed-unit duration column
clean_df["date_added"] = pd.to_datetime(clean_df["date_added"], format="%B %d, %Y")
clean_df["duration_value"] = clean_df["duration"].str.split().str[0].astype(int)
clean_df["duration_unit"] = clean_df["duration"].str.split().str[1].replace({"Seasons": "Season"})

# 8. Check IQR outliers in release_year (retained as valid older titles)
q1 = clean_df["release_year"].quantile(0.25)
q3 = clean_df["release_year"].quantile(0.75)
iqr = q3 - q1
outliers = clean_df[(clean_df["release_year"] < q1 - 1.5 * iqr) | (clean_df["release_year"] > q3 + 1.5 * iqr)]
print(f"\nRelease year IQR bounds: {q1 - 1.5 * iqr} to {q3 + 1.5 * iqr} ({len(outliers)} retained)")

# 9. Validate and export
print("Cleaned shape:", clean_df.shape)
print("Remaining missing values:", int(clean_df.isnull().sum().sum()))
print("Remaining duplicates:", int(clean_df.duplicated().sum()))

clean_df.to_csv("netflix_titles_cleaned.csv", index=False)
print("Saved netflix_titles_cleaned.csv")
