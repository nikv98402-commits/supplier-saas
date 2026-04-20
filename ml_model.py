import pandas as pd
from sklearn.ensemble import RandomForestRegressor


def train_model(df):
    df = df.copy()

    df["margin"] = df["retail_aikraft"] - df["purchase_aikraft"]

    features = [
        "retail_aikraft",
        "purchase_aikraft",
        "margin"
    ]

    X = df[features].fillna(0)
    y = df["volume_total"]

    model = RandomForestRegressor(n_estimators=50)
    model.fit(X, y)

    return model


def predict_volume(model, retail, purchase):
    margin = retail - purchase

    X = pd.DataFrame([{
        "retail_aikraft": retail,
        "purchase_aikraft": purchase,
        "margin": margin
    }])

    return model.predict(X)[0]ч