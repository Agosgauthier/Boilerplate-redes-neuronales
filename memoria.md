# Memoria del Proyecto

## Información general

Este proyecto corresponde al desarrollo de una red neuronal para la clasificación de sitios web legítimos y sitios web de phishing.

El proyecto comenzó a partir de un boilerplate académico preparado para trabajar con redes neuronales, modelos de inteligencia artificial y agentes de inteligencia artificial.

El objetivo actual es desarrollar, entrenar y evaluar un modelo capaz de identificar sitios web potencialmente utilizados para phishing a partir de características de sus URLs y páginas web.

---

## Estado actual del proyecto

El proyecto ya pasó de la etapa inicial de configuración a la etapa de desarrollo y entrenamiento del modelo.

Actualmente se dispone de:

* Estructura base del proyecto.
* Entorno virtual de Python.
* `requirements.txt`.
* `README.md`.
* `AGENT.md`.
* `memoria.md`.
* `comandos.md`.
* `Skill.md`.
* Dataset para clasificación de sitios web.
* Código para cargar el dataset.
* Código para preparar los datos.
* Arquitectura de red neuronal implementada.
* Código de entrenamiento.
* Código de evaluación.
* Modelo entrenado guardado.
* Pruebas del proyecto.
* Repositorio Git local.
* Repositorio remoto en GitHub.

---

## Objetivo de la red neuronal

El objetivo es clasificar sitios web en dos categorías:

```text
0 = sitio legítimo
1 = sitio phishing
```

La red utiliza 30 características de entrada relacionadas con las propiedades de los sitios web.

---

## Dataset

Se utiliza el dataset **Phishing Websites** del UCI Machine Learning Repository.

Características comprobadas:

```text
11.055 registros
30 características
1 variable objetivo
```

El archivo utilizado es:

```text
data/Training Dataset.arff
```

La variable objetivo original es `Result` y contiene los valores:

```text
-1
1
```

Durante la preparación de los datos se transforman a:

```text
-1 → 0
1  → 1
```

La distribución original de las clases es:

```text
1  = 6157 registros
-1 = 4898 registros
```

---

## Preparación de los datos

Los datos se separan en:

```text
X = 30 características
y = variable objetivo
```

La división utilizada es:

```text
80 % → entrenamiento
20 % → prueba
```

Esto produce:

```text
8844 registros → entrenamiento
2211 registros → prueba
```

Durante el entrenamiento se utiliza además un `validation_split` del 10 % sobre el conjunto de entrenamiento.

La división utiliza:

```text
random_state = 42
stratify = y
```

para mantener reproducible la separación de las clases.

---

## Arquitectura actual

La primera arquitectura implementada es una red neuronal densa:

```text
30 características de entrada
        ↓
32 neuronas + ReLU
        ↓
16 neuronas + ReLU
        ↓
1 neurona + Sigmoid
```

El modelo tiene:

```text
1537 parámetros entrenables
```

---

## Configuración del entrenamiento

La configuración actual es:

```text
Framework: TensorFlow / Keras

Optimizador: Adam

Función de pérdida: Binary Crossentropy

Épocas: 20

Batch size: 32

Validation split: 10 %
```

El entrenamiento se realiza mediante:

```bash
python src/train.py
```

---

## Resultado del entrenamiento

La primera versión del modelo obtuvo en el entorno local:

```text
Precisión en prueba: 0.9548
Pérdida en prueba: 0.1063
```

El modelo se guardó en:

```text
models/phishing_model.keras
```

---

## Resultado de la evaluación

La evaluación completa en el entorno local produjo:

```text
Accuracy:  0.9548
Precision: 0.9609
Recall:    0.9578
F1-score:  0.9593
```

En porcentaje:

```text
Accuracy:  95.48 %
Precision: 96.09 %
Recall:    95.78 %
F1-score:  95.93 %
```

La matriz de confusión obtenida fue:

```text
[[ 932   48]
 [  52 1179]]
```

Interpretación:

