# Game KPI Data Pipeline

This project demonstrates a simple data pipeline for collecting, processing, and visualizing data using Python.

## Overview

The goal of this project is to simulate a real-world data pipeline:
- Extract data from a public REST API
- Transform and clean the data
- Store it in a database
- Visualize key metrics through a dashboard

## Tech Stack

- Python
- REST API (JSONPlaceholder)
- SQLite
- Streamlit
- Pandas

## Project Structure

src/
- extract.py       -> Fetch data from API
- transform.py     -> Clean and process data
- load.py          -> Store data in SQLite
- run_pipeline.py  -> Run full pipeline
- dashboard.py     -> Display KPIs

## How to Run

1. Install dependencies:
```bash
pip install -r requirements.txt