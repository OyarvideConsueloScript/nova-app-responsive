# Guía de backend en Java para Nova

Esta guía dice cómo construir el servidor que reemplaza al `localStorage` del front, con Java 17 o superior, Spring Boot 3 y Spring Security 6. El contrato de la API está en [openapi.yaml](openapi.yaml) y el estado de seguridad del prototipo en [SECURITY.md](SECURITY.md). Los fragmentos de código son punto de partida: hay que adaptarlos y probarlos antes de usarlos.

## 1. Qué hay que reemplazar

Los puntos marcados `TODO(backend)` en `app.js` indican qué cambia.

| En el front hoy | En el backend |
|---|---|
| Objeto `store` sobre `localStorage` | Llamadas a la API y base de datos |
| Cuenta demo, `seedDemo()`, `SAMPLE_GROUPS`, `SAMPLE_QUESTIONS` | Se eliminan. Los grupos, avisos y preguntas salen de la base |
| Login que compara contraseñas en el navegador | `POST /auth/login` con sesión en el servidor |
| Apuntes guardados como `data:` en el navegador (máximo 1,5 MB) | Subida `multipart`, escaneo y almacenamiento fuera de la carpeta pública |
| Borrado de cuenta que limpia `localStorage` | `DELETE /me` que borra la cuenta y todos sus datos |
| Texto legal provisorio de privacidad | Texto definitivo de quien administre los datos |

## 2. Estructura sugerida

```
nova-api/
  src/main/java/app/nova/
    auth/          registro, login, sesión, límite de intentos
    me/            perfil y borrado de cuenta
    plan/          prioridades, fechas y metas
    groups/        grupos, avisos y foro
    notes/         apuntes, subida y escaneo
    security/      configuración de Spring Security y filtros
    common/        errores genéricos y paginación
  src/main/resources/db/migration/   migraciones de base (Flyway)
```

Base de datos recomendada: PostgreSQL. Una tabla por recurso del contrato, y en cada una una columna `owner_id` con la cuenta dueña.

## 3. Autenticación y sesión

Las contraseñas se guardan con Argon2, nunca en texto plano.

```java
@Bean
PasswordEncoder passwordEncoder() {
    return Argon2PasswordEncoder.defaultsForSpringSecurity_v5_8(); // requiere BouncyCastle
}
```

La sesión viaja en una cookie `HttpOnly`, `Secure` y `SameSite=Lax`, con el prefijo `__Host-` como en el contrato. Al iniciar sesión se cambia el identificador de sesión para evitar fijación de sesión.

## 4. Configuración de Spring Security

```java
@Bean
SecurityFilterChain chain(HttpSecurity http) throws Exception {
    http
        .authorizeHttpRequests(a -> a
            .requestMatchers("/api/v1/auth/**").permitAll()
            .anyRequest().authenticated())
        .csrf(c -> c.csrfTokenRepository(CookieCsrfTokenRepository.withHttpOnlyFalse()))
        .sessionManagement(s -> s.sessionFixation(f -> f.migrateSession()))
        .headers(h -> h
            .contentSecurityPolicy(csp -> csp.policyDirectives(
                "default-src 'self'; script-src 'self'; object-src 'none'; base-uri 'none'; form-action 'self'"))
            .httpStrictTransportSecurity(s -> s.includeSubDomains(true).maxAgeInSeconds(31536000))
            .frameOptions(f -> f.deny()));
    return http.build();
}
```

Con servidor propio la CSP pasa a ser una cabecera HTTP y se puede sacar la etiqueta `<meta>` de las páginas.

## 5. Autorización por objeto

Cada consulta filtra por dueño. Si el recurso no es de quien lo pide, la respuesta es 404.

```java
@GetMapping("/tasks/{id}")
Task get(@PathVariable String id, @AuthenticationPrincipal NovaUser user) {
    return tasks.findByIdAndOwnerId(id, user.id())
                .orElseThrow(NotFoundException::new);
}
```

Para grupos, avisos, preguntas y apuntes de la comunidad, se verifica además que la cuenta sea integrante del grupo. Se puede reforzar con seguridad por fila en PostgreSQL (`ENABLE ROW LEVEL SECURITY` y una política que compare `owner_id` con el usuario de la sesión).

## 6. Validación y campos permitidos

- Cada cuerpo de la API es una clase (`record`) con solo los campos del contrato y las reglas de Jakarta Validation (`@NotBlank`, `@Size`, `@Pattern`, `@Min`, `@Max`).
- Se rechazan los campos desconocidos: `spring.jackson.deserialization.fail-on-unknown-properties=true`.
- Los textos de personas se limpian y se escapan en el servidor, además de lo que hace el front. Nada de lo que llega se arma como HTML o SQL por concatenación.
- Las consultas usan JPA con parámetros o `NamedParameterJdbcTemplate`.

## 7. Límite de intentos y protección contra bots

- Inicio de sesión: después de 5 intentos fallidos, bloqueo de 15 minutos por cuenta y por IP. Se puede implementar con Bucket4j o con una tabla de intentos.
- Registro y publicación en el foro: límite por IP y por cuenta, con respuesta `429` y cabecera `Retry-After`.
- Registro e ingreso: prueba de humanidad (Cloudflare Turnstile o similar), verificada en el servidor y no solo en el navegador.

