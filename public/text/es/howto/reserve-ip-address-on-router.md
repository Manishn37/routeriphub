# Cómo reservar una dirección IP en el router

Canonical HTML: https://routeriphub.com/es/howto/reserve-ip-address-on-router/

Inicio de sesión y acceso 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Abre la configuración de **DHCP Server** en el router que asigna tu dispositivo su dirección IP y busque la **Reserva de direcciones**. Seleccione el dispositivo, reserve su IP local actual si el router lo permite, y deje el dispositivo en dirección automática. Conéctalo de nuevo y comprueba que la dirección del dispositivo coincida con la reserva guardada.

[Imagen: Reserve una dirección del dispositivo cuando una aplicación necesite el mismo destino local.]

Reserve una dirección del dispositivo cuando una aplicación necesite el mismo destino local.

## Comience con el dispositivo que necesita una dirección constante

Digamos que tu impresora funciona hoy en `192.168.1.42`. Si tu computadora ya envía trabajos a esa dirección, reservarlo puede guardarle un segundo trabajo. Elija un número diferente y también puede tener que actualizar el puerto de la impresora en el equipo.

Imprima el informe de red de la impresora o abre los detalles de tu conexión. Compare la conexión activa con la lista de clientes del router.

| Campo de ejemplo | Qué grabar |
| --- | --- |
| Conexión | Wi-Fi, incluso si la impresora también tiene un conector Ethernet |
| Dirección IPv4 | `192.168.1.42` en este ejemplo |
| Dirección MAC | La dirección completa para la conexión Wi-Fi activa |
| Asignación IP | Automático o DHCP |

