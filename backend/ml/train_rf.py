from sklearn.ensemble import RandomForestClassifier
from sklearn.ensemble import RandomForestRegressor

from backend.ml.train import ModelTrainer

trainer = ModelTrainer()

results = trainer.train(
    classifier_model=RandomForestClassifier(
        n_estimators=300,
        random_state=42,
        class_weight="balanced",
        max_depth=12,
    ),
    regressor_model=RandomForestRegressor(
        n_estimators=250,
        random_state=42,
    ),
    model_name="random_forest",
)

print(results)
