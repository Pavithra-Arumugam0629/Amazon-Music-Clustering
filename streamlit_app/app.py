import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path


# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Amazon Music Clustering",
    page_icon="🎵",
    layout="wide"
)

# -----------------------------
# Load Dataset
# -----------------------------


@st.cache_data
def load_pca_data():
    file_path = (
        Path(__file__).resolve().parent.parent
        / "outputs"
        / "reports"
        / "pca_clusters.csv"
    )
    return pd.read_csv(file_path)

pca_df = load_pca_data()

@st.cache_data
def load_cluster_profile():
    file_path = (
        Path(__file__).resolve().parent.parent
        / "outputs"
        / "reports"
        / "cluster_profile.csv"
    )
    return pd.read_csv(file_path)

cluster_profile = load_cluster_profile()


@st.cache_data
def load_algorithm_comparison():
    file_path = (
        Path(__file__).resolve().parent.parent
        / "outputs"
        / "reports"
        / "algorithm_comparison.csv"
    )
    return pd.read_csv(file_path)

comparison_df = load_algorithm_comparison() 

@st.cache_data
def load_data():
    return pd.read_csv(r"C:\xampp\htdocs\GUVI\projects\project4\AmazonMusicClustering\outputs\clustered_data.csv")

df = load_data()


# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("🎵 Amazon Music Dashboard")

st.sidebar.markdown("""
### Navigation

This dashboard demonstrates clustering analysis using:

- K-Means
- DBSCAN
- Hierarchical Clustering
""")

st.sidebar.header("🔍 Filter")

cluster_options = sorted(df["Cluster"].unique())

selected_cluster = st.sidebar.selectbox(
    "Select Cluster",
    ["All"] + cluster_options
)

if selected_cluster == "All":
    filtered_df = df
else:
    filtered_df = df[df["Cluster"] == selected_cluster]




# -----------------------------
# Dashboard Title
# -----------------------------
st.title("🎵 Amazon Music Clustering Dashboard")

st.markdown("""
Welcome to the Amazon Music Clustering Dashboard.

This dashboard presents clustering analysis performed on Amazon Music data using:
- K-Means
- DBSCAN
- Hierarchical Clustering
""")

# -----------------------------
# Dashboard Metrics
# -----------------------------
st.header("📊 Dashboard Metrics")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="🎵 Total Songs",
        value=f"{len(df):,}"
    )

with col2:
    st.metric(
        label="🎯 Total Clusters",
        value=df["Cluster"].nunique()
    )

with col3:
    st.metric(
        label="📌 Total Features",
        value=df.shape[1]
    )
# -----------------------------
# Dataset Overview
# -----------------------------
st.header("📂 Dataset Overview")

st.info(
    f"Filtered Dataset: {filtered_df.shape[0]:,} rows × {filtered_df.shape[1]} columns"
)
st.dataframe(
    filtered_df.head(20),
    use_container_width=True
)

# Download Button
st.download_button(
    label="📥 Download Filtered Dataset",
    data=filtered_df.to_csv(index=False),
    file_name="filtered_cluster_data.csv",
    mime="text/csv"
)
# -----------------------------
# Cluster Distribution
# -----------------------------
st.header("🎯 Cluster Distribution")

cluster_counts = (
    df["Cluster"]
    .value_counts()
    .sort_index()
    .reset_index()
)

cluster_counts.columns = ["Cluster", "Number of Songs"]

st.dataframe(cluster_counts)

col1, col2 = st.columns(2)


with col1:

    fig_bar = px.bar(
        cluster_counts,
        x="Cluster",
        y="Number of Songs",
        color="Cluster",
        text="Number of Songs",
        title="Songs per Cluster"
    )

    fig_bar.update_layout(
        xaxis_title="Cluster",
        yaxis_title="Number of Songs"
    )

    st.plotly_chart(fig_bar, use_container_width=True)


with col2:

    fig_pie = px.pie(
        cluster_counts,
        names="Cluster",
        values="Number of Songs",
        title="Cluster Percentage"
    )

    st.plotly_chart(fig_pie, use_container_width=True)

# -----------------------------
# PCA Cluster Visualization
# -----------------------------

st.header("📈 PCA Cluster Visualization")

pca_df["Cluster"] = pca_df["Cluster"].astype(str)

fig_pca = px.scatter(
    pca_df,
    x="PC1",
    y="PC2",
    color="Cluster",
    title="PCA Projection of Song Clusters",
    opacity=0.7,
    hover_data=["Cluster"]
)

fig_pca.update_layout(
    xaxis_title="Principal Component 1",
    yaxis_title="Principal Component 2",
    legend_title="Cluster"
)

st.plotly_chart(fig_pca, use_container_width=True)

# -----------------------------
# Cluster Profile
# -----------------------------
st.header("📋 Cluster Profile")

st.subheader("Average Feature Values by Cluster")

st.dataframe(
    cluster_profile,
    use_container_width=True
)

st.subheader("Cluster Profile Heatmap")

heatmap = go.Figure(
    data=go.Heatmap(
        z=cluster_profile.iloc[:, 1:].values,
        x=cluster_profile.columns[1:],
        y=cluster_profile.iloc[:, 0],
        colorscale="Viridis",
        colorbar=dict(title="Average Value")
    )
)

heatmap.update_layout(
    title="Average Audio Features Across Clusters",
    xaxis_title="Audio Features",
    yaxis_title="Cluster"
)

st.plotly_chart(
    heatmap,
    use_container_width=True
)

st.subheader("Cluster Interpretation")

cluster_info = {
    0: "🎙️ Speech & Podcast Style Tracks",
    1: "🎵 Acoustic & Relaxing Songs",
    2: "🔥 Energetic Dance Tracks"
}

for cluster, description in cluster_info.items():
    st.success(f"Cluster {cluster}: {description}")


# -----------------------------
# Algorithm Comparison
# -----------------------------
st.header("⚖️ Algorithm Comparison")
st.dataframe(
    comparison_df,
    use_container_width=True
)
st.success("""
🏆 **Selected Algorithm: K-Means**

K-Means was chosen as the final clustering algorithm because:

✔ Highest Silhouette Score

✔ Well-balanced clusters

✔ Scalable to large datasets

✔ Fast execution

✔ Easy to interpret
""")

with st.expander("📖 Why K-Means was selected?"):

    st.markdown("""
### K-Means
- Works efficiently on large datasets.
- Produced three meaningful clusters.
- Achieved the best clustering quality based on the Silhouette Score.

### DBSCAN
- Successfully detected outliers.
- Marked a large number of songs as noise.
- Less suitable for this dataset.

### Hierarchical Clustering
- Produced meaningful clusters.
- Computationally expensive for large datasets.
- Better suited for smaller datasets.
""")



st.markdown("---")

st.header("📚 About This Project")

st.markdown("""
### Amazon Music Clustering

This project applies unsupervised machine learning techniques to group songs based on their audio features.

### Algorithms Used

- K-Means
- DBSCAN
- Hierarchical Clustering

### Technologies

- Python
- Scikit-learn
- Pandas
- Plotly
- Streamlit

### Developed as part of the GUVI AI & ML Program.
""")

st.markdown("---")

st.caption("© 2026 Amazon Music Clustering Dashboard | Built with ❤️ using Streamlit")
























































