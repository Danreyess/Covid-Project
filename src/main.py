import os
from src.cleaning import load_data, clean_data
from src.analysis import filter_country
from src.visualizations import plot_weekly_cases

# Ruta absoluta a la raíz del proyecto
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def main():
    # Cargar dataset con ruta absoluta
    data_path = os.path.join(BASE_DIR, "data", "weekly-covid-cases.csv")
    df = load_data(data_path)
    df = clean_data(df)

    countries = ["Mexico", "Argentina", "United States", "Canada"]

    os.makedirs(os.path.join(BASE_DIR, "images"), exist_ok=True)

    for country in countries:
        output_file = os.path.join(
            BASE_DIR,
            "images",
            f"{country.lower().replace(' ', '_')}_cases.png"
        )
        plot_weekly_cases(df, country, output_file)

if __name__ == "__main__":
    main()
