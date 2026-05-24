import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def generate_report():
    conn = sqlite3.connect("data/earthquakes.db")

    # summary table
    summary = pd.read_sql("""
        SELECT country, COUNT(*) as total, ROUND(AVG(magnitude), 2) as avg_magnitude
        FROM earthquakes
        GROUP BY country
        ORDER BY total DESC
    """, conn)

    # activity level with CASE WHEN
    activity = pd.read_sql("""
        WITH counts AS (
            SELECT country, COUNT(*) as total
            FROM earthquakes
            GROUP BY country
        )
        SELECT country, total,
            CASE
                WHEN total > 100 THEN 'High'
                WHEN total >= 50 AND total <= 100 THEN 'Medium'
                ELSE 'Low'
            END as activity_level
        FROM counts
        ORDER BY total DESC
    """, conn)

    # save reports
    summary.to_csv("data/summary_report.csv", index=False)
    activity.to_csv("data/activity_report.csv", index=False)
    print("Reports saved")

    # charts
    monthly = pd.read_sql("""
        SELECT year, month, COUNT(*) as total
        FROM earthquakes
        GROUP BY year, month
    """, conn)

    plt.figure(figsize=(12, 5))
    sns.lineplot(data=monthly, x="month", y="total", hue="year")
    plt.title("Monthly Earthquake Activity 2023 vs 2024")
    plt.xlabel("Month")
    plt.ylabel("Total Earthquakes")
    plt.savefig("data/monthly_trend.png")
    print("Chart saved")

    conn.close()

if __name__ == "__main__":
    generate_report()