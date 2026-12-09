from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

np.random.seed(42)
n = 1000

df = pd.DataFrame({
    "age_years": np.random.randint(1, 13, n),           # randint leaves out the upper bound
    "km_driven": np.random.randint(2000, 90001, n),
    "engine_cc": np.random.choice([100, 110, 125, 150, 200, 350], n),
    "owners": np.random.randint(1, 4, n),
})

df["price_inr"] = (
    90000
    + 280 * df["engine_cc"]
    - 4500 * df["age_years"]
    - 0.35 * df["km_driven"]
    - 3000 * (df["owners"] - 1)
    + np.random.normal(0, 4000, n)
)

features = ["age_years", "km_driven", "engine_cc", "owners"]
X = df[features]
y = df["price_inr"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestRegressor(n_estimators=100, max_depth=8, random_state=42)
model.fit(X_train, y_train)

pred = model.predict(X_test)
print("MAE:", round(mean_absolute_error(y_test, pred), 2))
print("R2:", round(r2_score(y_test, pred), 4))

joblib.dump(model, Path(__file__).parent / "two_wheeler_model.pkl")
print("Saved two_wheeler_model.pkl")
