# Nova: competitive audit

Dec 15, 2026 · @Enzo

## Objetivo y alcance

Esta auditoría busca identificar y entender qué tan efectivos son los productos y funciones que hoy usan estudiantes universitarios para organizar la cursada y sostenerla, y ubicar dónde Nova puede diferenciarse.

- **Usuario.** Estudiante universitario en Argentina, sobre todo en los primeros años, que arma su semana con varias herramientas sueltas.
- **Qué se compara.** Funciones de planificación, fechas, foco, grupos, apuntes, mapa de lugares y asistencia con IA.
- **Cómo se mide la efectividad.** Cuatro criterios: cobertura de la tarea, evidencia pública de resultados, fricción de uso (costo, curva de aprendizaje, límites del plan gratis) y encaje con el contexto argentino.
- **Límite del método.** Es un análisis de información pública, sin pruebas con usuarios. Ningún producto auditado publica evidencia de que mejore la permanencia en la carrera; lo que hay son cifras de uso y descripciones del propio fabricante.

## Competidores y criterio de selección

Se eligieron diez grupos de productos en seis categorías, por la tarea que un estudiante hoy le encarga a cada uno. Los marcados con "oficial" se verificaron en la página del fabricante el 15/12/2026; el resto sale de reseñas y notas de prensa.

