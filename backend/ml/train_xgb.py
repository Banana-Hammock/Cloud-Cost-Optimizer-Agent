from xgboost import XGBClassifier
from xgboost import XGBRegressor

from backend.ml.train import ModelTrainer

trainer = ModelTrainer()

results = trainer.train(
    classifier_model=XGBClassifier(
        random_state=42,
        eval_metric="mlogloss",
    ),
    regressor_model=XGBRegressor(
        random_state=42,
    ),
    model_name="xgboost",
)

print(results)
