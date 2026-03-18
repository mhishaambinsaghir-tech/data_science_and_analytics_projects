import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

class MedicalDataVisualizer:
    def __init__(self, file_path):
        """
        Initialize the visualizer with the dataset.
        """
        self.file_path = file_path
        self.data = pd.read_csv(file_path)
        self._preprocessed = False  # flag to check if preprocessing is done

    # -----------------------
    # Internal preprocessing
    # -----------------------
    def _feature_eng(self):
        """
        Add 'overweight' column based on BMI.
        BMI > 25 -> overweight = 1, else 0
        """
        bmi = self.data['weight'] / ((self.data['height'] / 100) ** 2)
        self.data['overweight'] = (bmi > 25).astype(int)

    def _normalize_data(self):
        """
        Normalize 'cholesterol' and 'gluc' to 0 = good, 1 = bad
        """
        self.data['cholesterol'] = (self.data['cholesterol'] > 1).astype(int)
        self.data['gluc'] = (self.data['gluc'] > 1).astype(int)

    def preprocess_data(self):
        """
        Run all preprocessing steps.
        """
        if not self._preprocessed:
            self._feature_eng()
            self._normalize_data()
            self._preprocessed = True

    # -----------------------
    # Analysis utility
    # -----------------------
    def analyse_data(self):
        """
        Quick summary of the dataset.
        """
        return {
            'shape': self.data.shape,
            'columns': self.data.columns.tolist(),
            'missing_values': self.data.isnull().sum(),
            'data_types': self.data.dtypes
        }

    # -----------------------
    # Plots
    # -----------------------
    def draw_cat_plot(self):
        """
        Draw a categorical plot showing counts of categorical features split by cardio.
        Returns:
            fig (matplotlib.figure.Figure): the figure object
        """
        self.preprocess_data()  # ensure preprocessing done

        data_cat = pd.melt(
            self.data,
            id_vars=['cardio'],
            value_vars=['cholesterol','gluc','smoke','alco','active','overweight']
        )

        # Group and count
        data_cat = (
            data_cat
            .groupby(['cardio', 'variable', 'value'])
            .size()
            .reset_index(name='total')
        )

        g = sns.catplot(
            data=data_cat,
            x='variable',
            y='total',
            hue='value',
            col='cardio',
            kind='bar'
        )
        fig = g.fig
        return fig

    def draw_heat_map(self):
        """
        Draw a heatmap showing correlations of cleaned data.
        Returns:
            fig (matplotlib.figure.Figure): the figure object
        """
        self.preprocess_data()  # ensure preprocessing done

        # Clean data
        df_heat = self.data[
            (self.data['ap_lo'] <= self.data['ap_hi']) &
            (self.data['height'] >= self.data['height'].quantile(0.025)) &
            (self.data['height'] <= self.data['height'].quantile(0.975)) &
            (self.data['weight'] >= self.data['weight'].quantile(0.025)) &
            (self.data['weight'] <= self.data['weight'].quantile(0.975))
        ]

        # Correlation matrix
        corr = df_heat.corr()

        # Generate mask for upper triangle
        mask = np.triu(np.ones_like(corr, dtype=bool))

        # Create figure
        fig, ax = plt.subplots(figsize=(12, 10))
        sns.heatmap(
            corr,
            mask=mask,
            annot=True,
            fmt=".2f",
            cmap="coolwarm",
            vmin=-1,
            vmax=1,
            ax=ax
        )
        return fig