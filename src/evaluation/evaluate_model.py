import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
)

from tensorflow import keras

from data.load_dataset import load_dataset


MODEL_PATH = "models/phishing_model.keras"


def evaluate_model():
    # Cargar dataset
    df = load_dataset()

    # Separar características y resultado
    X = df.drop("Result", axis=1)
    y = df["Result"].map({-1: 0, 1: 1})

    # Usar las mismas características del conjunto completo
    # y dividir exactamente igual que durante el entrenamiento
    from sklearn.model_selection import train_test_split

    _, X_test, _, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y,
    )

    # Cargar modelo entrenado
    model = keras.models.load_model(MODEL_PATH)

    # Generar predicciones
    probabilities = model.predict(X_test, verbose=0)
    y_pred = (probabilities >= 0.5).astype(int).ravel()

    # Calcular métricas
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)

    matrix = confusion_matrix(y_test, y_pred)

    print("EVALUACIÓN DEL MODELO")
    print("---------------------")
    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1-score:  {f1:.4f}")

    print("\nMatriz de confusión:")
    print(matrix)


if __name__ == "__main__":
    evaluate_model()