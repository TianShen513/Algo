import os
os.environ['QT_LOGGING_RULES'] = '*.debug=false;qt.qpa.*=false'
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend to avoid Qt warnings
import matplotlib.pyplot as plt
import numpy as np

def create_heatmap(file_path="timing_results.csv"):
    """
    Reads timing data from a CSV file and generates a heatmap.

    The color is yellow if collect_result and find_result are within 1 of each other OR cache_probe < 85 AND counter_spectre > 85, and blue otherwise.
    """
    try:
        # Read the data from the CSV file into a pandas DataFrame
        df = pd.read_csv(file_path)
        print("Successfully loaded data:")
        print(f"Total rows: {len(df)}")
        print("First 10 rows:")
        print(df.head(10))  # Show first 10 rows
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
        print("Please make sure you have run the C program first to generate it.")
        return

    # --- Prepare data for the heatmap ---
    # Create a new column 'match'.
    # It will be 1 (for yellow) if (results are within 1 of each other OR cache_probe < 85) AND counter_spectre > 85, and 0 (for blue) otherwise.
    df['match'] = np.where(
        ((np.abs(df['collect_result'] - df['find_result']) <= 1) | (df['cache_probe'] < 85)) | (df[' counter_spectre'] > 3), 
        1, 0
    )

    # Pivot the DataFrame to create a 2D grid suitable for a heatmap.
    # - 'n' will be the rows (y-axis).
    # - 'm' will be the columns (x-axis).
    # - 'match' will be the value determining the color.
    heatmap_data = df.pivot_table(index='n', columns='m', values='match')
    
    # Invert y-axis to have 0 at the bottom
    heatmap_data = heatmap_data.iloc[::-1]


    # --- Create the plot ---
    plt.style.use('dark_background')
    fig, ax = plt.subplots(figsize=(12, 10)) # Adjust figure size for better readability

    # Create custom colormap
    from matplotlib.colors import ListedColormap
    colors = ['#00008B', '#FFD700']  # DarkBlue and Gold (for Yellow)
    cmap = ListedColormap(colors)

    # Create the heatmap using matplotlib imshow
    im = ax.imshow(heatmap_data, cmap=cmap, aspect='equal')
    
    # Add grid lines
    ax.set_xticks(np.arange(len(heatmap_data.columns)))
    ax.set_yticks(np.arange(len(heatmap_data.index)))
    ax.set_xticklabels(heatmap_data.columns)
    ax.set_yticklabels(heatmap_data.index)
    
    # Make sure tick labels are visible with white color and proper spacing
    ax.tick_params(axis='x', colors='white', labelsize=10, pad=5)
    ax.tick_params(axis='y', colors='white', labelsize=10, pad=10)
    
    # Ensure y-axis labels don't get cut off
    plt.setp(ax.get_yticklabels(), visible=True, fontsize=10, color='white')
    
    # Add grid
    ax.set_xticks(np.arange(len(heatmap_data.columns)+1)-.5, minor=True)
    ax.set_yticks(np.arange(len(heatmap_data.index)+1)-.5, minor=True)
    ax.grid(which="minor", color="gray", linestyle='-', linewidth=0.5)
    ax.tick_params(which="minor", size=0)

    # --- Customize labels and title ---
    ax.set_title('Cache Probe Results (Match vs. Mismatch)', fontsize=16, pad=20, color='white')
    ax.set_xlabel('m-axis', fontsize=12, color='white')
    ax.set_ylabel('n-axis', fontsize=12, color='white')
    
    # Manually create a legend
    legend_elements = [
        plt.Rectangle((0, 0), 1, 1, color='#FFD700', label='Good: (|collect-find| ≤ 1 OR cache < 85) AND counter_spectre > 85'),
        plt.Rectangle((0, 0), 1, 1, color='#00008B', label='Bad: Not meeting all conditions')
    ]
    ax.legend(handles=legend_elements, loc='upper left', bbox_to_anchor=(1.02, 1))

    # Adjust layout to center the heatmap and accommodate the legend
    plt.tight_layout()
    plt.subplots_adjust(left=0.15, right=0.75)  # Make room for y-axis labels on left and legend on right

    # Save the plot to a file
    output_filename = "cache_probe_heatmap.png"
    plt.savefig(output_filename, dpi=300)

    print(f"\nHeatmap saved as '{output_filename}'")
    
    # Note: Using 'Agg' backend - plot saved to file instead of displaying


if __name__ == "__main__":
    create_heatmap()

