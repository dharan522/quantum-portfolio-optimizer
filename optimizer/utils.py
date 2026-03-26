import pandas as pd
import numpy as np

def load_data(file_path):
    df = pd.read_csv(file_path)

    # Extract asset names
    assets = df["asset"].values

    # Extract returns
    returns = df["returns"].values.astype(float)

    # Extract feature matrix (each row = asset)
    features = df.drop(columns=["asset", "returns"]).values.astype(float)

    # Compute covariance BETWEEN ASSETS (correct way)
    cov_matrix = np.cov(features)

    return returns, cov_matrix, assets