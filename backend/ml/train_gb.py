from sklearn.ensemble import GradientBoostingClassifier
from sklearn.ensemble import GradientBoostingRegressor

from backend.ml.train import ModelTrainer


trainer = ModelTrainer()

results = trainer.train(
    classifier_model=GradientBoostingClassifier(
        random_state=42,
    ),
    regressor_model=GradientBoostingRegressor(
        random_state=42,
    ),
    model_name="gradient_boosting",
)

print(results)