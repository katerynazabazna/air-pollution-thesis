"""
Geographic visualization helpers.
"""
import folium
import pandas as pd
import plotly.express as px


def plot_sensor_map(
    sensor_df: pd.DataFrame,
    lat_col: str = "latitude",
    lon_col: str = "longitude",
    color_col: str | None = None,
    tooltip_cols: list[str] | None = None,
) -> folium.Map:
    """Interactive map of sensor locations using Folium."""
    center_lat = sensor_df[lat_col].mean()
    center_lon = sensor_df[lon_col].mean()
    m = folium.Map(location=[center_lat, center_lon], zoom_start=2)

    for _, row in sensor_df.iterrows():
        tooltip = ", ".join(str(row[c]) for c in (tooltip_cols or []))
        folium.CircleMarker(
            location=[row[lat_col], row[lon_col]],
            radius=4,
            tooltip=tooltip,
            fill=True,
        ).add_to(m)
    return m


def plot_choropleth(
    df: pd.DataFrame,
    value_col: str,
    location_col: str = "country_code",
    title: str = "",
):
    """Choropleth world map using Plotly Express."""
    return px.choropleth(
        df,
        locations=location_col,
        color=value_col,
        color_continuous_scale="YlOrRd",
        title=title or value_col,
    )
