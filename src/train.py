import os

from sklearn.model_selection import train_test_split
from tensorflow import keras

from data.load_dataset import load_dataset
from models.phishing_model import build_model


def train_model():
    # Cargar el dataset
    df = load_dataset()

    # Separar características y resultado
    X = df.drop("Result", axis=1)
    y = df["Result"].map({-1: 0, 1: 1})

    # Separar entrenamiento y prueba
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    # Crear el modelo
    model = build_model()

    # Entrenar
    history = model.fit(
        X_train,
        y_train,
        validation_split=0.10,
        epochs=20,
        batch_size=32,
        verbose=1
    )

    # Evaluar con los datos de prueba
    test_loss, test_accuracy = model.evaluate(
        X_test,
        y_test,
        verbose=0
    )

    print("\nEntrenamiento finalizado.")
    print(f"Precisión en prueba: {test_accuracy:.4f}")
    print(f"Pérdida en prueba: {test_loss:.4f}")

    # Crear carpeta de modelos si no existe
    os.makedirs("models", exist_ok=True)

    # Guardar el modelo
    model.save("models/phishing_model.keras")

    print("\nModelo guardado en:")
    print("models/phishing_model.keras")

    return history


if __name__ == "__main__":
    train_model()