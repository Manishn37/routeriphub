# Cómo revisar los registros del sistema del router después de un corte de internet

Canonical HTML: https://routeriphub.com/es/howto/revisar-registros-del-sistema-router/

Solución de problemas 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Guarda el registro del sistema de tu router antes de reiniciarlo. Anota cuándo empezó y terminó el corte, y luego compara el reloj del router con el de tu teléfono. Lee las entradas justo antes de la caída hasta la primera reconexión exitosa. Una advertencia que aparece después de que vuelva el servicio puede formar parte de la recuperación.

[Imagen: Portátil mostrando un Registro del sistema genérico del router y el botón Guardar junto a un router]

Guarda una copia del registro disponible antes de reiniciar el router.

## Obtén una copia antes de hacer cambios

La retención de registros varía según el modelo de router y el firmware; algunos modelos pierden las entradas cuando se reinician o se quedan sin corriente. Exporta lo que puedas antes de reiniciar. Si internet sigue caído pero la red es visible, mantente conectado al Wi-Fi de tu casa. Muchos routers te permiten [abrir la configuración local](https://routeriphub.com/es/howto/access-my-router-settings-page/) durante un corte. Si la aplicación necesita una conexión en la nube, prueba la interfaz local documentada para tu modelo.

1. Anota la hora y la zona horaria de tu teléfono. Indica si el Wi-Fi desapareció o permaneció conectado sin internet.
2. Abre la página de estado del router. Anota juntos **Hora del sistema** (System Time) y **Tiempo de actividad** (Uptime). Si es posible, haz una captura de pantalla privada.
3. Busca **Registro del sistema** (System Log). Selecciona todos los tipos de eventos relevantes e incluye las entradas informativas para poder ver las reconexiones exitosas.
4. Guarda el archivo localmente y ábrelo. Comprueba que contiene entradas del periodo que necesitas. Evita pulsar **Borrar** (Clear) mientras investigas.

| Interfaz del router | Dónde guardar una copia |
| --- | --- |
| Interfaz web de ASUS | **System Log → General Log → Save**. Busca `syslog.txt` en descargas. |
| Interfaz web de TP-Link con menú System | **Advanced → System → System Log → Save to Local** |
| App del proveedor sin botón de exportación | Anota las horas visibles de los eventos o pide a soporte el historial de conexión. |

[Imagen: Portátil mostrando la hora del sistema, zona horaria y tiempo de actividad del router junto al reloj de un teléfono]

Compara ambos relojes y zonas horarias antes de interpretar las horas de los eventos.

## Haz coincidir la hora del router con el corte

Supongamos que internet se cayó a las 8:12 PM. A las 8:30 PM tu teléfono muestra la hora correcta, pero el router marca las 7:30 PM. Empieza a buscar desde las 7:12 PM en el registro si esa diferencia de una hora se mantuvo constante.

| Pista de tiempo | Cómo interpretarla |
| --- | --- |
| Cada entrada tiene el mismo desfase | Revisa la configuración de zona horaria y horario de verano. |
| Las fechas saltan de una fecha antigua a hoy | Es posible que el router haya sincronizado su reloj tras reconectarse. Sigue el orden de los eventos a través del salto. |
| El tiempo de actividad es de solo unos minutos | Compara la hora de inicio estimada con las [comprobaciones de reinicio del router](https://routeriphub.com/es/howto/router-keeps-restarting/). |

ASUS documenta que algunos routers pueden mostrar el 5 de mayo antes de sincronizarse con un servidor horario. Una entrada de mayo en medio de un corte en diciembre puede pertenecer al mismo incidente.

## Busca el primer cambio

Aquí tienes una línea de tiempo ilustrativa. La redacción exacta en tu router variará.

| Hora | Evento en lenguaje sencillo | Qué sugiere |
| --- | --- | --- |
| 8:12:04 PM | Enlace WAN Ethernet caído | El router perdió su enlace físico con el equipo aguas arriba. |
| 8:12:21 PM | Enlace WAN activo | El enlace volvió. El servicio de internet puede seguir sin estar disponible. |
| 8:12:27 PM | Concesión DHCP WAN obtenida | El router recibió una dirección de nuevo. |
| 8:12:31 PM | Una página web carga en el portátil | Una observación independiente confirma que el servicio volvió para ese dispositivo. |

Esa secuencia te da un motivo para revisar el cable Ethernet y el equipo aguas arriba. No determina cuál de los dos falló. Una renovación DHCP rutinaria y exitosa por sí sola te dice todavía menos.

### ¿Qué pasa si el registro no muestra nada?

Revisa el rango de fechas y el nivel de registro. Algunos routers guardan solo eventos recientes. Si solo una habitación perdió el Wi-Fi, compara el router principal con el [nodo de red en malla que da servicio a esa habitación](https://routeriphub.com/es/howto/mesh-wifi-backhaul-optimization/). El router principal puede mantener su conexión WAN durante toda una interrupción inalámbrica local.

[Imagen: Libreta con campos en blanco para la hora del corte, zona horaria, modelo del router y estado de la WAN]

Anota estos detalles en privado antes de preparar un extracto depurado para soporte técnico.

### ¿Qué debo enviar a soporte técnico?

Envía un extracto breve y depurado con la fecha del corte, la zona horaria, el modelo del equipo, los dispositivos afectados y el estado del enlace WAN a través del canal oficial de soporte del proveedor. Mantén el archivo original en privado. Antes de compartirlo incluso con el soporte oficial, oculta las IP públicas, direcciones MAC, nombres de host, datos de la cuenta y credenciales. Evita publicar el registro sin editar de forma pública.

## Fuentes

[Registro del sistema, retención y sincronización horaria de ASUS](https://www.asus.com/us/support/faq/1044954/) · [Manual del modelo ASUS RT-BE96U, Registro del sistema](https://dlcdnets.asus.com/pub/ASUS/wireless/RT-BE96U/E22794_RT-BE96U_UM_WEB.pdf?model=RT-BE96U#page=57) · [Guía de router TP-Link, Registro del sistema](https://www.tp-link.com/us/document/111858/)

No se afirman resultados de pruebas prácticas de hardware.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes Documentación de ASUS y TP-Link

Actualizado 31 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [Obtén una copia antes de hacer cambios](https://routeriphub.com/es/howto/revisar-registros-del-sistema-router/#get-a-copy-before-making-changes)
- [Haz coincidir la hora del router con el corte](https://routeriphub.com/es/howto/revisar-registros-del-sistema-router/#match-router-time-to-the-outage)
- [Busca el primer cambio](https://routeriphub.com/es/howto/revisar-registros-del-sistema-router/#look-for-the-first-change)
- [Fuentes](https://routeriphub.com/es/howto/revisar-registros-del-sistema-router/#sources)

### Accesos principales a puertas de enlace

- [Netgear / Asus / Linksys 192.168.1.1](https://routeriphub.com/es/ip/192-168-1-1/)
- [TP-Link / D-Link 192.168.0.1](https://routeriphub.com/es/ip/192-168-0-1/)
- [Xfinity xFi / Comcast 10.0.0.1](https://routeriphub.com/es/ip/10-0-0-1/)
- [Fibra de AT&T (BGW) 192.168.1.254](https://routeriphub.com/es/ip/192-168-1-254/)
- [Sagemcom / Bell 192.168.2.1](https://routeriphub.com/es/ip/192-168-2-1/)

### Herramientas de diagnóstico

- [Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)
- [Calculadora de subredes CIDR →](https://routeriphub.com/tools/subnet-calculator/)
- [Encontrar la IP de mi puerta de enlace →](https://routeriphub.com/es/howto/find-router-ip/)
- [Comprobador de propagación DNS →](https://routeriphub.com/tools/dns-propagation/)

### Guías relacionadas

- [Cómo abrir la página de configuración del router →](https://routeriphub.com/es/howto/access-my-router-settings-page/)
- [Qué hacer si el router se reinicia constantemente →](https://routeriphub.com/es/howto/router-keeps-restarting/)
- [Cómo mejorar la conexión entre los nodos de una red Wi-Fi de malla →](https://routeriphub.com/es/howto/mesh-wifi-backhaul-optimization/)
