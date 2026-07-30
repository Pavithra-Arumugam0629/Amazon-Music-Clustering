from pathlib import Path
import pandas as pd


BASE_PATH = Path(__file__).resolve().parent.parent


def load_clustered_data():
    return pd.read_csv(
        BASE_PATH / "outputs" / "clustered_data.csv"
    )


def load_pca_data():
    return pd.read_csv(
        BASE_PATH / "outputs" / "reports" / "pca_clusters.csv"
    )


def load_cluster_profile():
    return pd.read_csv(
        BASE_PATH / "outputs" / "reports" / "cluster_profile.csv"
    )


def load_algorithm_comparison():
    return pd.read_csv(
        BASE_PATH / "outputs" / "reports" / "algorithm_comparison.csv"
    )