## 8. Apuntes y archivos subidos

1. Se repiten en el servidor las validaciones del front: tipo, extensión, tamaño y firma del archivo.
2. El archivo se escanea con ClamAV (servicio `clamd`, comando `INSTREAM`) antes de publicarse. Mientras tanto el apunte queda en estado `pending_scan`.
3. Se guarda con un nombre generado al azar, fuera de la carpeta pública (disco privado o almacenamiento de objetos con acceso privado).
4. Al descargar se responde con `Content-Disposition: attachment` y `X-Content-Type-Options: nosniff`.
5. Un archivo rechazado se borra y el apunte pasa a `rejected`.

## 9. Errores, registros y monitoreo

```properties
server.error.include-message=never
server.error.include-stacktrace=never
server.error.include-binding-errors=never
```

- Un `@RestControllerAdvice` convierte cualquier excepción en `{ "message": "..." }` genérico, y el detalle va solo al registro interno.
- Nunca se registran contraseñas, tokens ni el contenido de los apuntes.
- En PostgreSQL se activa `pg_stat_statements` y `log_min_duration_statement` para ver consultas lentas o raras.

## 10. Secretos y dependencias

- Una sola credencial de base de datos para la aplicación, con permisos mínimos (sin `DROP` ni acceso a otras bases), guardada en variables de entorno o en un gestor de secretos. Nunca en el repositorio.
- `.gitignore` para `.env`, `application-*.properties` con datos reales y llaves.
- Escaneo de dependencias en cada compilación con Dependabot y OWASP Dependency-Check, o con las herramientas equivalentes de la plataforma donde se aloje.

## 11. Datos personales (Ley 25.326, Argentina)

Para revisar con asesoría legal antes de lanzar, porque esta guía no es asesoramiento jurídico:

- **Consentimiento.** El registro ya lo pide de forma explícita. El servidor guarda cuándo y con qué versión del texto se aceptó.
- **Acceso, rectificación y supresión.** `GET /me`, `PATCH /me` y `DELETE /me` cubren estos derechos. El borrado tiene que alcanzar a todas las tablas, a las copias de seguridad según su política de retención y a los archivos subidos.
- **Seguridad de los datos.** Las medidas de esta guía son la base para cumplir la obligación de proteger los datos personales.
- **Registro de la base de datos.** Verificar si corresponde inscribirla ante la autoridad de aplicación (Agencia de Acceso a la Información Pública).
- **Texto definitivo.** La pantalla de privacidad hoy tiene un texto provisorio que reemplaza quien administre los datos.

## 12. Los 20 controles en el backend

| # | Control | Qué se hace en el servidor |
|---|---|---|
| 1 | Ocultar claves API | Variables de entorno o gestor de secretos |
| 2 | Eliminar secretos de Git | `.gitignore`, revisión del historial y rotación de lo que se haya subido |
| 3 | Una única clave de DB | Una credencial con permisos mínimos para la aplicación |
| 4 | Activar RLS | Políticas por fila en PostgreSQL como segunda barrera |
| 5 | Cifrar datos sensibles | HTTPS en tránsito y cifrado de disco o de columnas en reposo |
| 6 | Probar autenticación del servidor | Pruebas automáticas de acceso sin sesión a cada endpoint |
| 7 | Restringir acceso a registros | `findByIdAndOwnerId` y verificación de integrante del grupo |
| 8 | Bloquear manipulación de campos | Clases de entrada con solo los campos del contrato |
| 9 | Proteger archivos subidos | ClamAV, nombre aleatorio y almacenamiento privado |
| 10 | Hashear contraseñas | Argon2 |
| 11 | Limitar intentos de inicio | Bloqueo por cuenta y por IP |
| 12 | Protección contra bots | Prueba de humanidad verificada en el servidor |
| 13 | Monitorizar consultas de DB | `pg_stat_statements` y registro de consultas lentas |
| 14 | Validar todas las entradas | Jakarta Validation en cada cuerpo y parámetro |
| 15 | Escapar contenido del usuario | Limpieza en el servidor y escape al mostrar |
| 16 | Restringir subida de archivos | Lista de tipos permitidos y tope de tamaño |
| 17 | Limitar respuestas de la API | Paginación con máximo de 50 resultados |
| 18 | Revisar permisos de API | Pruebas de que cada rol ve solo lo suyo |
| 19 | Evitar errores detallados | Errores genéricos y detalle solo en el registro interno |
| 20 | Escanear dependencias | Dependabot y OWASP Dependency-Check |

## 13. Pruebas antes de abrir a personas reales

- Cada endpoint sin sesión responde `401`.
- Una cuenta no puede leer, cambiar ni borrar recursos de otra, y recibe `404`.
- Un cuerpo con campos de más se rechaza.
- Seis intentos de ingreso fallidos seguidos activan el bloqueo.
- Un archivo con extensión permitida y contenido distinto se rechaza.
- Una respuesta de error nunca incluye trazas ni nombres de clases.
- `security_check.py` corre sin errores sobre el front.
- Está listo el flujo para reportar y bloquear usuarios en el foro (hoy falta).
