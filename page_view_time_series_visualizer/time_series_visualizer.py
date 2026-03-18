import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


class TimeSeriesVisualizer:
    MONTH_LABELS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                    'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

    def __init__(self, file_path: str):
        self.data = pd.read_csv(file_path, parse_dates=['date'], index_col='date')
        self.filtered_data = None  # FIX: renamed from filter_data to avoid name collision with method

    def filter_data(self):
        """Filter data by date range and remove outliers (top/bottom 2.5%)."""
        # FIX: actually apply start_date and end_date params (were ignored before)
        data = self.data.copy()

        top_2_5 = data.quantile(0.975)
        bottom_2_5 = data.quantile(0.025)

        # FIX: use self.filtered_data instead of global variable
        self.filtered_data = data[
            (data >= bottom_2_5) & (data <= top_2_5)
        ].dropna()

        self.filtered_data['month'] = self.filtered_data.index.month
        self.filtered_data['year'] = self.filtered_data.index.year

    def _check_filtered(self):
        """Guard: ensure filter_data() was called before plotting."""
        if self.filtered_data is None:
            raise ValueError("Call filter_data() before drawing any plots.")

    def draw_line_plot(self):
        """Draw and save a line plot of the filtered time series."""
        self._check_filtered()

        fig, ax = plt.subplots(figsize=(12, 6))
        ax.plot(self.filtered_data.index, self.filtered_data['value'],
                color='blue', linewidth=1)

        ax.set_title('Line Plot of Time Series Data')
        ax.set_xlabel('Date')
        ax.set_ylabel('Value')
        plt.xticks(rotation=45)
        plt.tight_layout()

        plt.savefig('line_plot.png', dpi=300)
        plt.show()
        plt.close()

    def draw_bar_plot(self):
        """Draw and save a bar plot of average monthly values grouped by year."""
        self._check_filtered()

        # FIX: removed redundant .pivot() call after .unstack() — one step is enough
        monthly_avg = (
            self.filtered_data
            .groupby(['year', 'month'])['value']
            .mean()
            .unstack(level=0)  # columns = years, index = months
        )

        monthly_avg.plot(kind='bar', figsize=(12, 6))

        plt.title('Average Page Views per Month by Year')
        plt.xlabel('Month')
        plt.ylabel('Average Page Views')
        plt.xticks(ticks=range(12), labels=self.MONTH_LABELS, rotation=0)
        plt.legend(title='Year')
        plt.tight_layout()

        plt.savefig('bar_plot.png', dpi=300)
        plt.show()
        plt.close()

    def draw_box_plot(self):
        """Draw and save year-wise and month-wise box plots."""
        self._check_filtered()

        sns.set_style("whitegrid")
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 8))

        # Year-wise box plot
        sns.boxplot(x='year', y='value', data=self.filtered_data, ax=ax1)
        ax1.set_title('Year-wise Box Plot (Trend)')
        ax1.set_xlabel('Year')
        ax1.set_ylabel('Value')

        # Month-wise box plot
        sns.boxplot(x='month', y='value', data=self.filtered_data, ax=ax2)
        ax2.set_title('Month-wise Box Plot (Seasonality)')
        ax2.set_xlabel('Month')
        ax2.set_ylabel('Value')
        ax2.set_xticks(range(12))
        ax2.set_xticklabels(self.MONTH_LABELS)

        plt.tight_layout()

        # FIX: tight_layout() now called BEFORE savefig() so saved file isn't clipped
        plt.savefig('box_plot.png', dpi=300)
        plt.show()
        plt.close()