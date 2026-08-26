# Proyecto Redes Neuronales

Proyecto para el desarrollo, entrenamiento y evaluación de una red neuronal orientada a la detección de sitios web sospechosos o de phishing.

El proyecto parte de un boilerplate base preparado para trabajar con modelos de inteligencia artificial y agentes de inteligencia artificial.

## 📌 Objetivo

Desarrollar una red neuronal capaz de clasificar sitios web como:

* **0 = sitio legítimo**
* **1 = sitio phishing**

La clasificación se realiza a partir de 30 características asociadas a cada sitio web.

## 🎯 Objetivos específicos

* Crear una estructura base para proyectos de redes neuronales.
* Preparar el entorno de desarrollo en Python.
* Obtener y preparar un dataset adecuado para el problema.
* Separar los datos de entrada de la variable objetivo.
* Dividir los datos en entrenamiento y prueba.
* Diseñar una arquitectura de red neuronal para clasificación binaria.
* Implementar la arquitectura utilizando TensorFlow y Keras.
* Entrenar el modelo.
* Evaluar el modelo mediante accuracy, precision, recall y F1-score.
* Analizar los resultados mediante una matriz de confusión.
* Guardar el modelo entrenado.
* Ajustar la arquitectura en caso de obtener resultados insuficientes.
* Preparar el proyecto para incorporar agentes de inteligencia artificial capaces de analizar resultados y proponer mejoras.
* Mantener el proyecto versionado mediante Git y GitHub.

## 🔐 Problema a resolver

El proyecto busca detectar sitios web potencialmente utilizados para phishing.

La red neuronal recibe como entrada características como:

* existencia de una dirección IP;
* longitud de la URL;
* utilización de servicios de acortamiento;
* presencia del símbolo `@`;
* redirecciones;
* utilización de HTTPS;
* subdominios;
* antigüedad del dominio;
* tráfico web;
* Page Rank;
* indexación en Google;
* entre otras características.

A partir de estas características, el modelo determina si el sitio pertenece a la clase legítima o a la clase phishing.

## 📊 Dataset

Se utiliza el dataset **Phishing Websites** del **UCI Machine Learning Repository**.

Características del dataset:

* **11.055 registros**
* **30 características**
* **1 variable objetivo**
* Tarea: clasificación
* Tipo de datos: enteros

Archivo utilizado:

```text
data/Training Dataset.arff
```

Fuente:

UCI Machine Learning Repository — Phishing Websites

https://archive.ics.uci.edu/dataset/327/phishing+websites

## 🧠 Arquitectura de la red neuronal

Se utiliza una red neuronal densa para clasificación binaria.

```text
Entrada: 30 características
        ↓
Dense: 32 neuronas - ReLU
        ↓
Dense: 16 neuronas - ReLU
        ↓
Dense: 1 neurona - Sigmoid
```

La arquitectura cuenta con:

* 30 entradas;
* 32 neuronas en la primera capa;
* 16 neuronas en la segunda capa;
* 1 neurona en la capa de salida.

La función `ReLU` se utiliza en las capas ocultas y `Sigmoid` en la salida para obtener la probabilidad de pertenencia a la clase phishing.

## ⚙️ Configuración del entrenamiento

El modelo se entrena utilizando:

* **Framework:** TensorFlow / Keras
* **Optimizador:** Adam
* **Función de pérdida:** Binary Crossentropy
* **Épocas:** 20
* **Batch size:** 32
* **Datos de entrenamiento:** 8.844 registros
* **Datos de prueba:** 2.211 registros
* **Validation split:** 10%

## 📈 Resultados obtenidos

La primera versión del modelo obtuvo los siguientes resultados sobre el conjunto de prueba:

```text
Accuracy:  0.9548
Precision: 0.9609
Recall:    0.9578
F1-score:  0.9593
```

Equivalente aproximadamente a:

```text
Accuracy:  95,48 %
Precision: 96,09 %
Recall:    95,78 %
F1-score:  95,93 %
```

### Matriz de confusión

```text
[[ 932   48]
 [  52 1179]]
```

Interpretación:

* 932 sitios legítimos fueron clasificados correctamente.
* 48 sitios legítimos fueron clasificados como phishing.
* 52 sitios phishing fueron clasificados como legítimos.
* 1179 sitios phishing fueron clasificados correctamente.

Los resultados obtenidos son satisfactorios para esta primera arquitectura, por lo que se mantiene como modelo inicial.

## 🔄 Feedback Loop

El proyecto contempla un proceso de mejora iterativa.

Si los resultados de evaluación fueran insuficientes, el agente podría analizar las métricas obtenidas y proponer cambios en:

* cantidad de capas;
* cantidad de neuronas;
* funciones de activación;
* tasa de aprendizaje;
* número de épocas;
* tamaño del batch;
* otras configuraciones del entrenamiento.

Luego se volvería a entrenar el modelo y se compararían los resultados con la versión anterior.

## 📁 Estructura actual del proyecto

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

## 🛠️ Tecnologías

* Python 3.13
* TensorFlow 2.21
* Keras
* Pandas
* NumPy
* Scikit-learn
* Pytest
* Git
* GitHub

## 🧪 Ejecución

Para cargar y comprobar el dataset:

```bash
python src/data/load_dataset.py
```

Para preparar los datos:

```bash
python src/data/prepare_dataset.py
```

Para entrenar el modelo:

```bash
python src/train.py
```

Para evaluar el modelo:

```bash
PYTHONPATH=src python src/evaluation/evaluate_model.py
```

## 🤖 Agente de Inteligencia Artificial

El proyecto se encuentra preparado para trabajar con agentes de inteligencia artificial mediante los archivos:

* `AGENT.md`
* `memoria.md`
* `comandos.md`
* `Skill.md`

Estos archivos contienen información, instrucciones, memorias y procedimientos necesarios para que el agente pueda comprender el proyecto y ejecutar tareas de manera autónoma.

## 💻 Entorno de ejecución

El código del proyecto debe poder ejecutarse mediante **CodeLab**, según los requerimientos establecidos para el trabajo.

El entorno local de desarrollo utilizado durante la implementación es un entorno virtual de Python (`.venv`) dentro del proyecto.

## 📚 Documentación

La información sobre el desarrollo, funcionamiento y evolución del proyecto se encuentra documentada en:

* `README.md`
* `AGENT.md`
* `memoria.md`
* `comandos.md`
* `Skill.md`

## ☁️ Ejecución en Google Colab

El proyecto fue probado también en **Google Colab**, utilizando el repositorio de GitHub como fuente del código.

El procedimiento realizado fue:

1. Clonar el repositorio desde GitHub.
2. Instalar las dependencias del proyecto.
3. Verificar el funcionamiento de TensorFlow.
4. Comprobar la lectura del dataset.
5. Ejecutar la creación de la red neuronal.
6. Entrenar el modelo durante 20 épocas.
7. Evaluar el modelo mediante accuracy, precision, recall y F1-score.

Resultados obtenidos en Google Colab:

```text
Accuracy:  0.9557
Precision: 0.9457
Recall:    0.9764
F1-score:  0.9608
```

Matriz de confusión:

```text
[[ 911   69]
 [  29 1202]]
```

El modelo pudo entrenarse y evaluarse correctamente en Google Colab.

El mensaje relacionado con CUDA/GPU no impidió la ejecución del modelo, ya que TensorFlow continuó utilizando el entorno de ejecución disponible.
