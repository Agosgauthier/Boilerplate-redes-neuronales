# Comandos del Proyecto

## Propósito

Este archivo contiene los comandos y procedimientos que el agente de inteligencia artificial puede utilizar para trabajar de manera autónoma y eficiente sobre el proyecto de Redes Neuronales.

Los comandos están organizados por categoría para facilitar su consulta.

---

## 1. Verificar la ubicación del proyecto

Para comprobar cuál es la carpeta raíz del repositorio Git:

```bash
git rev-parse --show-toplevel
```

---

## 2. Activar el entorno virtual

En Git Bash:

```bash
source .venv/Scripts/activate
```

En Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

---

## 3. Instalar dependencias

Para instalar las dependencias definidas en `requirements.txt`:

```bash
python -m pip install -r requirements.txt
```

Para instalar TensorFlow:

```bash
python -m pip install tensorflow
```

---

## 4. Verificar TensorFlow

```bash
python -c "import tensorflow as tf; print('TensorFlow:', tf.__version__)"
```

---

## 5. Comprobar el dataset

Para comprobar la cantidad de registros y columnas del dataset:

```bash
python -c "import pandas as pd; df=pd.read_csv('data/Training Dataset.arff', comment='@', header=None); print('Filas:', df.shape[0]); print('Columnas:', df.shape[1]); print(df.head())"
```

---

## 6. Cargar el dataset

El archivo:

```text
data/Training Dataset.arff
```

se puede comprobar mediante:

```bash
python src/data/load_dataset.py
```

Este comando muestra:

* cantidad de filas;
* cantidad de columnas;
* primeras filas;
* distribución de la variable `Result`.

---

## 7. Preparar el dataset

Para separar las características y la variable objetivo y dividir los datos en entrenamiento y prueba:

```bash
python src/data/prepare_dataset.py
```

La configuración actual utiliza:

* 80 % para entrenamiento.
* 20 % para prueba.
* separación estratificada.
* `random_state = 42`.

---

## 8. Comprobar el modelo

Para crear y mostrar la arquitectura de la red neuronal:

```bash
python src/models/phishing_model.py
```

La arquitectura actual utiliza:

```text
30 entradas
↓
32 neuronas + ReLU
↓
16 neuronas + ReLU
↓
1 neurona + Sigmoid
```

---

## 9. Comprobar la sintaxis

Para comprobar la sintaxis de los archivos principales:

```bash
python -m py_compile src/models/phishing_model.py src/train.py
```

---

## 10. Entrenar el modelo

Para entrenar la red neuronal:

```bash
python src/train.py
```

El entrenamiento actual utiliza:

* 20 épocas.
* batch size de 32.
* optimizador Adam.
* Binary Crossentropy.
* 10 % de validación.

El modelo entrenado se guarda en:

```text
models/phishing_model.keras
```

---

## 11. Evaluar el modelo

Para calcular las métricas del modelo:

```bash
PYTHONPATH=src python src/evaluation/evaluate_model.py
```

Las métricas obtenidas actualmente son:

```text
Accuracy:  0.9548
Precision: 0.9609
Recall:    0.9578
F1-score:  0.9593
```

También se muestra la matriz de confusión.

---

## 12. Ejecutar las pruebas

Para ejecutar las pruebas automatizadas:

```bash
pytest
```

También se puede ejecutar el archivo de pruebas directamente:

```bash
pytest tests/test_train.py
```

---

## 13. Git

Para comprobar el estado del repositorio:

```bash
git status
```

Para ver los commits:

```bash
git log --oneline
```

Para agregar cambios:

```bash
git add .
```

Para crear un commit:

```bash
git commit -m "mensaje del commit"
```

Para enviar cambios al repositorio remoto:

```bash
git push
```

Para comprobar los repositorios remotos:

```bash
git remote -v
```

---

## 14. Feedback Loop

Cuando sea necesario mejorar el modelo:

```text
Evaluar
   ↓
Analizar métricas
   ↓
Modificar arquitectura o configuración
   ↓
Entrenar nuevamente
   ↓
Evaluar nuevamente
   ↓
Comparar resultados
```

Las principales configuraciones que pueden modificarse son:

* número de capas;
* número de neuronas;
* funciones de activación;
* optimizador;
* tasa de aprendizaje;
* épocas;
* batch size;
* regularización.

Toda modificación debe evaluarse utilizando las mismas métricas para poder comparar versiones.

---

## 15. Orden recomendado de ejecución

Cuando se trabaje desde cero, se recomienda seguir este orden:

```text
1. Activar .venv
2. Comprobar TensorFlow
3. Comprobar dataset
4. Cargar dataset
5. Preparar dataset
6. Comprobar arquitectura
7. Entrenar modelo
8. Evaluar modelo
9. Ejecutar pruebas
10. Guardar cambios en Git
11. Subir cambios a GitHub
```
