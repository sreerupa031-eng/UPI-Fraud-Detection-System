# UPI Fraud Detection and Analytics Dashboard

![Dashboard](dashboard_preview.png)

📊 [**Open the full interactive Power BI Dashboard**](dashboard.pbix) *(requires Power BI Desktop)*

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-red?logo=streamlit)
![Power BI](https://img.shields.io/badge/PowerBI-Dashboard-yellow?logo=powerbi)
![SQL](https://img.shields.io/badge/SQL-Database-orange)
![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-ML-red)
![Pandas](https://img.shields.io/badge/Pandas-DataAnalysis-blue)
![Git](https://img.shields.io/badge/Git-VersionControl-red)

---

## Project Overview

This project detects fraudulent UPI transactions using Machine Learning and Data Analytics.

It combines a full pipeline — data cleaning, feature engineering, model training, SQL analysis, an interactive Power BI dashboard, and a live Streamlit web app — to analyze over **285,000 transactions** and flag suspicious activity in real time.

---

## Project Highlights

- Analyzed **284,807** transactions, of which 492 (0.17%) are fraudulent
- Built a Random Forest fraud detection model, balanced with SMOTE for the severe class imbalance
- Developed a live, interactive **Streamlit web app** where a transaction can be entered and checked for fraud instantly
- Built a custom **Power BI dashboard** with KPIs, breakdowns by merchant/city/app/hour, and interactive slicers
- Performed SQL-based analysis on a transaction database
- Published the complete project on GitHub, with the large dashboard file tracked via Git LFS

---

## Features

✔ Data Cleaning & Preprocessing
✔ Feature Engineering
✔ Fraud Detection Model (Random Forest + SMOTE)
✔ SQL Analysis
✔ Live Streamlit Web App for real-time predictions
✔ Interactive Power BI Dashboard
✔ Fraud Insights & Visualizations

---

## Web App

The Streamlit app (`app.py`) lets you enter a transaction — amount, UPI app, city, merchant, hour, and risk score — and get an instant fraud prediction with a confidence score, using the trained model.

Run it locally with:
```bash
streamlit run app.py
```

### Live Demo

![Streamlit Fraud Detection Demo](streamlit_demo.png)

Example: a transaction tested against a known fraud pattern, correctly flagged with 64% confidence.

---

## Dashboard

The Power BI dashboard includes:

* Total Transactions
* Total Fraud Transactions
* Fraud Percentage
* Average Transaction Amount
* Fraud by City
* Fraud by Merchant
* Fraud by UPI App
* Fraud by Hour
* Interactive Filters (City, UPI App, Merchant)

---

## Key Results

| Metric | Value |
|--------|------:|
| Total Transactions | 284,807 |
| Fraud Transactions | 492 |
| Fraud Percentage | 0.17% |
| Average Transaction Amount | ₹88.35 |
| Model Accuracy | 99.94% |
| Fraud Precision | 0.92 |
| Fraud Recall | 0.71 |

---

## Technologies Used

* Python
* Pandas / NumPy
* Scikit-Learn / Imbalanced-learn (SMOTE)
* Streamlit
* SQL (SQLite)
* Power BI
* Git / Git LFS / GitHub

---

## Project Structure

```text
UPI-Fraud-Detection-System/
│
├── app.py                     # Streamlit web app
├── src/                       # Data pipeline & model training scripts
├── sql/                       # SQLite database & analysis queries
├── data/                      # Raw and processed datasets
├── models/                    # Trained model files
├── dashboard.pbix             # Power BI dashboard
├── dashboard.png              # Dashboard preview image
├── requirements.txt
└── README.md
```

---

## How to Run

1. Clone the repository and set up a virtual environment
2. Install dependencies: `pip install -r requirements.txt`
3. Download the dataset and place it at `data/raw/creditcard.csv`
4. Run the pipeline in order:
```bash
   python src/eda.py
   python src/data_transformation.py
   python src/feature_engineering.py
   python src/train_model.py
   python src/predict.py
```
5. Launch the web app: `streamlit run app.py`
6. Open `dashboard.pbix` in Power BI Desktop to view the dashboard

---

## Future Improvements

* Deploy the Streamlit app to the cloud (Streamlit Community Cloud / Render)
* Real-time transaction stream integration
* Deep learning-based fraud detection
* API endpoint for third-party integration

---

If you found this project useful, consider starring the repository.