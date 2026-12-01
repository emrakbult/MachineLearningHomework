from pathlib import Path

import pandas as pd


def clean_features(data):
    unique_counts = data.nunique()

    # Eksik değerleri saymadan, hiç bilgi taşımayan sütunları da çıkar.
    constant = unique_counts[unique_counts <= 1].index.tolist()
    # Satır sayısı kadar benzersiz değer varsa sütun eksiksiz ve tamamen farklıdır.
    all_unique = unique_counts[
        (unique_counts == len(data)) & (unique_counts > 1)
    ].index.tolist()

    cleaned = data.drop(columns=constant + all_unique)
    return cleaned, constant, all_unique


def example_data():
    # Ders örneğine bir sabit sütun ve bir kimlik sütunu eklendi.
    return pd.DataFrame({
        "group": list("aaaab"),
        "val": [1, 3, 3, None, 5],
        "id_group": [1, None, None, None, None],
        "constant": [10, 10, 10, 10, 10],
        "row_id": [101, 102, 103, 104, 105],
    })


if __name__ == "__main__":
    data = example_data()
    cleaned, constant, all_unique = clean_features(data)
    output = Path(__file__).with_name("cleaned_data.csv")
    cleaned.to_csv(output, index=False)

    print("En fazla bir farklı değeri olan sütunlar:", constant)
    print("Tüm değerleri farklı olan sütunlar:", all_unique)
    print(f"Boyut: {data.shape} -> {cleaned.shape}")
    print(cleaned.to_string(index=False))
