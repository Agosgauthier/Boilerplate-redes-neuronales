# AGENT.md

## Propósito

Este archivo contiene las instrucciones que debe seguir el agente de inteligencia artificial que trabaje sobre el proyecto de Redes Neuronales.

El objetivo del agente es comprender la estructura del proyecto, ejecutar tareas de manera autónoma y eficiente, mantener el código organizado, realizar pruebas, evaluar los modelos y documentar los cambios realizados.

---

## Contexto del proyecto

El proyecto está desarrollado en Python y tiene como objetivo desarrollar una red neuronal para la **clasificación de sitios web legítimos y sitios web de phishing**.

El proyecto utiliza un dataset con características de sitios web y una red neuronal densa implementada mediante TensorFlow y Keras.

Actualmente el modelo recibe **30 características** de cada sitio web y devuelve una clasificación binaria:

```text
0 = sitio legítimo
1 = sitio phishing
```

El proyecto también conserva la estructura de boilerplate preparada para trabajar con agentes de inteligencia artificial, datos, modelos, experimentaciones y pruebas.

---

## Objetivo del modelo

El objetivo principal del modelo es detectar sitios web potencialmente utilizados para phishing a partir de características asociadas a sus URLs y páginas web.

El flujo general del proyecto es:

```text
Dataset
   ↓
Carga de datos
   ↓
Preparación de datos
   ↓
Separación entrenamiento/prueba
   ↓
Red neuronal
   ↓
Entrenamiento
   ↓
Evaluación
   ↓
Mejora del modelo
```

---

## Dataset

El proyecto utiliza el dataset **Phishing Websites** del UCI Machine Learning Repository.

Características principales:

* 11.055 registros.
* 30 características de entrada.
* 1 variable objetivo denominada `Result`.
* Problema de clasificación binaria.

Archivo utilizado:

```text
data/Training Dataset.arff
```

La columna `Result` se transforma durante la preparación de datos:

```text
-1 → 0 → sitio legítimo
 1 → 1 → sitio phishing
```

---

## Arquitectura actual

La primera arquitectura implementada es una red neuronal densa:

```text
Entrada: 30 características
        ↓
Dense: 32 neuronas + ReLU
        ↓
Dense: 16 neuronas + ReLU
        ↓
Dense: 1 neurona + Sigmoid
```

El modelo utiliza:

* Optimizador: Adam.
* Función de pérdida: Binary Crossentropy.
* Métrica principal durante el entrenamiento: Accuracy.

---

## Entrenamiento

La preparación actual utiliza:

* 80 % de los registros para entrenamiento.
* 20 % de los registros para prueba.
* 10 % del conjunto de entrenamiento para validación.
* 20 épocas.
* Batch size de 32.
* `random_state = 42`.
* Separación estratificada de las clases.

El entrenamiento se ejecuta mediante:

```bash
python src/train.py
```

El modelo entrenado se guarda como:

```text
models/phishing_model.keras
```

---

## Evaluación

El modelo debe evaluarse mediante:

* Accuracy.
* Precision.
* Recall.
* F1-score.
* Matriz de confusión.

La evaluación se ejecuta mediante:

```bash
PYTHONPATH=src python src/evaluation/evaluate_model.py
```

La primera evaluación obtuvo:

```text
Accuracy:  0.9548
Precision: 0.9609
Recall:    0.9578
F1-score:  0.9593
```

Estos resultados se consideran satisfactorios para la primera versión del modelo.

---

## Estructura del proyecto

```text
Boilerplate-redes-neuronales/
│
├── configs/
│   └── .gitkeep
│
├── data/
│   ├── .gitkeep
│   └── Training Dataset.arff
│
├── models/
│   ├── .gitkeep
│   └── phishing_model.keras
│
├── notebooks/
│   └── .gitkeep
│
├── src/
│   ├── data/
│   │   ├── load_dataset.py
│   │   └── prepare_dataset.py
│   │
│   ├── evaluation/
│   │   └── evaluate_model.py
│   │
│   ├── models/
│   │   └── phishing_model.py
│   │
│   └── train.py
│
├── tests/
│   ├── .gitkeep
│   └── test_train.py
│
├── .gitignore
├── AGENT.md
├── comandos.md
├── memoria.md
├── README.md
├── requirements.txt
└── Skill.md
```

---

## Instrucciones para el agente

El agente debe:

1. Comprender el objetivo del proyecto antes de realizar modificaciones.
2. Mantener la separación entre datos, código, modelos, evaluación y pruebas.
3. No modificar el dataset original salvo que sea estrictamente necesario.
4. Verificar los cambios ejecutando las pruebas correspondientes.
5. Evaluar cualquier cambio realizado en la arquitectura mediante las métricas del proyecto.
6. Documentar cambios importantes realizados sobre el modelo.
7. Mantener los nombres y rutas de archivos consistentes.
8. Evitar eliminar información existente sin verificar previamente su utilidad.
9. Mantener el código simple, organizado y reproducible.
10. Registrar cambios relevantes para futuras interacciones en `memoria.md`.

---

## Feedback Loop

El agente puede participar en un proceso iterativo de mejora.

Cuando una evaluación produzca resultados insuficientes, el agente debe:

```text
Evaluar modelo
      ↓
Analizar métricas
      ↓
Identificar problema
      ↓
Proponer modificación
      ↓
Modificar arquitectura/configuración
      ↓
Entrenar nuevamente
      ↓
Evaluar nuevamente
      ↓
Comparar resultados
```

Los posibles cambios incluyen:

* número de capas;
* número de neuronas;
* funciones de activación;
* optimizador;
* tasa de aprendizaje;
* número de épocas;
* tamaño del batch;
* regularización;
* preparación de los datos.

Toda modificación debe compararse con la versión anterior.

---

## Pruebas

Antes de considerar una modificación terminada, el agente debe comprobar que el código puede ejecutarse correctamente.

Las pruebas se encuentran en:

```text
tests/
```

El archivo principal de pruebas es:

```text
tests/test_train.py
```

Las pruebas deben ejecutarse mediante:

```bash
pytest
```

---

## Entorno

El proyecto utiliza un entorno virtual de Python:

```text
.venv/
```

Las principales tecnologías utilizadas son:

* Python.
* Pandas.
* NumPy.
* Scikit-learn.
* TensorFlow.
* Keras.
* Pytest.
* Git.
* GitHub.

La ejecución final del código debe poder realizarse en **CodeLab**, de acuerdo con los requerimientos de la consigna.

---

## Comandos principales

### Activar entorno virtual

```bash
source .venv/Scripts/activate
```

### Cargar dataset

```bash
python src/data/load_dataset.py
```

### Preparar dataset

```bash
python src/data/prepare_dataset.py
```

### Entrenar modelo

```bash
python src/train.py
```

### Evaluar modelo

```bash
PYTHONPATH=src python src/evaluation/evaluate_model.py
```

### Ejecutar pruebas

```bash
pytest
```

---

## Regla principal

Antes de modificar el modelo, el agente debe verificar:

1. Que el dataset se pueda cargar.
2. Que los datos se preparen correctamente.
3. Que la arquitectura sea compatible con los datos.
4. Que el entrenamiento finalice correctamente.
5. Que las métricas puedan calcularse.
6. Que las pruebas continúen funcionando.

El objetivo es mantener el proyecto reproducible, organizado y preparado para futuras iteraciones.
