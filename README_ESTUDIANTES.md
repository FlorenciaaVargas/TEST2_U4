# Test 9 — Calidad de datos y particiones

La tabla `datos_calidad_test09.csv` contiene defectos INTENCIONALES: valores faltantes, unidad variable para deflexión, duplicación y geometría imposible. **No invente mediciones ni atribuya datos a MAPDL.**

1. Documente una política reproducible para cada defecto.
2. Entregue `datos_limpios.csv` con `delta_mm` homogénea y unidades declaradas.
3. Entregue `reporte_calidad.json`: filas originales/finales, faltantes, duplicados, unidades reconvertidas y filas rechazadas.
4. Construya `particiones.json` con identificadores de vigas sin intersecciones (train/validation/test), o justifique si la muestra es demasiado pequeña para evaluar de manera estable.
5. Explique por qué el escalamiento (si se usa) debe estimarse solo sobre train.

**Informe:** 1–2 páginas en LaTeX con tabla antes/después, decisión sobre anomalías y límite de inferencia. No se exige entrenar una red en esta sesión de clínica.

**Moodle:** `T09_ApellidoNombre.pdf` y `T09_ApellidoNombre.zip`; cuestionario separado.
