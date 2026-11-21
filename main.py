import os
import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="BankSight ML API",
    description="Bank Marketing Term Deposit Prediction",
    version="1.0"
)

# Load trained model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "BankSight_RandomForest.joblib")

artifact = joblib.load(MODEL_PATH)

model = artifact["pipeline"]
features = artifact["feature_columns"]


# Input data format
class Customer(BaseModel):
    age: int
    job: str
    marital: str
    education: str
    default: str
    housing: str
    loan: str
    contact: str
    month: str
    day_of_week: str
    campaign: int
    pdays: int
    previous: int
    poutcome: str
    emp_var_rate: float
    cons_price_idx: float
    cons_conf_idx: float
    euribor3m: float
    nr_employed: float


@app.get("/")
def home():
    return {
        "message": "Welcome to BankSight ML API",
        "status": "Running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/predict")
def predict(customer: Customer):

    try:
        data = customer.model_dump()

        # Match original dataset column names
        data["emp.var.rate"] = data.pop("emp_var_rate")
        data["cons.price.idx"] = data.pop("cons_price_idx")
        data["cons.conf.idx"] = data.pop("cons_conf_idx")
        data["nr.employed"] = data.pop("nr_employed")

        input_data = pd.DataFrame(
            [[data[column] for column in features]],
            columns=features
        )

        prediction = int(model.predict(input_data)[0])

        probabilities = model.predict_proba(input_data)[0]
        classes = list(model.classes_)

        yes_probability = float(
            probabilities[classes.index(1)]
        ) * 100

        no_probability = float(
            probabilities[classes.index(0)]
        ) * 100

        return {
            "project": "BankSight",
            "prediction": "Yes" if prediction == 1 else "No",
            "yes_probability": round(yes_probability, 2),
            "no_probability": round(no_probability, 2),
            "message": "Term deposit subscription prediction"
        }

    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )