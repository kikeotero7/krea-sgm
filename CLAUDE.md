# SGM · forma de trabajar (KREAVANCE)

- Cliente: Sergio García Molina, Construcciones SGM · Trabajos integrales (Cazalla de la Sierra, Sevilla). En la app se habla a Sergio de tú.
- Repo público: nunca claves, correos autorizados ni datos personales de Sergio o de sus clientes. Esos van en los secretos de GitHub, en «Mis datos» o en el enlace `#datos=`.
- App: misma base que Daalcor (`kikeotero7/krea-daalcor`). Si se mejora una, valorar pasar la mejora a la otra.
- Código fuente en `src/src.html`; para probar, `python3 src/build.py` y abrir `src/dist/demo/` (contraseña `sgm2026`).
- Backend PHP + MySQL en `api/` (OVH, tablas `sgm_`). Se publica sola con GitHub Actions por FTP al hacer push a `main`.
- Marca: verde `#14741a`, bosque `#14261a`, logo con letras oscuras (va siempre sobre blanco). PDF con el formato de cajas verdes que le gusta a Kike.
- Entrada y parte legal según el estándar KREA (skill `krea-entrada-apps`); © KREAVANCE al pie.
- Ficha de alta en `FUNCIONES.md` (skill `krea-alta-proyecto`): se actualiza en el mismo PR en que cambia algo.
- Kike revisa por enlace: tras cada cambio, publicar y pasarle https://sgm.kreadigitalstudio.es (y `/demo/`).

## Legal (revisión con la skill `krea-legal-apps`, 02-12-2026)

Resumen para empezar: guarda datos de Sergio (correo y contraseña cifrada) y de sus clientes (nombre, teléfono, correo, dirección, NIF), obras, gastos y fotos de tickets. Sin datos sensibles. Uso profesional (solo correos de `ALTAS_PERMITIDAS`), en España, sin cobro dentro de la app. Proveedores: OVHcloud (Francia: web, base de datos y correo), Anthropic (EE. UU.: asistente y lectura de tickets). Desde el 05-12-2026 letras y librerías del PDF se sirven desde el propio hosting (`src/fonts/`, `src/vendor/`). Solo almacenamiento técnico, sin cookies de seguimiento. SGM es responsable de los datos de sus clientes; KREAVANCE, encargado.

Estado: ✅ hecho · ❌ falta (trabajo técnico) · ➖ no aplica · ❓ decide Kike o Sergio