| Producto | Categoría | Por qué está en la auditoría | Verificación |
| --- | --- | --- | --- |
| [My Study Life](https://www.mystudylife.com/) | Planificador para estudiantes | Es el competidor más directo: horarios, tareas, exámenes y recordatorios | Oficial |
| [Notion (plan Education)](https://www.notion.com/product/notion-for-education) | Espacio de trabajo general | Alternativa gratis y flexible a la que migran muchos estudiantes | Oficial |
| Google Calendar con Tasks, Todoist, TickTick | Agenda y tareas generales | Lo que ya tiene instalado la mayoría | Reseñas |
| [Forest](https://www.forestapp.cc/) | Foco | Temporizador con compromiso social | Oficial |
| Focus To-Do | Foco | Pomodoro combinado con lista de tareas | Reseñas |
| ChatGPT (modo estudio) y NotebookLM | Asistente de IA | Reemplazan parte del resumen y la práctica | Reseñas |
| [Studocu](https://www.studocu.com/) | Apuntes compartidos | Escala global en intercambio de apuntes y IA | Reseñas y prensa |
| [Study Together (Discord)](https://discord.com/servers/study-together--595999872222756885) | Comunidad de estudio | Más de un millón de miembros que estudian en vivo | Página del servidor |
| Grupos de WhatsApp y Facebook | Comunidad informal | Es donde hoy se arman los grupos por materia | Estudio chico |
| [SIU Guaraní](https://www.siu.edu.ar/siu-guarani/) | Sistema institucional | Tiene las fechas oficiales de cursadas y exámenes | Oficial |

## Matriz de funciones

Ningún competidor cubre a la vez plan, foco, grupos por materia, apuntes y mapa de lugares. "Sin dato" indica que la página oficial no lo menciona; no significa que la función no exista.

| Función | Nova | My Study Life | Notion | Forest | Studocu | SIU Guaraní |
| --- | --- | --- | --- | --- | --- | --- |
| Tareas y plan de estudio | Sí | Sí | Sí | No | Sin dato | No |
| Fechas de exámenes y entregas | Sí, cargadas a mano | Sí, y sincroniza con otros calendarios | Sí (Notion Calendar) | No | Sin dato | Sí, oficiales |
| Recordatorios | No, marcado como próximamente | Sí | Sin dato | No | Sin dato | Sí, en su app si la institución los envía |
| Temporizador de foco | Sí | Sí (Pomodoro) | Sin dato | Sí, con bloqueo de apps | No | No |
| Grupos o foro por materia | Sí, con contenido de ejemplo | No | Parcial (invitar a colaborar) | Parcial (sesión compartida) | Parcial (espacios compartidos) | Parcial (contacto con docentes) |
| Apuntes | Sí, solo en el navegador | No | Sí | No | Sí, a gran escala | No |
| Mapa de lugares para estudiar | Sí, 27 lugares | No | No | No | No | No |
| Asistencia con IA | No | Sí (Scout, con límite gratis) | Sí (prueba en plan gratis) | No | Sí | No |
| Sincronización entre dispositivos | No | Sí | Sin dato | Sí | Sin dato | Sin dato |
| Datos oficiales de la facultad | No | No | No | No | No | Sí |

Nova hoy es un prototipo que guarda todo en el navegador de cada persona. Las filas de sincronización y datos oficiales dependen de un backend.

## Efectividad de cada producto

La evidencia pública mide uso y alcance, no si el estudiante sostiene la cursada. Lo que cada producto resuelve bien se apoya en lo que dice su página; la fricción sale de la misma página o de reseñas independientes.

| Producto | Qué resuelve bien | Evidencia de efectividad | Fricción o límite |
| --- | --- | --- | --- |
| My Study Life | Horarios, tareas, exámenes y recordatorios en un solo planificador, con sincronización con Google, Apple y Outlook | Sin estudios de resultados en su página | La cuenta gratis permite hasta cinco tareas a la vez; la IA (Scout) se limita a la primera armada del horario y unas pocas consultas. El plan pago cuesta USD 6,99 por mes |
| Notion (plan Education) | Flexibilidad: notas, planificador y proyectos en un solo lugar, gratis con mail institucional | Reseñas lo recomiendan, sin medición de resultados | Requiere armar la estructura propia, con curva de aprendizaje [según una reseña](https://www.slashgear.com/1500314/best-free-notion-templates-for-students). Pide verificar el mail institucional una vez al año |
| Forest | Compromiso: el árbol muere si salís de la app; la sesión compartida suma presión social | Su página informa más de 2 millones de árboles plantados, una cifra de impacto ambiental y no de estudio | Solo foco: no tiene tareas ni fechas. Las funciones avanzadas son de pago y la versión gratis muestra anuncios |
| Studocu | Intercambio de apuntes a escala: según una [nota patrocinada](https://tech.eu/2026/01/27/how-studocu-is-redefining-exam-prep-with-ai-and-over-50-million-documents/), 60 millones de usuarios mensuales | Cifras de uso del propio fabricante | Modelo de dar apuntes para acceder a más y paywall según [reseñas](https://blaze.today/blog/studocu-alternatives/); contenido de otras universidades, no de la cursada propia |
| Study Together (Discord) | Estudio en vivo con cámara, con más de un millón de miembros según [la página del servidor](https://discord.com/servers/study-together--595999872222756885) | La página cita que estudiar con otros mejora el foco, sin fuente | Comunidad abierta y global, sin vínculo con la materia ni la facultad |
| Grupos de WhatsApp y Facebook | Ya están instalados y la gente los usa: 90 % de 80 estudiantes consultados los usa para la cursada | Muestra chica | Mezclan apuntes, avisos y charla en un chat sin orden; sin fechas ni plan |
| SIU Guaraní | Datos oficiales: inscripción a cursadas y exámenes, notas, calendario de evaluaciones e historia académica | Sin dato público de uso verificado | Los avisos de su app dependen de que cada institución los envíe. No ayuda a planificar el estudio |
| ChatGPT y NotebookLM | Resumen y práctica a partir de los propios apuntes | Sin estudio de resultados en las fuentes revisadas | No conocen el calendario ni el grupo de la persona; no organizan la semana |

## Hallazgos y espacio para Nova

Cada función de Nova ya existe en algún producto gratuito; lo que ningún competidor auditado ofrece junto es la combinación por materia, en el contexto de la universidad argentina.

1. **"Todo en un lugar" no alcanza como diferencia.** Planificar, medir el foco y compartir apuntes están resueltos por separado, casi siempre gratis.
2. **El hueco defendible es lo local y lo por materia.** Grupos por cátedra, fechas de mesas de examen y lugares para estudiar en la ciudad no aparecen en ningún competidor revisado. Es una ausencia en esta búsqueda, no una prueba de que no exista.
3. **El mapa de lugares es la función más distintiva.** Ningún competidor lo ofrece y Nova ya lo tiene con 27 lugares. Falta saber si los estudiantes lo valoran.
4. **Los recordatorios son paridad mínima.** My Study Life los incluye y un calendario sin avisos pierde frente a Google Calendar. Hoy Nova los marca como próximamente.
5. **La IA ya es esperable.** My Study Life, Notion y Studocu la incluyen. Nova necesita una postura explícita: IA sobre los propios apuntes y el plan, o decisión de dejarla fuera del primer alcance. El README ya la plantea como integración posible.
6. **SIU Guaraní es el vecino clave, no un rival.** Tiene las fechas oficiales y no ayuda a planificar. Una integración sería el mayor valor, y depende de si el SIU permite acceso externo.
7. **Los apuntes no compiten en escala.** Nova está más cerca de un grupo cerrado por materia, como los de WhatsApp, y necesita moderación.

Para validar con estudiantes: qué herramientas usan hoy en una semana de parciales, qué les falta de ellas y si cambiarían por una sola app que tenga grupos por materia y lugares para estudiar.

## Qué falta verificar y fuentes

- **Studocu, Focus To-Do, Todoist, TickTick, ChatGPT y NotebookLM.** Se tomaron de reseñas y notas de prensa; falta confirmar funciones y precios en sus páginas oficiales.
- **SIU Guaraní.** La app con avisos y sincronización con el calendario personal se confirmó en su ficha de la App Store y en un boletín del SIU; los avisos los envía cada institución. El 92 % de uso no se pudo confirmar y se retiró del documento.
- **Estudio de WhatsApp.** La muestra es de 80 estudiantes.
- **Cifra de Studocu.** Los 60 millones de usuarios mensuales vienen de una nota patrocinada por la propia empresa.
- **Efectividad real.** Esta auditoría no mide resultados; para eso hacen falta las pruebas con usuarios de Nova.

**Fuentes abiertas el 15/12/2026:** [My Study Life](https://www.mystudylife.com/), [Forest](https://www.forestapp.cc/), [SIU Guaraní](https://www.siu.edu.ar/siu-guarani/), [Notion for Education](https://www.notion.com/product/notion-for-education).

**Fuentes del SIU Guaraní:** [ficha de la App Store](https://apps.apple.com/at/app/siu-guarani/id1436509732), [boletín InfoSIU 101](https://www.siu.edu.ar/rd/InfoSIU/infosiu_101.pdf).

**Fuentes secundarias:** [Studocu en tech.eu (patrocinado)](https://tech.eu/2026/01/27/how-studocu-is-redefining-exam-prep-with-ai-and-over-50-million-documents/), [alternativas a Studocu](https://blaze.today/blog/studocu-alternatives/), [servidor Study Together](https://discord.com/servers/study-together--595999872222756885), [plantillas de Notion para estudiantes](https://www.slashgear.com/1500314/best-free-notion-templates-for-students).
