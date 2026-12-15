# Pruebas de casos límite

Se probó el demo de Nova en un navegador automatizado (Chromium, pantalla de 390 × 844 px) contra una copia local del repo. Cada punto de la lista de seis categorías se probó con cuentas nuevas, entradas fuera de lo normal y fallas provocadas.

## Resumen

| Categoría | Qué se probó | Resultado |
|---|---|---|
| 1. Estado vacío | Cuenta nueva sin datos en metas, calendario, apuntes, plan, grupos y mapa | Cumple. Cada pantalla explica qué falta y qué hacer |
| 2. Entradas inválidas | Mail incompleto, mail con espacios y mayúsculas, texto con código, textos de 50.000 y 100.000 caracteres, evento repetido, Enter en el buscador de grupos | Cumple tras 2 correcciones |
| 3. Flujos interrumpidos | Recargar a mitad de un evento, recargar con el temporizador en marcha, almacenamiento lleno, recargar sin conexión | Parcial. 2 correcciones y 2 puntos abiertos |
| 4. Acciones repetidas | Tres toques seguidos en Guardar, registro con un mail ya usado | Cumple tras 1 corrección |
| 5. Estados desactualizados | Sesión de una cuenta borrada, datos guardados con formato viejo, datos corruptos | Cumple tras 2 correcciones |
| 6. Dependencias caídas | Mapa sin la librería, sin la lista de lugares, sin conexión | Cumple tras 2 correcciones |

## Registro con un mail ya usado

Probado y cumple. Registrar un mail que ya tiene cuenta muestra "Ese mail ya tiene una cuenta. Iniciá sesión." y no crea otra. Lo mismo pasa con el mail escrito con mayúsculas o espacios y con la cuenta de prueba.

## Fallas encontradas y corregidas

| # | Falla | Qué pasaba | Corrección |
|---|---|---|---|
| 1 | Mapa en blanco | Al entrar por 17 de las 18 páginas de sección, la política de contenido no permitía los mosaicos del mapa | Se igualó la política en las 18 páginas |
| 2 | Buscador de grupos | Enter recargaba la página porque la política de contenido bloqueaba el manejador escrito en el HTML | El manejador pasó a `app.js` |
| 3 | Sesión huérfana | Con una cuenta borrada, la sesión seguía mostrando el menú | La sesión se cierra y lleva al login |
| 4 | Datos con formato viejo | Una prioridad o un evento sin fecha hacía caer metas y calendario | Los ordenamientos toleran campos vacíos |
| 5 | Evento duplicado | Se podía guardar dos veces el mismo evento | Avisa que ya existe con ese nombre, día y horario |
| 6 | Triple toque en Guardar | Creaba un solo evento, pero dejaba un error en consola | El segundo toque se ignora |
| 7 | Almacenamiento lleno | El cambio se guardaba solo en memoria sin avisar y desaparecía | Avisa que el cambio se pierde al cerrar la página |
| 8 | Lista de lugares caída | La pantalla seguía diciendo "Pantalla en construcción" | Muestra un mensaje de que no se pudieron cargar los lugares |
| 9 | Mapa sin librería | Ocultaba el mapa sin explicar | Avisa que no se pudo cargar y deja la lista con "Cómo llegar" |
| 10 | Temporizador | Recargar con una sesión en curso la perdía sin avisar | El estado se guarda en el navegador. Al volver, retoma la sesión, o avisa si terminó mientras la página estaba cerrada |

## Puntos abiertos

| Tema | Situación | Depende de |
|---|---|---|
| Recargar sin conexión | La página no carga, porque no hay service worker | Convertirla en app instalable o sumar un service worker |
| Borrador de un evento | Recargar a mitad de la carga lo pierde y vuelve al calendario | Decidir si vale guardar borradores |
| Sesión vencida y permisos | No aplican hoy: no hay servidor | Backend con sesiones |
| Pagos y base de datos | No aplican hoy | Backend |
