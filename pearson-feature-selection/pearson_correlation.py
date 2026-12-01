from pathlib import Path

import matplotlib.pyplot as plt
from sklearn.datasets import fetch_california_housing


TARGET = "MedHouseVal"
THRESHOLD = 0.5


def select_features(data):
    correlations = data.corr(method="pearson")
    with_target = correlations[TARGET].drop(TARGET)
    selected = with_target[with_target.abs() >= THRESHOLD]
    return data[[*selected.index, TARGET]], with_target, correlations


def save_heatmap(correlations, path):
    fig, ax = plt.subplots(figsize=(9, 7))
    image = ax.imshow(correlations, cmap="RdBu_r", vmin=-1, vmax=1)
    labels = correlations.columns
    ax.set_xticks(range(len(labels)), labels, rotation=45, ha="right")
    ax.set_yticks(range(len(labels)), labels)
    for row in range(len(labels)):
        for column in range(len(labels)):
            value = correlations.iloc[row, column]
            color = "white" if abs(value) > 0.65 else "black"
            ax.text(column, row, f"{value:.2f}", ha="center", va="center", color=color)
    ax.set_title("California Housing — Pearson korelasyonu")
    fig.colorbar(image, ax=ax)
    fig.tight_layout()
    fig.savefig(path, dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    directory = Path(__file__).resolve().parent
    data = fetch_california_housing(as_frame=True).frame
    selected_data, with_target, correlations = select_features(data)
    selected_data.to_csv(directory / "selected_features.csv", index=False)
    save_heatmap(correlations, directory / "pearson_heatmap.png")

    print(f"{TARGET} ile Pearson korelasyonu:")
    print(with_target.sort_values(key=lambda values: values.abs(), ascending=False).round(4))
    print(f"Seçilen özellikler (|r| >= {THRESHOLD}): {selected_data.columns[:-1].tolist()}")
    print(f"Hedef dahil yeni veri seti: {selected_data.shape[0]} satır, {selected_data.shape[1]} sütun.")
