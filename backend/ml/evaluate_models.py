import json
from pathlib import Path

from tabulate import tabulate


class ModelEvaluator:

    def __init__(self):

        self.models_directory = (
            Path(__file__).parent / "ml_models"
        )

    def load_metrics(self):

        results = []

        for model_folder in self.models_directory.iterdir():

            if not model_folder.is_dir():

                continue

            metrics_file = (
                model_folder / "metrics.json"
            )

            if not metrics_file.exists():

                continue

            with open(metrics_file, "r") as file:

                metrics = json.load(file)

            results.append(metrics)

        return results

    def evaluate(self):

        results = self.load_metrics()

        if len(results) == 0:

            print("\nNo trained models found.")

            return

        results = sorted(

            results,

            key=lambda x: x["Accuracy"],

            reverse=True,

        )

        best_model = results[0]

        print("\n")

        print("=" * 100)

        print("BEST PERFORMING MODEL")

        print("=" * 100)

        print(f"Model              : {best_model['Model']}")

        print(f"Model Size (MB)    : {best_model['Model Size (MB)']:.2f}")

        print(f"Accuracy           : {best_model['Accuracy']:.4f}")

        print(f"Precision          : {best_model['Precision']:.4f}")

        print(f"Recall             : {best_model['Recall']:.4f}")

        print(f"F1 Score           : {best_model['F1 Score']:.4f}")

        print(f"MAE                : {best_model['MAE']:.4f}")

        print(f"Training Time (s)  : {best_model['Training Time (s)']:.4f}")

        print(f"Prediction Time (s): {best_model['Prediction Time (s)']:.6f}")

        print("\n")

        print("=" * 140)

        print("MODEL PERFORMANCE COMPARISON")

        print("=" * 140)

        print(

            tabulate(

                results,

                headers="keys",

                tablefmt="fancy_grid",

                floatfmt=".4f",

            )

        )


if __name__ == "__main__":

    evaluator = ModelEvaluator()

    evaluator.evaluate()