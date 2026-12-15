# Seguridad de Nova

Nova es un prototipo de front-end sin backend. Todo lo que se guarda vive en el `localStorage` del navegador y el login es simulado. Este documento dice qué controles existen hoy y cuáles quedan para el backend, medidos contra la lista "20 cosas para hacer antes de lanzar tu app" (los 20 puntos están evaluados).

**Regla de lectura.** El navegador no es un firewall. Los controles del cliente reducen superficie de ataque y mejoran la experiencia, y los de seguridad real viven en el servidor.

## Estado frente a la lista de 20 controles

| # | Control | Estado | Detalle |
|---|---|---|---|
| 1 | Ocultar claves API | Cumple | No hay claves ni tokens en `app.js`. La app no llama a ninguna API (`connect-src 'self'`). |
| 2 | Eliminar secretos de Git | Parcial | Sin secretos en el código actual. El historial de commits no está revisado. |
| 3 | Usar una única clave de DB | No aplica hoy | No hay base de datos ni claves. Backend: una sola credencial de base de datos, guardada en variables de entorno del servidor y nunca en el cliente. |
| 4 | Activar RLS (seguridad por fila) | No aplica hoy | No hay base de datos. Backend: autorización por objeto, ver `BACKEND-JAVA.md`. |
| 5 | Cifrar datos sensibles | **No cumple** | Los datos de perfil, metas, fechas y apuntes se guardan sin cifrar en `localStorage`. Backend: cifrado en tránsito (HTTPS) y en reposo. |
| 6 | Probar autenticación del servidor | No aplica hoy | El login compara en el navegador y no protege nada. Backend: sesiones o tokens verificados en el servidor. |
| 7 | Restringir el acceso a registros | Pendiente (backend) | Hoy cada cuenta guarda sus datos bajo su propio mail dentro del navegador, y eso no es un control de acceso. Backend: cada consulta valida que el registro pertenezca a quien lo pide. |
| 8 | Bloquear manipulación de campos | Pendiente (backend) | El servidor debe aceptar solo los campos permitidos de cada endpoint. |
| 9 | Proteger archivos subidos | Parcial | El cliente valida tipo, extensión, tamaño (1,5 MB para apuntes, 8 MB para imágenes) y firma del archivo. El escaneo y el almacenamiento seguro quedan para el servidor. |
| 10 | Hashear las contraseñas | **No cumple** | Las contraseñas se guardan en texto plano en `localStorage` y el login las compara tal cual. El registro avisa que es un demo y que no se use una contraseña real. Backend: Argon2 con sal propia, nunca el texto original. |
| 11 | Limitar intentos de inicio | **No cumple** | El login no limita intentos. Backend: límite por cuenta y por IP. |
| 12 | Protección contra bots | Pendiente (backend) | Prueba de humanidad en registro e ingreso, cuando exista servidor. |
| 13 | Monitorizar consultas de DB | No aplica hoy | No hay base de datos. |
| 14 | Validar todas las entradas | Parcial | Largo máximo, caracteres de control y de dirección de texto eliminados, formato de mail y mínimo de 8 caracteres en la contraseña. La validación autoritativa va en el servidor. |
| 15 | Escapar contenido del usuario | Parcial | Existe `esc()` y se usa 69 veces al armar el HTML. Quedan unas 200 interpolaciones sin auditar una por una, y hay 12 usos de `innerHTML`. La CSP bloquea scripts en línea (`script-src 'self'`). |
| 16 | Restringir subida de archivos | Parcial | Lista de tipos permitidos (pdf, doc, docx, txt, png, jpg, webp) con verificación de firma. Ver control 9. |
| 17 | Limitar las respuestas de la API | No aplica hoy | No hay API. Backend: paginación, tope de resultados y solo los campos necesarios en cada respuesta, según `openapi.yaml`. |
| 18 | Revisar permisos de API | Pendiente (backend) | El contrato está en `openapi.yaml`. Falta definir qué rol accede a qué recurso. |
| 19 | Evitar errores detallados | Cumple | Los mensajes de error son genéricos. Por ejemplo, el login no distingue entre mail inexistente y contraseña incorrecta. |
| 20 | Escanear las dependencias | Parcial | La única dependencia es Leaflet 1.9.4, alojada en el repo, sin gestor de paquetes. No hay escaneo automático: hay que revisar a mano si sale una versión nueva o un aviso de seguridad. Con backend: activar Dependabot o `npm audit`/equivalente en cada compilación. |

## Controles que ya existen en el cliente

- Una sesión cuya cuenta ya no existe se cierra sola y lleva al login.
- Política de contenido (CSP) estricta, en una etiqueta `<meta>` porque GitHub Pages no permite cabeceras HTTP: solo recursos propios, sin scripts en línea, `object-src 'none'` y `form-action 'self'`.
- Tipografías, mapa y librerías alojados en el repo, sin CDN.
- Limpieza de texto en todos los campos (`security.js`): elimina caracteres de control y de dirección de texto y pone tope de largo.
- Consentimiento explícito en el registro y borrado de cuenta y datos desde Perfil.
- Filtro contra inyección de prompts (`screenForLLM`), escrito y sin conectar, porque la app no tiene IA.

## Límites conocidos

- Las contraseñas se guardan en texto plano en el navegador (control 10) y el resto de los datos sin cifrar (control 5).
- No hay límite de intentos de ingreso (control 11).
- La cuenta de prueba (`demo@nova.app`) y sus datos de ejemplo están en el código y hay que quitarlos al conectar el backend (`seedDemo()`, `SAMPLE_GROUPS`, `SAMPLE_QUESTIONS`).
- Faltan reportar y bloquear usuarios en foro y chat.
- Las imágenes del mapa vienen de OpenStreetMap. La política de contenido de las 18 páginas lo permite (antes 17 páginas permitían otro proveedor y bloqueaban los mosaicos).
- Si el navegador se queda sin espacio, la app avisa que el cambio se pierde al cerrar la página.

## Reportar un problema

Abrí un issue en este repositorio con el detalle. Si contiene información sensible, no la publiques en el issue.
