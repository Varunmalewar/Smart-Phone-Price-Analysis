# Smartphone Market Analysis — India (2026)

An end-to-end data science project where I scraped 980+ smartphone listings from Smartprix, cleaned the raw data through two rounds of preprocessing, and performed exploratory data analysis to uncover pricing, specification, and brand trends in the Indian smartphone market.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Live App](#live-app)
- [Key Highlights](#key-highlights)
- [Project Structure](#project-structure)
- [Dataset Description](#dataset-description)
- [Tech Stack](#tech-stack)
- [Getting Started](#getting-started)
- [Pipeline Walkthrough](#pipeline-walkthrough)
- [Key Insights from EDA](#key-insights-from-eda)
- [Future Scope](#future-scope)
- [Author](#author)

---

## Project Overview

India's smartphone market is one of the most competitive in the world, with hundreds of models fighting for attention across every price segment. I built this project to collect real-world data and dig into questions like:

- Which brands dominate specific price ranges?
- How do specs like RAM, battery capacity, and processor type relate to price and consumer ratings?
- What is the current adoption rate of 5G, NFC, and fast charging across different brands and price tiers?
- Are there any hidden patterns that separate highly-rated phones from the rest?

The entire pipeline — scraping, cleaning, and analysis — is documented in the notebooks so anyone can follow along or extend the work.

---

## Live App

Explore the interactive Streamlit app here:

https://varunmalewar-smartphone-eda-app-lbnav3.streamlit.app/

---

## Key Highlights

| Metric             | Value                                                               |
| ------------------ | ------------------------------------------------------------------- |
| Phones Scraped     | 980+                                                                |
| Data Source        | [Smartprix.com](https://www.smartprix.com/mobiles)                  |
| Features Extracted | 24 (price, rating, processor, RAM, battery, camera, display, etc.)  |
| Cleaning Rounds    | 2 (handling nulls, outliers, type conversions, feature engineering) |
| Analysis           | Univariate, bivariate, and multivariate EDA with visualisations     |

---

## Project Structure

```
Project/
│
├── webscraping smartprix/              # Stage 1 — Data Collection
│   ├── smartprixloadmore.py            # Selenium scraper with anti-detection
│   └── smartphones - smartphones.csv   # Raw scraped dataset
│
├── Data Cleaning/                      # Stage 2 — Data Preprocessing
│   ├── data_cleaning_smartphone.ipynb          # Round 1 cleaning
│   ├── data_cleaning_round_2_smartphones.ipynb # Round 2 cleaning
│   ├── smartphone_cleaned_v3.csv               # Cleaned output (v3)
│   └── smartphone_cleaned_v5.csv               # Final cleaned output (v5)
│
├── Analysis/                           # Stage 3 — Exploratory Data Analysis
│   └── eda_on_smartphone_dataset.ipynb # Full EDA notebook
│
└── README.md
```

---

## Dataset Description

The final cleaned dataset (`smartphone_cleaned_v5.csv`) contains **980 rows and 24 columns**:

| #   | Feature                                       | Description                                  |
| --- | --------------------------------------------- | -------------------------------------------- |
| 1   | `brand_name`                                  | Manufacturer (e.g. Samsung, OnePlus, Xiaomi) |
| 2   | `model`                                       | Full model name                              |
| 3   | `price`                                       | Price in INR                                 |
| 4   | `rating`                                      | Smartprix rating (out of 100)                |
| 5   | `has_5g`                                      | Whether the phone supports 5G                |
| 6   | `has_nfc`                                     | Whether the phone supports NFC               |
| 7   | `has_ir_blaster`                              | Whether an IR blaster is present             |
| 8   | `processor_brand`                             | Chipset brand (Snapdragon, MediaTek, etc.)   |
| 9   | `processor_speed`                             | Clock speed in GHz                           |
| 10  | `num_cores`                                   | Number of CPU cores                          |
| 11  | `battery_capacity`                            | Battery size in mAh                          |
| 12  | `fast_charging_available`                     | Whether fast charging is supported           |
| 13  | `fast_charging`                               | Fast charging wattage in watts               |
| 14  | `ram_capacity`                                | RAM in GB                                    |
| 15  | `internal_memory`                             | Internal storage in GB                       |
| 16  | `screen_size`                                 | Display size in inches                       |
| 17  | `refresh_rate`                                | Display refresh rate in Hz                   |
| 18  | `resolution`                                  | Screen resolution                            |
| 19  | `num_rear_cameras`                            | Number of rear cameras                       |
| 20  | `num_front_cameras`                           | Number of front cameras                      |
| 21  | `os`                                          | Operating system                             |
| 22  | `primary_camera_rear`                         | Main rear camera in megapixels               |
| 23  | `primary_camera_front`                        | Main front camera in megapixels              |
| 24  | `extended_memory_available` / `extended_upto` | Expandable storage info                      |

---

## Tech Stack

| Tool / Library       | Purpose                              |
| -------------------- | ------------------------------------ |
| Python 3             | Core language                        |
| Selenium             | Web scraping with browser automation |
| Pandas               | Data manipulation and cleaning       |
| NumPy                | Numerical operations                 |
| Matplotlib / Seaborn | Data visualisation                   |
| Google Colab         | Notebook environment                 |

---

## Getting Started

### Prerequisites

```bash
pip install pandas numpy matplotlib seaborn selenium
```

### Running the Scraper

```bash
cd "webscraping smartprix"
python smartprixloadmore.py
```

> **Note:** Requires Google Chrome to be installed. Selenium 4.6+ handles ChromeDriver management automatically.

### Running the Notebooks

Open the notebooks in Jupyter or Google Colab and run them in order:

1. `Data Cleaning/data_cleaning_smartphone.ipynb` — first round of cleaning
2. `Data Cleaning/data_cleaning_round_2_smartphones.ipynb` — second round of cleaning
3. `Analysis/eda_on_smartphone_dataset.ipynb` — full exploratory analysis

---

## Pipeline Walkthrough

```
┌──────────────────┐     ┌──────────────────┐     ┌──────────────────┐
│   WEB SCRAPING   │────>│  DATA CLEANING   │────>│       EDA        │
│                  │     │                  │     │                  │
│  Selenium        │     │  Null handling   │     │  Distributions   │
│  Anti-detection  │     │  Type casting    │     │  Correlations    │
│  Load More loop  │     │  Outlier removal │     │  Brand analysis  │
│  HTML to CSV     │     │  Feature eng.    │     │  Visualisations  │
└──────────────────┘     └──────────────────┘     └──────────────────┘
```

**Stage 1 — Web Scraping**

I used Selenium with stealth settings (custom user-agent, disabled automation flags) to avoid bot detection on Smartprix. The script automatically clicks the "Load More" button until all listings are loaded, then saves the full page source. The raw HTML was later parsed into a structured CSV.

**Stage 2 — Data Cleaning**

The raw data needed significant preprocessing. In the first round I handled missing values, parsed complex string fields like processor names, memory specs, and camera details, and corrected data types. The second round focused on removing duplicates, handling outliers, and standardising categorical values. The final output is `smartphone_cleaned_v5.csv`.

**Stage 3 — Exploratory Data Analysis**

With the cleaned data in hand, I explored distributions of price, rating, battery capacity, and RAM. I then moved into bivariate analysis — price vs. rating, brand vs. price, processor vs. performance — and finally looked at how multiple specs collectively influence pricing and ratings. All findings are documented with charts in the EDA notebook.

---

## Key Insights from EDA

Some of the questions I explored in the analysis:

- **Price distribution** — How are smartphones distributed across budget, mid-range, and premium segments?
- **Brand dominance** — Which brands offer the most models? Which ones target premium vs. budget buyers?
- **5G and fast charging adoption** — How widespread are these features across different price tiers?
- **Battery vs. price** — Do expensive phones always come with bigger batteries?
- **Camera trends** — Are more rear cameras actually correlated with better ratings?
- **RAM and storage sweet spots** — What are the most common configurations at each price point?

> For detailed charts and findings, refer to the [EDA Notebook](Analysis/eda_on_smartphone_dataset.ipynb).

---

## Future Scope

- **Smartphone Price Prediction** — A machine learning model to predict smartphone prices based on specifications is currently in progress and will be added soon.
- **Dashboard Implementation** — An interactive dashboard to visualise the findings and explore the data dynamically is yet to come.

---

## Author

**Varun Malewar**

If you found this project useful, feel free to star the repo!

---

<p align="center">
  <i>Built with Python, Pandas, and Selenium</i>
</p>
