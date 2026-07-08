# 🏃 Garmin Running Dashboard

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-red)
![SQLite](https://img.shields.io/badge/SQLite-blue)
![Pandas](https://img.shields.io/badge/Pandas-150458)
![License](https://img.shields.io/badge/License-MIT-green)

A Python application that automatically synchronizes Garmin Connect activities, stores them in a SQLite database, performs running analyses, and displays the results through an interactive Streamlit dashboard.

---

## ✨ Features

- 🔄 Synchronize running activities from Garmin Connect
- 💾 Store activities in a SQLite database
- 📊 Compute running statistics
- 📅 Weekly and monthly analysis
- 📈 Interactive visualizations
- 🗺️ Display GPS routes on an interactive map
- 🏆 Personal records
- 🎯 Filter statistics by year or period

---

## 📸 Dashboard

> *(Add screenshots here)*

### Dashboard overview

![Dashboard](images/dashboard.png)

### GPS activity map

![GPS Map](images/gps_map.png)

---

## 📊 Statistics

The dashboard provides:

- Total number of runs
- Total distance
- Average distance
- Average pace
- Average heart rate
- Total elevation gain
- Longest run
- Fastest pace

It also includes:

- Weekly distance
- Weekly pace
- Weekly heart rate
- Weekly elevation gain
- Number of weekly runs
- Monthly distance

---

## 🛠️ Technologies

- Python
- Garmin Connect API
- SQLite
- Pandas
- Matplotlib
- Folium
- Streamlit

---

## 📂 Project structure

```text
garmin-running-dashboard/
│
├── data/
├── src/
│   ├── analysis.py
│   ├── app.py
│   ├── database.py
│   ├── garmin_client.py
│   ├── main.py
│   └── visualization.py
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/tbarbazza/garmin-running-dashboard.git
```

Go to the project

```bash
cd garmin-running-dashboard
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

**Windows**

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```text
GARMIN_EMAIL=your_email@example.com
GARMIN_PASSWORD=your_password
```

---

## ▶️ Usage

Synchronize Garmin activities

```bash
python src/main.py
```

Launch the dashboard

```bash
streamlit run src/app.py
```

---

## 📌 Future improvements

- Interactive Plotly charts
- Training load analysis
- Personal best detection (5K, 10K, Half Marathon)
- Running predictions using Machine Learning
- Automatic synchronization of new Garmin activities
- Docker support

---

## 👤 Author

**Thibault Barbazza**

GitHub: https://github.com/tbarbazza