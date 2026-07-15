from pathlib import Path
import joblib, pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor, GradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score, mean_absolute_error, r2_score

def build_estimator(algorithm: str, is_classification: bool, params: dict):
    options = {
        "random_forest": RandomForestClassifier if is_classification else RandomForestRegressor,
        "gradient_boosting": GradientBoostingClassifier if is_classification else RandomForestRegressor,
    }
    return options.get(algorithm, options["random_forest"])(random_state=42, **params)

def train_csv(path: str, target: str, algorithm: str, params: dict, artifact: Path):
    df = pd.read_csv(path)
    if target not in df: raise ValueError(f"Target column '{target}' does not exist")
    X, y = df.drop(columns=[target]), df[target]
    is_classification = y.dtype == "object" or y.nunique() <= 20
    numeric, categorical = X.select_dtypes(include="number").columns.tolist(), X.select_dtypes(exclude="number").columns.tolist()
    processor = ColumnTransformer([("num", Pipeline([("impute", SimpleImputer(strategy="median"))]), numeric), ("cat", Pipeline([("impute", SimpleImputer(strategy="most_frequent")), ("encode", OneHotEncoder(handle_unknown="ignore"))]), categorical)])
    model = Pipeline([("preprocessor", processor), ("model", build_estimator(algorithm, is_classification, params))])
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=.2, random_state=42, stratify=y if is_classification else None)
    model.fit(X_train, y_train); prediction = model.predict(X_test)
    metrics = ({"accuracy": round(float(accuracy_score(y_test,prediction)),4), "f1_weighted": round(float(f1_score(y_test,prediction,average="weighted")),4)} if is_classification else {"mae": round(float(mean_absolute_error(y_test,prediction)),4), "r2": round(float(r2_score(y_test,prediction)),4)})
    artifact.parent.mkdir(parents=True, exist_ok=True); joblib.dump(model, artifact)
    return metrics
