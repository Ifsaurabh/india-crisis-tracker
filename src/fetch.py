import requests
import pandas as pd

def fetch_earthquake_data():
    url = "https://earthquake.usgs.gov/fdsnws/event/1/query"

    params = {
        "format": "geojson",
        "starttime": "2023-01-01",
        "endtime": "2024-12-31",
        "minmagnitude": 4.0,
        "latitude": 20.5937,
        "longitude": 78.9629,
        "maxradiuskm": 2000
    }

    response = requests.get(url, params=params)
    data = response.json()

    earthquakes = []
    for feature in data["features"]:
        props = feature["properties"]
        coords = feature["geometry"]["coordinates"]
        earthquakes.append({
            "place": props["place"],
            "magnitude": props["mag"],
            "time": pd.to_datetime(props["time"], unit="ms", utc=True),
            "longitude": coords[0],
            "latitude": coords[1],
            "depth_km": coords[2]
        })

    df = pd.DataFrame(earthquakes)
    df.to_csv("data/earthquakes_raw.csv", index=False)
    print(f"Fetched {len(df)} earthquakes")
    return df

if __name__ == "__main__":
    fetch_earthquake_data()