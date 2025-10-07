import pandas as pd
import matplotlib.pyplot as plt
import os

def generate_charts_from_excel(file_path, output_dir="temp_data/charts"):
    """
    Automatically generate charts for numeric columns from Excel/CSV files.
    Returns list of saved chart image paths.
    """
    os.makedirs(output_dir, exist_ok=True)
    chart_paths = []

    try:
        df = pd.read_excel(file_path) if file_path.endswith(('.xls', '.xlsx')) else pd.read_csv(file_path)
        numeric_cols = df.select_dtypes(include='number').columns

        if numeric_cols.empty:
            print("⚠️ No numeric data found for visualization.")
            return []

        for col in numeric_cols:
            plt.figure(figsize=(6, 4))
            df[col].plot(kind='hist', bins=10, title=f"Distribution of {col}")
            plt.xlabel(col)
            plt.ylabel("Frequency")
            chart_path = os.path.join(output_dir, f"{col}.png")
            plt.savefig(chart_path)
            plt.close()
            chart_paths.append(chart_path)

        print(f"✅ Generated {len(chart_paths)} chart(s).")
        return chart_paths

    except Exception as e:
        print(f"❌ Error generating charts: {e}")
        return []
