import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.impute import SimpleImputer, KNNImputer
from sklearn.experimental import enable_iterative_impute
from sklearn.impute import IterativeImputer
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared
_error
import seaborn as sns


class DataImputer:
    def __init__(self, data):
        """
        Initialize the DataImputer with the input dataset

        Parameters:
        -----------
        data : pandas.DataFrame
            Input dataset with missing values
        """
        self.original_data = data.copy()
        self.imputed_data = None

    def simple_imputation(self, strategy='mean'):
        """
        Perform simple imputation using mean, median, or most frequent value

        Parameters:
        -----------
        strategy : str, default='mean'
            Imputation strategy ('mean', 'median', 'most_frequent')

        Returns:
        --------
        pandas.DataFrame
            Dataset with imputed values
        """
        imputer = SimpleImputer(strategy=strategy)
        imputed_array = imputer.fit_transform(self.original_data)
        self.imputed_data = pd.DataFrame(
            imputed_array,
            columns=self.original_data.columns,
            index=self.original_data.index
        )
        return self.imputed_data

    def knn_imputation(self, n_neighbors=5):
        """
        Perform K-Nearest Neighbors imputation

        Parameters:
        -----------
        n_neighbors : int, default=5
            Number of neighboring samples to use for imputation

        Returns:
        --------
        pandas.DataFrame
            Dataset with imputed values
        """
        imputer = KNNImputer(n_neighbors=n_neighbors)
        imputed_array = imputer.fit_transform(self.original_data)
        self.imputed_data = pd.DataFrame(
            imputed_array,
            columns=self.original_data.columns,
            index=self.original_data.index
        )
        return self.imputed_data

    def iterative_imputation(self, estimator=None, max_iter=10):
        """
        Perform multivariate imputation using iterative approach

        Parameters:
        -----------
        estimator : object, default=None
            Estimator for imputation (defaults to LinearRegression)
        max_iter : int, default=10
            Maximum number of imputation iterations

        Returns:
        --------
        pandas.DataFrame
            Dataset with imputed values
        """
        if estimator is None:
            estimator = LinearRegression()

        imputer = IterativeImputer(
            estimator=estimator,
            max_iter=max_iter,
            random_state=42
        )

        imputed_array = imputer.fit_transform(self.original_data)
        self.imputed_data = pd.DataFrame(
            imputed_array,
            columns=self.original_data.columns,
            index=self.original_data.index
        )
        return self.imputed_data

    def sensitivity_analysis(self):
        """
        Conduct sensitivity analysis of imputation methods

        Returns:
        --------
        dict
            Comparison metrics for different imputation methods
        """
        # Simulate missing data scenarios
        results = {}

        # List of imputation methods to compare
        imputation_methods = [
            ('Mean', self.simple_imputation, {'strategy': 'mean'}),
            ('Median', self.simple_imputation, {'strategy': 'median'}),
            ('KNN', self.knn_imputation, {'n_neighbors': 5}),
            ('Iterative', self.iterative_imputation, {})
        ]

        # Create masks for different missing data percentages
        missing_percentages = [0.1, 0.2, 0.3]

        for method_name, imputation_func, kwargs in imputation_methods:
            method_results = []

            for miss_pct in missing_percentages:
                # Create a copy of original data
                test_data = self.original_data.copy()

                # Introduce missing values
                mask = np.random.rand(*test_data.shape) < miss_pct
                test_data[mask] = np.nan

                # Temporary imputer instance
                temp_imputer = DataImputer(test_data)

                # Impute data
                imputed_data = imputation_func(**kwargs)

                # Calculate imputation error metrics
                mae = mean_absolute_error(
                    self.original_data[mask],
                    imputed_data[mask]
                )
                mse = mean_squared_error(
                    self.original_data[mask],
                    imputed_data[mask]
                )

                method_results.append({
                    'Missing %': miss_pct * 100,
                    'MAE': mae,
                    'MSE': mse
                })

            results[method_name] = method_results

        return results

    def visualize_sensitivity(self, sensitivity_results):
        """
        Visualize sensitivity analysis results

        Parameters:
        -----------
        sensitivity_results : dict
            Results from sensitivity analysis
        """
        plt.figure(figsize=(12, 5))

        # MAE Subplot
        plt.subplot(1, 2, 1)
        for method, results in sensitivity_results.items():
            x = [r['Missing %'] for r in results]
            y = [r['MAE'] for r in results]
            plt.plot(x, y, marker='o', label=method)

        plt.title('Mean Absolute Error by Missing Data Percentage')
        plt.xlabel('Missing Data (%)')
        plt.ylabel('Mean Absolute Error')
        plt.legend()

        # MSE Subplot
        plt.subplot(1, 2, 2)
        for method, results in sensitivity_results.items():
            x = [r['Missing %'] for r in results]
            y = [r['MSE'] for r in results]
            plt.plot(x, y, marker='o', label=method)

        plt.title('Mean Squared Error by Missing Data Percentage')
        plt.xlabel('Missing Data (%)')
        plt.ylabel('Mean Squared Error')
        plt.legend()

        plt.tight_layout()
        plt.show()

# Example usage
# Assuming you have a DataFrame called 'video_game_console_prices'
# imputer = DataImputer(video_game_console_prices)
# imputed_data = imputer.iterative_imputation()
# sensitivity_results = imputer.sensitivity_analysis()
# imputer.visualize_sensitivity(sensitivity_results)