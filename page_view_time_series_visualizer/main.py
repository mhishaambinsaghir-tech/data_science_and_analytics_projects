import pandas as pd
from time_series_visualizer import TimeSeriesVisualizer

def main():
    DATA_PATH   = "data.csv"

    # ── 1. Generate sample data (skip if you already have data.csv) ──────────
    import os
    if not os.path.exists(DATA_PATH):
        print("[INFO] data.csv not found — generating sample data...")
        return
    # ── 2. Instantiate the visualizer ────────────────────────────────────────
    print("[STEP 1] Loading data...")
    viz = TimeSeriesVisualizer(DATA_PATH)
    print(f"         Loaded {len(viz.data)} rows\n")

    # ── 3. Filter data ───────────────────────────────────────────────────────
    print(f"[STEP 2] Filtering data .")
    viz.filter_data()
    print(f"         {len(viz.filtered_data)} rows remaining after outlier removal\n")

    # ── 4. Draw all plots ────────────────────────────────────────────────────
    print("[STEP 3] Drawing line plot  line_plot.png")
    viz.draw_line_plot()

    print("[STEP 4] Drawing bar plot   bar_plot.png")
    viz.draw_bar_plot()

    print("[STEP 5] Drawing box plot   box_plot.png")
    viz.draw_box_plot()

    print("\n[DONE] All plots saved successfully.")


if __name__ == "__main__":
    main()