# Test 9 — Auditoría estructural

Requisitos: Python 3 y pandas. Instalar con `python -m pip install pandas`.
Ejecutar `python inicio_auditoria.py` desde cualquier directorio. Genera CSV limpio y ambos JSON junto al script. El original no se modifica. Las filas de datos empiezan en 1; la línea CSV incluye cabecera. Se eliminan faltantes, copias exactas excedentes, dimensiones no positivas y unidades desconocidas; no se imputan valores. Se convierten m a mm con factor 1000. La partición por viga usa semilla 42 y proporciones aproximadas 60/20/20. No se escala ni entrena un modelo.

Compilar informe: `pdflatex informe.tex`, `biber informe`, `pdflatex informe.tex` dos veces. El informe está personalizado para Florencia Vargas Garrido. Revisar la declaración de IA y reproducir el script antes de enviar. No se creó repositorio remoto ni commit; si Moodle lo solicita, registrar el commit real de los archivos entregados.

El informe utiliza la plantilla entregada, con cuerpo en main_sections.tex y bibliografía en bibfile.bib.
