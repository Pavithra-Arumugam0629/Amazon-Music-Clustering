# 🎵 Amazon Music Clustering

## 📌 Project Overview

This project applies **Unsupervised Machine Learning** techniques to cluster Amazon Music tracks based on their audio features.

The objective is to discover meaningful groups of songs using clustering algorithms and visualize the results through an interactive Streamlit dashboard.

---

## 📂 Project Structure

```
Amazon-Music-Clustering/
│
├── data/
├── models/
├── notebooks/
├── outputs/
│   ├── plots/
│   ├── reports/
│   └── clustered_data.csv
│
├── src/
├── streamlit_app/
│   └── app.py
│
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE
```

---

## 📊 Dataset

- Total Songs: **95,837**
- Features: **24**
- Audio Features Used:
  - Danceability
  - Energy
  - Loudness
  - Speechiness
  - Acousticness
  - Instrumentalness
  - Liveness
  - Valence
  - Tempo
  - Duration

---

## 🤖 Machine Learning Algorithms

### K-Means Clustering
- Elbow Method
- Silhouette Score
- PCA Visualization

### DBSCAN
- Noise Detection
- Density-Based Clustering

### Hierarchical Clustering
- Agglomerative Clustering
- Cluster Comparison

---

## 📈 Dashboard Features

- Dashboard Metrics
- Dataset Overview
- Cluster Distribution
- PCA Visualization
- Cluster Profile
- Algorithm Comparison
- Dataset Filtering
- Download CSV

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Plotly
- Streamlit
- Matplotlib
- Seaborn

---

## 🚀 How to Run

### Clone the repository

```bash
git clone <repository_url>
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the Streamlit application

```bash
streamlit run streamlit_app/app.py
```

---

## 📷 Dashboard Preview

(Add screenshots here after uploading to GitHub.)

---

## 📌 Results

- K-Means produced the best clustering performance.
- Three meaningful music clusters were identified.
- Interactive dashboard developed using Streamlit.

---

## 👩‍💻 Author

**Pavithra**

GUVI AI & ML Project