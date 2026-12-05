# SGM · Presupuestos · ficha

- **Qué es y para quién:** app de presupuestos, facturas, clientes, obras y gastos para Construcciones SGM · Trabajos integrales (Cazalla de la Sierra, Sevilla). La usa Sergio y los correos que él autorice. Titular: Construcciones SGM (Sergio García Molina); creación y desarrollo: KREAVANCE. NIF y domicilio solo en el aviso legal, cargados desde los secretos de GitHub al publicar.
- **Dirección y dónde vive:** https://sgm.kreadigitalstudio.es (demo en `/demo/`, caso de estudio en `/portafolio/`). Hosting de OVH (Multisitio, carpeta `sgm`), PHP + MySQL (tablas `sgm_`). Se publica sola con GitHub Actions al unir a `main`.

## Funciones

| Función | Estado |
|---|---|
| Entrada con correo y contraseña, recuperar contraseña por correo, cambiar contraseña | hecha |
| Alta solo para correos autorizados (`ALTAS_PERMITIDAS`), con casillas de condiciones y privacidad y registro de la aceptación | hecha |
| Presupuestos por capítulos con la tarifa por oficios (316 partidas) y materiales (351), PDF con cajas verdes | hecha |
| Facturas a partir del presupuesto, envío por WhatsApp o correo | hecha |
| Clientes y obras | hecha |
| Gastos con foto del ticket leída con IA | hecha |
| Asistente de presupuestos con IA (Claude) y dictado por voz | hecha |
| Avisos | hecha |
| Trabajo sin conexión (app instalable, copia local y service worker) | hecha |
| Copia de seguridad de los datos en el servidor (versiones) | hecha |
| Descargar copia de mis datos y corregirlos | hecha |
| Borrar la cuenta desde dentro | pendiente (hoy por correo a contacto@kreavance.es) |
| Demo pública con datos de ejemplo | hecha |
| Caso de estudio (`portafolio/`) | hecha |

## Usuarios y roles

- Un solo rol: la persona dueña de la cuenta (Sergio o quien él autorice). Cada cuenta ve solo sus datos.
- La demo no guarda nada en el servidor.

## Datos que recoge y para qué

Ver la sección «Legal» del `CLAUDE.md`: correo y contraseña cifrada de Sergio; nombre, teléfono, correo, dirección y NIF de sus clientes; obras, presupuestos, facturas, gastos y fotos de tickets. Para hacer presupuestos, facturas y llevar las obras. Sin datos sensibles.

## Servicios de fuera

| Servicio | Para qué | País |
|---|---|---|
| OVHcloud | Web, base de datos y correo | Francia |
| Anthropic (Claude) | Asistente y lectura de tickets (desde el servidor, no desde el navegador) | EE. UU. |

Desde el 05-12-2026 el navegador no se conecta a nadie más: letras (Archivo e Instrument Sans) en `src/fonts/` y librerías del PDF (html2canvas 1.4.1 y jsPDF 2.5.1) en `src/vendor/`, servidas desde el propio hosting. No hay analítica, píxeles, mapas ni vídeos.

## Cobros

No cobra dentro de la app. El servicio de KREAVANCE a SGM va por contrato aparte.

## Estado de alta (skill `krea-alta-proyecto`)

