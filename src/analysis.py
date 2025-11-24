def filter_country(df, country_name):
    """Filtra datos por país (columna Entity)."""
    return df[df["Entity"] == country_name]
