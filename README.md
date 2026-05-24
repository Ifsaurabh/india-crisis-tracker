# India Crisis Tracker — Earthquake Analysis

A data pipeline that fetches, cleans, analyzes and visualizes 
earthquake data across South and Central Asia (2023-2024).

## Key Findings
- 965 earthquakes recorded across the region in 2023-2024
- Afghanistan was the most affected country with 316 earthquakes
- October 2023 was the most active month with 64 earthquakes
- 68% of earthquakes were Light magnitude (4.0-4.5)
- Only 1 Major earthquake (6.5+) recorded in the entire dataset
- 2023 was more active than 2024 overall

## Tech Stack
- Python, Pandas
- USGS Earthquake API
- SQLite, SQL window functions, CTEs
- Matplotlib, Seaborn

## Project Structure
src/
├── fetch.py        # pulls data from USGS API
├── transform.py    # cleans and enriches data
├── database.py     # stores in SQLite
└── report.py       # generates summary and charts
data/               # all outputs saved here

## How to Run
```bash
pip install -r requirements.txt
python src/fetch.py
python src/transform.py
python src/database.py
python src/report.py