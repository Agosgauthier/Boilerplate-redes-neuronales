import pandas as pd
from sklearn.model_selection import train_test_split

from load_dataset import load_dataset


def prepare_dataset():
    df = load_dataset()

    # Separar características y resultado
    X = df.drop("Result", axis=1)
    y = df["Result"]

    # Convertir las etiquetas:
    # -1 = sitio legítimo → 0
    # 1 = phishing → 1
    y = y.map({-1: 0, 1: 1})

    # Separar datos de entrenamiento y prueba
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    print("Dataset preparado correctamente.")
    print("Total de registros:", len(df))
    print("Características:", X.shape[1])
    print("Datos de entrenamiento:", len(X_train))
    print("Datos de prueba:", len(X_test))

    print("\nClases:")
    print("0 = sitio legítimo")
    print("1 = sitio phishing")

    print("\nDistribución de clases:")
    print(y.value_counts())

    return X_train, X_test, y_train, y_test


if __name__ == "__main__":
    prepare_dataset()