| Paso | Estado | Detalle |
|---|---|---|
| 0. Ficha `FUNCIONES.md` | ✅ | Esta ficha (05-12-2026). |
| 1. Sección «Legal» en el `CLAUDE.md` | ✅ | Revisión del 02-12-2026. |
| 1. Nada de fuera desde el navegador | ✅ | Letras en `src/fonts/` (OFL), librerías en `src/vendor/`. Comprobado en el navegador: app, demo y portafolio solo piden al propio servidor. |
| 2. Entrada y cuentas (`krea-entrada-apps`) | ✅ | Recuperar contraseña, ver contraseña, salir. |
| 2. Borrar la cuenta desde dentro | ❌ | Hoy por correo. Propuesta en el `CLAUDE.md`. |
| 2. Descargar mis datos | ✅ | Copia desde Ajustes. |
| 2. Casillas separadas y registro de aceptaciones | ✅ | Tabla `sgm_aceptaciones`; textos en la versión 1.1 (05-12-2026). Falta volver a pedir la aceptación cuando sube la versión. |
| 2. Información sobre la IA | ✅ | El asistente se presenta como IA y avisa de que puede equivocarse. |
| 2. Correos automáticos | ❌ | Salen de `no-responder@kreadigitalstudio.es`; pasar a `no-responder@kreavance.es` cuando se migre el subdominio. |
| 2. Copias de seguridad programadas de la base de datos | ❌ | Hay versiones de los datos en `sgm_estado_copias`, sin copia programada de la base entera ni prueba de restaurar. |
| 3. Aviso legal con titular, NIF, dirección y correo | ❓ | Titular Sergio, con sus datos desde los secretos (`SGM_NIF`, `SGM_DOMICILIO`, `SGM_CORREO`); sin ellos no se publica. |
| 3. Privacidad con proveedores y país | ✅ | Actualizada el 05-12-2026 (ya sin Google Fonts ni cdnjs). Falta poner los plazos de borrado. |
| 3. Condiciones de uso | ✅ | |
| 3. Cookies | ✅ | Solo técnicas; no hace falta aviso. |
| 3. Red sin peticiones a Google, CDN o analítica | ✅ | `grep` sin resultados y comprobado en el navegador (05-12-2026). |
| 3. Desistimiento y suscripciones | no aplica | No se vende nada dentro de la app. |
| 3. Imágenes y fuentes con licencia | ❌ | Letras OFL y logo de SGM. Falta apuntar el origen de `src/photos/kv-arquitectura.webp` (y la foto de portada del portafolio). |
| 3. Sin reseñas, promesas falsas ni logos ajenos | ✅ | |
| 3. Edad mínima | no aplica | Uso profesional, solo correos autorizados. |
| 3. Seguridad (`krea-auditoria-seguridad`) | ❌ | Falta la auditoría. Hay límite de intentos en la entrada. |
| 3. Cabeceras HTTPS (HSTS, CSP, nosniff, marcos) | ❌ | `.htaccess` solo fuerza HTTPS. |
| 3. Chequeo `chequeo_web` de KREAVANCE Clients | ❌ | Sin pasar. |
| 3. Móvil, tableta y ordenador | ✅ | |
| 3. Accesibilidad básica | ✅ | Etiquetas, `alt` y botones con nombre. Sin auditoría de contraste completa. |
| 3. Revisión de Codex en cada PR | ✅ | |
| 4. Tiendas | no aplica | App web instalable, no va a Google Play ni App Store. |
| 5. Contrato o presupuesto firmado con SGM | ❓ | Lo sabe Kike. |
| 5. Contrato de encargado del tratamiento | ❌ | Propuesto en el `CLAUDE.md`. |
| 5. Dominio a nombre del cliente | ❓ | Hoy es un subdominio de KREAVANCE. |
| 5. Guía corta para el cliente | ✅ | `portafolio/SGM-Guia-de-uso.pdf`. |
| 6. Camino del usuario de principio a fin | ❌ | Falta hacerlo con cuenta de prueba (y el borrado de cuenta desde dentro). |

## Pendiente de Kike

- Decidir el botón «Borrar mi cuenta» y los plazos de conservación (propuestas en el `CLAUDE.md`).
- Firmar con Sergio el contrato de encargado y aceptar los acuerdos de tratamiento de OVH y Anthropic.
- Decir de dónde salió `src/photos/kv-arquitectura.webp` (o cambiarla por una propia).
- Comprobar que están los secretos `SGM_NIF`, `SGM_DOMICILIO` y `SGM_CORREO` en GitHub.
- Dar el OK para publicar.
