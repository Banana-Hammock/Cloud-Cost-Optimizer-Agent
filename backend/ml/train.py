from pathlib import Path

import joblib
import pandas as pd
import json

from sklearn.compose import ColumnTransformer
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.preprocessing import LabelEncoder

from sklearn.metrics import precision_score
from sklearn.metrics import recall_score
from sklearn.metrics import f1_score

import time

class ModelTrainer:

    def __init__(self):

        self.df = pd.read_csv(
            Path(__file__).parent / "training_dataset.csv"
        )

    def train(
        self,
        classifier_model,
        regressor_model,
        model_name,
    ):

        X = self.df.drop(
            columns=[
                "recommended_action",
                "estimated_savings",
                "historical_confidence",
            ]
        )

        label_encoder = LabelEncoder()

        y_class = label_encoder.fit_transform(
            self.df["recommended_action"]
        )

        y_reg = self.df["estimated_savings"]

        categorical_columns = X.select_dtypes(
            include="object"
        ).columns.tolist()

        numerical_columns = X.select_dtypes(
            exclude="object"
        ).columns.tolist()

        preprocessor = ColumnTransformer(

            transformers=[

                (

                    "cat",

                    OneHotEncoder(
                        handle_unknown="ignore"
                    ),

                    categorical_columns,

                ),

                (

                    "num",

                    "passthrough",

                    numerical_columns,

                ),

            ]

        )

        X_train, X_test, y_train, y_test = train_test_split(

            X,

            y_class,

            test_size=0.2,

            random_state=42,

            stratify=y_class,

        )

        classifier = Pipeline(

            steps=[

                (

                    "preprocessor",

                    preprocessor,

                ),

                (

                    "model",

                    classifier_model,

                ),

            ]

        )

        train_start = time.perf_counter()

        classifier.fit(

            X_train,

            y_train,

        )

        training_time = time.perf_counter() - train_start



        prediction_start = time.perf_counter()

        predictions = classifier.predict(X_test)

        prediction_time = time.perf_counter() - prediction_start



        print("\nClassification Accuracy")

        print(

            accuracy_score(

                y_test,

                predictions,

            )

        )

        print()

        print(

            classification_report(

                y_test,

                predictions,

            )

        )

        X_train_reg, X_test_reg, y_train_reg, y_test_reg = train_test_split(

            X,

            y_reg,

            test_size=0.2,

            random_state=42,

        )

        regressor = Pipeline(

            steps=[

                (

                    "preprocessor",

                    preprocessor,

                ),

                (

                    "model",

                    regressor_model,

                ),

            ]

        )
        
        regressor.fit(

            X_train_reg,

            y_train_reg,

        )

        savings_predictions = regressor.predict(

            X_test_reg

        )

        print("\nSavings MAE")

        print(

            mean_absolute_error(

                y_test_reg,

                savings_predictions,

            )

        )

        print(confusion_matrix(
            y_test,
            predictions
        ))

        model_directory = (

            Path(__file__).parent

            / "ml_models"

            / model_name

        )

        model_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        joblib.dump(
            classifier,
            model_directory / "action_classifier.pkl",
        )

        joblib.dump(
            regressor,
            model_directory / "savings_regressor.pkl",
        )

        joblib.dump(
            label_encoder,
            model_directory / "label_encoder.pkl",
        )


        print("\nModels saved successfully.")


        classifier_size = (
            model_directory / "action_classifier.pkl"
        ).stat().st_size

        regressor_size = (
            model_directory / "savings_regressor.pkl"
        ).stat().st_size

        encoder_size = (
            model_directory / "label_encoder.pkl"
        ).stat().st_size

        total_size_mb = round(
            (classifier_size + regressor_size + encoder_size)
            / (1024 * 1024),
            2,
        )

        metrics = {

            "Model": model_name,
            
            "Model Size (MB)": total_size_mb,

            "Accuracy": accuracy_score(
                y_test,
                predictions,
            ),

            "Precision": precision_score(
                y_test,
                predictions,
                average="weighted",
            ),

            "Recall": recall_score(
                y_test,
                predictions,
                average="weighted",
            ),

            "F1 Score": f1_score(
                y_test,
                predictions,
                average="weighted",
            ),

            "MAE": mean_absolute_error(
                y_test_reg,
                savings_predictions,
            ),

            "Training Time (s)": training_time,

            "Prediction Time (s)": prediction_time,

        }

        with open(

            model_directory / "metrics.json",

            "w",

        ) as file:

            json.dump(

                metrics,

                file,

                indent=4,

            )

        return metrics
    