import sqlite3
import pandas as pd

def load_to_database(df):
    conn = sqlite3.connect("data/earthquakes.db")
    df.to_sql("earthquakes", conn, if_exists="replace", index=False)
    print("Data loaded to database")
    conn.close()
    return conn

if __name__ == "__main__":
    from fetch import fetch_earthquake_data
    from transform import transform_data
    df = fetch_earthquake_data()
    df = transform_data(df)
    load_to_database(df)