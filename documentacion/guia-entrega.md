# Guion técnico y guía de entrega
**Evaluación individual ADSO 228118 · Competencia 220601501 · RAP 02 y RAP 04**

Mecánica elegida: Simulador de decisiones SST. Objetivo: detectar situaciones peligrosas, diferenciar actos subestándar y condiciones inseguras, aplicar jerarquía de controles y responder a emergencias. Empresa: Souft Clean Group, servicios de limpieza y soporte TI, 12 trabajadores.

## Fase 1. Banco y reglas
10 retos de tres alternativas, con retroalimentación individual por respuesta. Cada reto funciona como nivel de 90 segundos; 3 vidas iniciales; +100 puntos por acierto; −1 vida por error o tiempo agotado. El temporizador se detiene durante la retroalimentación. Fin por diez retos o cero vidas. Efectividad = aciertos / 10 × 100 (pendientes no suman). Clasificación: 0–50% Observador Inicial, 60–80% Vigía Preventivo, 90–100% Líder SST. Modo opcional sin límite de tiempo por accesibilidad. Los resultados no certifican competencias.

|Nivel|Caso catálogo|Área y peligro|Control|
|---|---|---|---|
|1|01|Pasillos y baños, seguridad locativa|Administrativo|
|2|02|Gabinete químico, químico|Administrativo|
|3|05|Sala TI, eléctrico|Sustitución y administrativo|
|4|06|Sala TI, biomecánico|Ingeniería|
|5|08|Sala TI, físico (iluminación)|Ingeniería|
|6|09|Limpieza, químico|EPP y administrativo|
|7|12|Soporte TI, psicosocial|Administrativo|
|8|13|Oficinas, biomecánico|Administrativo (pausas activas)|
|9|16|Almacén, biomecánico|Ingeniería y administrativo|
|10|11 + UML|Sala TI, emergencia tecnológica|Administrativo|

Se cubren cinco clases GTC 45: condiciones de seguridad, químico, biomecánico, físico y psicosocial. Consultar `data/retos_sst.json` para todas las respuestas, daños y retroalimentaciones. La clasificación de acto/condición en el juego corresponde a la situación planteada.

## Fase 2. UX
Bocetos: `bocetos.html` (cuatro vistas). Pantalla inicial con instrucciones; juego con HUD; modal de aprendizaje; cierre con porcentaje, clasificación, revisión y reinicio. Contraste, botones grandes, foco visible, reducción de movimiento, sonido opcional y modo sin tiempo.

## Fase 3. Desarrollo
HTML5, CSS3, JS sin frameworks, datos JSON independientes, escenas SVG locales, temporizador y retroalimentación visual/sonora. Descarga CSV de resultado por partida. El sistema no guarda datos personales ni comparte resultados automáticamente.

## Fase 4. QA y publicación
Consulta `pruebas.md` y README. Publica en Vercel/Render; prueba el enlace externo; genera QR con URL pública definitiva desde el juego.

## Fase 5. Exposición y validación cruzada
- Preparación (10 min): pedir apoyo del instructor, conseguir otra ficha, mostrar QR sin explicar respuestas.
- Prueba (20 min): regla de silencio UX. Observar dudas, dificultades, preguntas y omisiones. Pedir que descarguen su resultado; identificar con códigos anónimos.
- Cierre pedagógico (15 min, con conversatorio de 5 min): revisar los retos más fallados y relacionarlos con el área de la ficha invitada.
- Microencuesta (15 min): trasladar las 10 preguntas de `encuesta.md` a Google Forms o Microsoft Forms; una opción correcta por pregunta. Recoger los datos reales.
- Completar `observaciones.csv` y `informe-validacion.md`. No inventar resultados. Registrar cualquier pregunta sobre cómo jugar o por qué se perdió una vida como hallazgo de UX/SST, no como error del usuario.
