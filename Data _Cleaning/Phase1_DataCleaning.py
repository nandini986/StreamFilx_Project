import pandas as pd
import os

print("StreamFlix Project")
print("Checking CSV Files...")

files = [
    "ratings.csv",
    "reviews.csv",
    "subscribers.csv",
    "titles.csv",
    "watch_history.csv",
    "watchlist.csv"
]

for file in files:
    if os.path.exists(file):
        df = pd.read_csv(file)
        print(file, "->", df.shape)
    else:
        print(file, "Not Found")


        print("\nData Quality Check Started")

for file in files:
    df = pd.read_csv(file)

    print("\nFile:", file)

    print("Missing Values Column-wise:")
    print(df.isnull().sum())

    print("Data Types:")
    print(df.dtypes)

    print("Duplicate Rows:")
    print(df.duplicated().sum())


    print("\nDate Conversion Started")

date_columns = {
    "ratings.csv": ["rating_date"],
    "reviews.csv": ["review_date"],
    "subscribers.csv": ["signup_date", "churn_date"],
    "titles.csv": ["added_date"],
    "watch_history.csv": ["watch_date"],
    "watchlist.csv": ["added_date"]
}

for file, columns in date_columns.items():
    if os.path.exists(file):
        df = pd.read_csv(file)

        for col in columns:
            if col in df.columns:
                df[col] = pd.to_datetime(df[col], errors="coerce")

        print(file, "Date Conversion Completed")

        print("\n--- Watch Duration Outlier Check ---")

watch_df = pd.read_csv("watch_history.csv")

outliers = watch_df[
    watch_df["watch_duration_min"] > watch_df["content_duration_min"]
]

print("Total Outlier Records:", len(outliers))

print("\nOutlier Records:")
print(
    outliers[
        ["watch_id", "watch_duration_min", "content_duration_min"]
    ].head(10)
)

print("\n--- Referential Integrity Check ---")

watch_df = pd.read_csv("watch_history.csv")
subscribers_df = pd.read_csv("subscribers.csv")
titles_df = pd.read_csv("titles.csv")

invalid_subscribers = watch_df[
    ~watch_df["subscriber_id"].isin(subscribers_df["subscriber_id"])
]

invalid_titles = watch_df[
    ~watch_df["title_id"].isin(titles_df["title_id"])
]

print("Invalid Subscriber IDs:", len(invalid_subscribers))
print("Invalid Title IDs:", len(invalid_titles))

print("\n--- Subscriber Date Validation ---")

sub_df = pd.read_csv("subscribers.csv")

sub_df["signup_date"] = pd.to_datetime(
    sub_df["signup_date"], errors="coerce"
)

sub_df["churn_date"] = pd.to_datetime(
    sub_df["churn_date"], errors="coerce"
)

# Check 1: Churn date before signup date
invalid_dates = sub_df[
    (sub_df["churn_date"].notna()) &
    (sub_df["churn_date"] < sub_df["signup_date"])
]

# Check 2: Active subscribers with churn date
active_mismatch = sub_df[
    (sub_df["is_active"] == True) &
    (sub_df["churn_date"].notna())
]

print("Churn Date Before Signup Date:", len(invalid_dates))
print("Active Subscribers With Churn Date:", len(active_mismatch))

print("\n--- Completion Percentage Validation ---")

watch_df = pd.read_csv("watch_history.csv")

watch_df["calculated_pct"] = (
    watch_df["watch_duration_min"] /
    watch_df["content_duration_min"]
) * 100

watch_df["difference"] = abs(
    watch_df["completion_pct"] - watch_df["calculated_pct"]
)

mismatch = watch_df[
    (watch_df["content_duration_min"] > 0) &
    (watch_df["difference"] > 1)
]

print("Completion Percentage Mismatches:", len(mismatch))
print(mismatch[
    ["watch_id", "completion_pct", "calculated_pct"]
].head(10))

print("\n--- Reviews Sentiment Validation ---")

reviews_df = pd.read_csv("reviews.csv")

valid_sentiments = ["Positive", "Neutral", "Negative"]

invalid_sentiments = reviews_df[
    ~reviews_df["sentiment"].isin(valid_sentiments)
]

print("Invalid Sentiment Records:", len(invalid_sentiments))
print("Invalid Sentiment Values:")
print(invalid_sentiments["sentiment"].unique())

print("\n--- Watchlist Referential Integrity Check ---")

watchlist_df = pd.read_csv("watchlist.csv")
subscribers_df = pd.read_csv("subscribers.csv")
titles_df = pd.read_csv("titles.csv")

invalid_watchlist_subs = watchlist_df[
    ~watchlist_df["subscriber_id"].isin(subscribers_df["subscriber_id"])
]

invalid_watchlist_titles = watchlist_df[
    ~watchlist_df["title_id"].isin(titles_df["title_id"])
]

print("Invalid Watchlist Subscriber IDs:", len(invalid_watchlist_subs))
print("Invalid Watchlist Title IDs:", len(invalid_watchlist_titles))

print("\n--- Missing Values Percentage Report ---")

files = [
    "ratings.csv",
    "reviews.csv",
    "subscribers.csv",
    "titles.csv",
    "watch_history.csv",
    "watchlist.csv"
]

for file in files:
    df = pd.read_csv(file)

    print("\nFile:", file)
    missing_count = df.isnull().sum()
    missing_percent = (missing_count / len(df)) * 100

    report = pd.DataFrame({
        "Missing Count": missing_count,
        "Missing Percentage": missing_percent.round(2)
    })

    print(report[report["Missing Count"] > 0])

    duplicate_count = df.duplicated().sum()
    print("Duplicate Rows:", duplicate_count)

    print("\n--- Active Subscribers Tenure Check ---")

sub_df = pd.read_csv("subscribers.csv")

active_subs = sub_df[sub_df["is_active"] == True]

print("Active Subscribers:", len(active_subs))
print("Minimum Tenure (months):", active_subs["tenure_months"].min())