```text
932  → sitios legítimos correctamente clasificados
48   → sitios legítimos clasificados como phishing
52   → sitios phishing clasificados como legítimos
1179 → sitios phishing correctamente clasificados
```

Los resultados se consideran satisfactorios para la primera versión del modelo.

---

## Archivos principales desarrollados

### Carga de datos

```text
src/data/load_dataset.py
```

Se encarga de cargar el archivo `.arff`, asignar los nombres de las 31 columnas y comprobar el dataset.

### Preparación de datos

```text
src/data/prepare_dataset.py
```

Se encarga de separar características y resultado, transformar las etiquetas y dividir los datos en entrenamiento y prueba.

### Modelo

```text
src/models/phishing_model.py
```

Contiene la arquitectura de la red neuronal y su configuración de compilación.

### Entrenamiento

```text
src/train.py
```

Se encarga de cargar los datos, crear el modelo, entrenarlo, evaluarlo inicialmente y guardar el modelo.

### Evaluación

```text
src/evaluation/evaluate_model.py
```

Calcula:

* Accuracy.
* Precision.
* Recall.
* F1-score.
* Matriz de confusión.

---

## Modelo guardado

El modelo actualmente entrenado se encuentra en:

```text
models/phishing_model.keras
```

---

## Tecnologías utilizadas

```text
Python 3.13
TensorFlow 2.21
Keras
Pandas
NumPy
Scikit-learn
Pytest
Git
GitHub
```

---

## Entorno de ejecución

El proyecto utiliza un entorno virtual:

```text
.venv/
```

El entorno se utiliza para instalar y ejecutar las dependencias del proyecto.

Según la consigna académica, el entorno de ejecución final del código es **CodeLab**.

Durante el desarrollo y las pruebas se utilizó además Google Colab para comprobar la ejecución del proyecto en un entorno en la nube.

---

## Estado del feedback loop

La primera arquitectura produjo resultados satisfactorios:

```text
Accuracy: 95.48 %
Precision: 96.09 %
Recall: 95.78 %
F1-score: 95.93 %
```

Por este motivo, no fue necesario realizar una segunda iteración de la arquitectura.

En futuras iteraciones, si las métricas disminuyen o resultan insuficientes, se podrán modificar:

* cantidad de capas;
* cantidad de neuronas;
* funciones de activación;
* optimizador;
* tasa de aprendizaje;
* número de épocas;
* batch size;
* técnicas de regularización;
* preparación de los datos.

Cada nueva versión deberá compararse con la anterior utilizando las mismas métricas.

---

## Próximos pasos

El desarrollo principal del proyecto ya fue completado.

Queda como trabajo futuro realizar nuevas iteraciones de la arquitectura en caso de que se busque mejorar las métricas obtenidas.

---

## Información importante para futuras interacciones

El proyecto no debe confundirse con el boilerplate inicial entregado como trabajo independiente.

El boilerplate constituye la base del proyecto y el desarrollo actual de la red neuronal se realiza sobre esa misma estructura.

El objetivo actual del proyecto es:

```text
Clasificación de sitios web legítimos y phishing
```

El modelo actual utiliza:

```text
30 características
32 neuronas
16 neuronas
1 salida
```

y obtuvo en el entorno local:

```text
95.48 % de accuracy
95.93 % de F1-score
```

La red neuronal actual debe considerarse la **versión inicial funcional del modelo**.

---

## Ejecución en Google Colab

El proyecto también fue probado en Google Colab utilizando el repositorio de GitHub.

Se comprobó:

* Clonado del repositorio.
* Instalación de dependencias.
* Funcionamiento de TensorFlow.
* Lectura del dataset.
* Creación de la arquitectura.
* Entrenamiento durante 20 épocas.
* Evaluación del modelo.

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

Los resultados obtenidos fueron similares a los del entorno local, confirmando que el proyecto puede ejecutarse correctamente en ambos entornos.

El entorno de Colab mostró un mensaje relacionado con CUDA/GPU, pero este no impidió la ejecución. El entrenamiento y la evaluación finalizaron correctamente utilizando el entorno de ejecución disponible.
