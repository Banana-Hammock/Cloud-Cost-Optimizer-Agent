class SavingsCalculator:

    def calculate(
        self,
        predicted_savings: float,
    ) -> float:

        if predicted_savings < 0:
            return 0.0

        return round(
            predicted_savings,
            2,
        )