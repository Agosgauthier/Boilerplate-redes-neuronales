# Skills del Agente

## Propósito

Este archivo define las habilidades disponibles para el agente de inteligencia artificial que trabaja sobre el proyecto de Redes Neuronales.

Cada skill describe una capacidad específica, cuándo debe utilizarse y cuál es el procedimiento recomendado para ejecutarla.

El agente debe seleccionar la habilidad adecuada según la tarea solicitada.

---

## 1. Análisis del proyecto

### Objetivo

Permitir que el agente comprenda la estructura y el estado actual del proyecto antes de realizar modificaciones.

### Cuándo utilizarla

Debe utilizarse:

- Al comenzar una tarea nueva.
- Cuando el agente no conozca la estructura actual.
- Antes de realizar modificaciones importantes.
- Cuando exista un error y sea necesario analizar su contexto.

### Procedimiento

1. Revisar `README.md`.
2. Revisar `AGENT.md`.
3. Revisar `memoria.md`.
4. Revisar `comandos.md`.
5. Revisar `Skill.md`.
6. Revisar la estructura de carpetas.
7. Revisar los archivos relacionados con la tarea.
8. Revisar el estado de Git.

### Comandos útiles

```bash
ls -la
git status
git rev-parse --show-toplevel