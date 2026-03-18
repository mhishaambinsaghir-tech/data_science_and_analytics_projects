from medical_data_visualizer import MedicalDataVisualizer
import matplotlib.pyplot as plt

# --------------------------
# Load dataset and initialize visualizer
# --------------------------
file_path = "medical_examination.csv"  # make sure CSV is in the same folder
visualizer = MedicalDataVisualizer(file_path)

# --------------------------
# Quick data summary
# --------------------------
summary = visualizer.analyse_data()
print("Dataset shape:", summary['shape'])
print("Columns:", summary['columns'])
print("Missing values:\n", summary['missing_values'])
print("Data types:\n", summary['data_types'])

# --------------------------
# Draw categorical plot
# --------------------------
cat_fig = visualizer.draw_cat_plot()
cat_fig.savefig("catplot_output.png")  # save figure to file
plt.close(cat_fig)  # close to free memory
print("Categorical plot saved as 'catplot_output.png'")

# --------------------------
# Draw heatmap
# --------------------------
heat_fig = visualizer.draw_heat_map()
heat_fig.savefig("heatmap_output.png")  # save figure to file
plt.close(heat_fig)
print("Heatmap saved as 'heatmap_output.png'")