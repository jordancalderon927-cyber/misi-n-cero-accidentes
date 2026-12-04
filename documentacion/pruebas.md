# Registro QA interno
Pruebas automatizadas en Chromium, con HTML, CSS, JavaScript y recursos locales cargados en memoria (el entorno bloquea la navegación a archivos y a servidor local). No equivalen a una prueba del despliegue real.

| Prueba | Resultado |
|---|---|
| 10 retos y 3 opciones, una correcta por reto | OK |
| Partida perfecta: 1000 puntos, 100%, Líder SST | OK |
| Tres errores: cierre con 0 vidas y 3 retos respondidos | OK |
| Reinicio y regreso al inicio | OK |
| Descarga CSV de resultado | OK |
| Generación de QR con URL de ejemplo | OK (generación, no verificación de destino) |
| Modo sin tiempo y diálogo de salida | OK |
| Vista de 375 px: sin desbordamiento horizontal y feedback visible | OK |
| Errores JavaScript durante las pruebas | Ninguno observado |
| Temporizador inicial de 90 segundos | OK |
| Expiración real del temporizador y prueba en celular físico | Pendiente |
| Carga desde servidor público y lectura QR desde otro celular | Pendiente |
| Playtesting con otra ficha y encuesta | Pendiente |

Completar pruebas pendientes al desplegar y registrar hallazgos reales.