Una impresora puede tener direcciones MAC separadas para Wi-Fi y Ethernet. Una reserva para una conexión no seguirá a la impresora cuando se cambia a la otra. Para un teléfono, utilice el MAC mostrado para la red conectada real. En iOS 18 o posterior, Apple Fijo dirección Wi-Fi privada opción puede mantener la misma dirección privada en tu red doméstica de confianza sin apagar la privacidad. Olvidar la red o restablecer la configuración de la red puede cambiar esa dirección; comprueba la entrada actual del cliente si la regla deja de coincidir. [\[1\]](https://support.apple.com/en-us/102509)

[Imagen: Grabe la dirección de la conexión activa y MAC desde su propio dispositivo; los valores mostrados son ilustrativos.]

Grabe la dirección de la conexión activa y MAC desde su propio dispositivo; los valores mostrados son ilustrativos.

## Encuentra el router que emite direcciones

Comprueba la puerta de enlace de la red y abre su lista de clientes DHCP. Si utiliza un router adicional en modo punto de acceso, el router principal generalmente emite las direcciones. Busque el alquiler actual de la impresora allí. Un sistema Deco que se ejecuta en modo punto de acceso, por ejemplo, no proporciona la Reserva de Dirección; utilice tu router padre, como documentos TP-Link. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/) [\[2\]](https://routeriphub.com/es/howto/two-routers-access-point-mode/) [\[3\]](https://www.tp-link.com/us/support/faq/1842/?app=deco)

| Campo o configuración | Lo que controla |
| --- | --- |
| Reserva de direcciones | Qué dirección local ofrece el router a un dispositivo en particular |
| LAN IP | La dirección local del router |
| Internet o WAN IP | La conexión del router |

Deje las direcciones LAN y WAN solas para este trabajo. Si tu impresora tiene una dirección manual, regístrela antes de cambiar nada. Asegúrate de que el router puede reservar esa dirección sin conflicto antes de cambiar la impresora a DHCP. Si dos dispositivos ya reclaman el mismo número, resuelva primero el conflicto de direcciones IP. [\[1\]](https://routeriphub.com/es/howto/fix-ip-address-conflict/)

## Añadir la reserva

1. En routers compatibles con TP-Link, abre Advanced → **Network** → DHCP Server → Reserva de direcciones. Algunos modelos muestran la red directamente. [\[1\]](https://www.tp-link.com/us/support/faq/182/)
2. Seleccione Agregar. Seleccione el dispositivo conectado si se ofrece, o introduzca su dirección MAC y la dirección IPv4 elegida.
3. Utilice una dirección en la subred local que tu router acepte. Comprueba las reservas existentes y el equipo configurado manualmente antes de elegir un nuevo número. Algunos modelos requieren que la dirección esté dentro del grupo DHCP, mientras que otros imponen diferentes reglas; siga el rango aceptado de tu router. No asuma que todas las direcciones no utilizadas en la subred están disponibles.
4. Guardar la entrada y confirmar Estado o Activar esta entrada está activado. Si el modelo requiere un reinicio, organice una interrupción corta primero.
5. Reconecta el dispositivo o renueva su concesión DHCP sin olvidar tu red Wi-Fi guardada. Revisa su IP actual en el dispositivo mismo y envía una impresión de prueba.

Si utiliza un Deco compatible en modo router, la guía de reserva Deco muestra Más → Avanzado → Reserva de direcciones → +. Seleccione Seleccione entre el Cliente para reservar la dirección actual. Para Google Nest Wi-Fi, consulte los pasos de reserva de Google. [\[1\]](https://www.tp-link.com/us/support/faq/1795/) [\[2\]](https://support.google.com/googlehome/answer/6274660?hl=en)

[Imagen: Confirme que la entrada guardada coincide con el dispositivo, y luego renueve la concesión DHCP.]

Confirme que la entrada guardada coincide con el dispositivo, y luego renueve la concesión DHCP.

## La regla guardada pero la dirección no cambió

| Resultado | Siguiente comprobación |
| --- | --- |
| La antigua dirección sigue siendo | Comprueba si el dispositivo todavía tiene una concesión DHCP activo, utiliza una IP manual o ahora tiene una dirección MAC diferente. |
| El router rechaza el número | Comprueba su rango permitido y busque una reserva duplicada. |
| La dirección coincide pero la impresión falla | Comprueba la conexión de la impresora y el puerto guardado. [\[1\]](https://routeriphub.com/es/howto/hp-printer-offline-after-router-change/) |

### ¿Una reserva abre un puerto a Internet?

No. Una reserva mantiene un destino local predecible. Reenvío de puerto es un ajuste separado. Puede dejarlo fuera para la impresión doméstica ordinaria. [\[1\]](https://routeriphub.com/es/howto/port-forwarding-gaming-servers/)

### ¿Cómo puedo deshacer una reserva?

Desactivar o eliminar esa entrada y dejar que el dispositivo solicite un alquiler de nuevo. Puede recibir el mismo número por casualidad. Comprueba que la reserva se ha ido de la tabla para confirmar el cambio.

No se reclaman resultados de pruebas de hardware.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes TP-Link, Apple, Google and ASUS DHCP documentation

Actualizado 30 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [Comience con el dispositivo que necesita una dirección constante](https://routeriphub.com/es/howto/reserve-ip-address-on-router/#start-with-the-device-that-needs-a-steady-address)
- [Encuentra el router que emite direcciones](https://routeriphub.com/es/howto/reserve-ip-address-on-router/#find-the-router-that-issues-addresses)
- [Añadir la reserva](https://routeriphub.com/es/howto/reserve-ip-address-on-router/#add-the-reservation)
- [La regla guardada pero la dirección no cambió](https://routeriphub.com/es/howto/reserve-ip-address-on-router/#the-rule-saved-but-the-address-didnt-change)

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

- [Qué hacer si aparece «La conexión no es privada» al acceder al router →](https://routeriphub.com/es/howto/router-login-connection-not-private/)
- [Cómo cambiar la dirección IP de la red LAN del router →](https://routeriphub.com/es/howto/change-router-lan-ip-address/)
- [Cómo acceder a la configuración de un router de fibra Huawei →](https://routeriphub.com/es/howto/access-huawei-fiber-router-settings/)
