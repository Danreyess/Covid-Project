import matplotlib.pyplot as plt

def plot_weekly_cases(df, country, output_path):
    country_df = df[df["Entity"] == country]

    plt.figure(figsize=(12, 5))
    plt.plot(country_df["Day"], country_df["Weekly cases"])
    plt.title(f"Weekly COVID Cases - {country}")
    plt.xlabel("Date")
    plt.ylabel("Weekly Cases")
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()
