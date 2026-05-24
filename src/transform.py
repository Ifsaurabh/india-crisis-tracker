import pandas as pd

def transform_data(df):
    df["time"] = pd.to_datetime(df["time"], utc=True)
    df["month"] = df["time"].dt.month
    df["year"] = df["time"].dt.year
    df["hour"] = df["time"].dt.hour

    def magnitude_category(mag):
        if mag < 4.5:
            return "Light"
        elif mag < 5.5:
            return "Moderate"
        elif mag < 6.5:
            return "Strong"
        else:
            return "Major"

    def extract_country(place):
        if "," in place:
            return place.split(",")[-1].strip()
        return "Unknown"

    def extract_distance(place):
        if "km" in place:
            try:
                return float(place.split("km")[0].strip())
            except:
                return None
        return None

    df["category"] = df["magnitude"].apply(magnitude_category)
    df["country"] = df["place"].apply(extract_country)
    df["distance_km"] = df["place"].apply(extract_distance)

    df.to_csv("data/earthquakes_clean.csv", index=False)
    print(f"Transformed {len(df)} rows")
    return df

if __name__ == "__main__":
    from fetch import fetch_earthquake_data
    df = fetch_earthquake_data()
    transform_data(df)