| Punto | Estado | Detalle |
|---|---|---|
| Aviso legal | ❓ | Hoy el titular es KREAVANCE con el NIF de Kike. Propuesta: titular Construcciones SGM (Sergio García Molina) con su NIF y domicilio, cargados desde la configuración del servidor (nunca en el repo), y KREAVANCE como «creación y desarrollo». |
| Política de privacidad | ✅ | Completada el 02-12: proveedores con país, qué va a la IA, dictado por voz, IP de los intentos de entrada. |
| Condiciones de uso | ✅ | Enlazadas en la entrada, en Ajustes y en el pie. |
| Cookies | ✅ | Solo técnicas (sesión y copia local). Desde el 05-12 (versión 1.1) dice que nada se descarga de fuera. |
| Desistimiento y reembolsos | ➖ | No se vende nada dentro de la app ni a particulares (el contrato KREAVANCE-SGM va aparte). |
| Información sobre la IA | ✅ | El asistente se presenta como IA (Claude, de Anthropic) y avisa de que puede equivocarse; los gastos dicen «con IA». |
| Versión y fecha de cada documento | ✅ | `LEGAL_VER` y `LEGAL_FECHA` en `src/src.html`. Si cambia algo importante, subir la versión. |
| Casillas separadas y sin marcar | ✅ | Al crear la cuenta: condiciones y privacidad, cada una con su casilla. No hay datos sensibles ni marketing. |
| Registro trazable de aceptaciones | ✅ | Tabla `sgm_aceptaciones` (usuario, documento, versión, fecha; sin IP). Falta pedir otra vez la aceptación cuando suba `LEGAL_VER` (hoy no hace falta). |
| Minimización | ✅ | Solo lo necesario para presupuestos, facturas y obras. |
| Derechos desde la app | ❓ | Descargar copia y corregir: sí. Borrar la cuenta: hoy por correo a contacto@kreavance.es (30 días). Propuesta: botón «Borrar mi cuenta» que avise de descargar antes la copia, porque las facturas las debe conservar SGM. |
| Contratos de encargado y datos en la UE | ❓ | Propuesta: contrato de encargado KREAVANCE↔SGM y aceptar los acuerdos de tratamiento de OVH y de Anthropic (Anthropic está en EE. UU.: cláusulas contractuales tipo). |
| Imágenes y fuentes con licencia | ❓ | Letras con licencia OFL y logo de SGM (del cliente). Falta apuntar el origen de `src/photos/kv-arquitectura.webp`: Kike sabe de dónde salió; si no hay licencia, cambiarla por una propia. |
| Edad mínima | ➖ | App profesional; solo pueden darse de alta los correos autorizados. |
| Accesibilidad | ✅ | Revisión básica: campos con etiqueta, imágenes con `alt`, botones con texto o `aria-label`. Sin auditoría completa de contraste. |
| Auditoría de seguridad | ❌ | Pasar la skill `krea-auditoria-seguridad` antes de publicar estos cambios. |
| Registro de actividades / EIPD | ❓ | Propuesta: registro de actividades de SGM (responsable) y de KREAVANCE (encargado). EIPD no parece necesaria (sin datos sensibles y a pequeña escala). |
| Baja de correos de marketing | ➖ | La app solo manda correos de servicio (recuperar la contraseña), sin publicidad. |
| Plazos de conservación y borrado | ❓ | Ya se borran solos los intentos (24 h) y, desde el 02-12, las sesiones y enlaces de recuperación caducados. Propuesta: datos mientras dure el servicio; al terminar, entregar copia a SGM y borrar en 30 días; copias de seguridad (`sgm_estado_copias`, hoy 200 versiones sin fecha límite) solo de los últimos 90 días. |
| Datos de usuarios que van a la IA | ✅ | Explicado en la privacidad: texto, tarifa, nombres de clientes, presupuesto abierto, obras y fotos de tickets. La API de Anthropic no entrena con ellos. |
| Lista pública de servicios | ✅ | En la privacidad, con país. Los contratos, en «Contratos de encargado». |
| SDK y recursos de terceros | ✅ | 05-12-2026: letras en `src/fonts/` (woff2 + OFL) y html2canvas y jsPDF en `src/vendor/`, copiados a `dist/` al generar; el portafolio usa `../fonts/`. Comprobado en el navegador: app, demo y portafolio no piden nada fuera del propio servidor. Antes se cargaban de Google Fonts y cdnjs. |
| Menores | ➖ | Solo usuarios profesionales autorizados. |
| Brechas de seguridad | ✅ | Plan escrito abajo. |
| Cancelar tan fácil como contratar / botón de desistimiento | ➖ | No hay contratación ni suscripción dentro de la app. |
| Renovación automática | ➖ | No hay suscripción en la app. |
| Política de reembolsos | ➖ | No se cobra en la app. |
| Temporizadores u ofertas falsas | ✅ | No hay. |
| «Aceptar» y «Rechazar» igual de visibles, sin premarcadas | ✅ | Casillas sin marcar; no hay aviso de cookies porque no hace falta. |
| Reseñas | ➖ | No se publican reseñas. |
| Promesas que se cumplen | ✅ | Portafolio: «Cumple el registro diario de jornada» cambiado a «Pensada para llevar…» (la app de fichajes es aún una demostración). |
| Logos de otras marcas | ✅ | Solo el de SGM, que es del cliente. Obramat y Leroy Merlin salen solo como nombre de tienda en la tarifa, sin logos. |
| Licencias de código de terceros | ✅ | html2canvas 1.4.1 (MIT) y jsPDF 2.5.1 (MIT), en `src/vendor/` con su aviso de licencia dentro; letras Archivo e Instrument Sans (SIL OFL 1.1). |
| Marcar contenido generado con IA | ➖ | La IA propone partidas que Sergio revisa y firma como suyas; no se publica contenido generado. |
| Contenido que suben los usuarios | ➖ | Las fotos de tickets son privadas de la cuenta; nadie más las ve. |

### Plan si se filtran datos
1. Quien lo detecte avisa en el momento a Kike (KREAVANCE, contacto@kreavance.es), que avisa sin demora a Sergio (SGM, responsable de los datos).
2. Cortar el acceso: cambiar las claves de la base de datos, del FTP y de Anthropic en los secretos de GitHub y en OVH, y borrar las sesiones (`sgm_sesiones`).
3. Apuntar qué ha pasado, qué datos y de cuántas personas, y qué se ha hecho.
4. SGM avisa a la AEPD en 72 horas (sede.aepd.gob.es) si hay riesgo para las personas, y a los afectados si el riesgo es alto. KREAVANCE le prepara el texto.
