import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.dates as mdates


def plot_ecosystem_health(df, entity_name):
    """Generates publication-ready dual-axis plots."""
    sns.set_theme(style="whitegrid", palette="viridis")

    entity_data = df[df['Entity_Name'] == entity_name].copy()
    if entity_data.empty:
        print(f"⚠️ No data available to plot for {entity_name}.")
        return

    fig, ax1 = plt.subplots(figsize=(12, 5))

    color1 = '#1f77b4'
    sns.lineplot(data=entity_data, x='Sample Time (UTC)', y='Dendrometer (microns)', ax=ax1, color=color1, linewidth=2, label='Dendrometer')
    ax1.set_ylabel('Dendrometer (microns)', color=color1, fontweight='bold')
    ax1.xaxis.set_major_formatter(mdates.DateFormatter('%b %d'))

    ax2 = ax1.twinx()
    color2 = '#d62728'
    sns.lineplot(data=entity_data, x='Sample Time (UTC)', y='Temperature_C', ax=ax2, color=color2, linewidth=1.5, linestyle='--', label='Temperature')
    ax2.set_ylabel('Temperature (°C)', color=color2, fontweight='bold')

    plt.title(f"Temporal Analysis: {entity_name}", fontsize=14, fontweight='bold')

    lines_1, labels_1 = ax1.get_legend_handles_labels()
    lines_2, labels_2 = ax2.get_legend_handles_labels()
    ax1.legend(lines_1 + lines_2, labels_1 + labels_2, loc='upper left')

    plt.tight_layout()
    plt.show()
