# Cómo configurar el Wi-Fi desde 192.168.1.1

Canonical HTML: https://routeriphub.com/es/howto/wireless-settings-192-168-1-1/

Inicio de sesión y acceso 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Únete a tu propio **Wi-Fi** principal y abre [192.168.1.1](https://routeriphub.com/es/ip/192-168-1-1/) en un navegador si esa es la dirección de tu router. Inicia sesión con las credenciales de administrador del router, luego busca Wireless, Wi-Fi o **WLAN**. Antes de cambiar nada, combine el nombre de la red en esa pantalla con el que usan tus dispositivos.

[Imagen: Busque el nombre de la red en el menú inalámbrico antes de editarlo.]

Busque el nombre de la red en el menú inalámbrico antes de editarlo.

## Abrir el menú Wi-Fi

1. Conéctese a tu red principal. Si planea cambiar la contraseña, una conexión Ethernet a un puerto LAN puede mantener la página de configuración accesible mientras se reconecta Wi-Fi, aunque el router puede reiniciarse al guardar.
2. Comprueba su puerta de enlace actual. En un iPhone, abre Configuración → Wi-Fi y toque el icono de información junto a la red conectada. Lea **Router**. En Windows, ejecute `ipconfig` y lea Puerta de enlace predeterminada bajo el adaptador activo. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/)
3. Escriba la dirección en una nueva pestaña del navegador. Si su puerta de enlace muestra [192.168.0.1](https://routeriphub.com/es/ip/192-168-0-1/), utilice ese número en su lugar. Utilice la dirección HTTP o HTTPS documentada para su modelo exacto. Comprueba la identidad del router antes de introducir la contraseña de administrador y pare si se abre una advertencia de seguridad inesperada o una página desconocida.
4. Encuentra el menú inalámbrico. En un teléfono, es posible que necesite expandir el menú en la parte superior de la página primero.

| Interfaz | Dónde buscar |
| --- | --- |
| NETGEAR Nighthawk con la pantalla de inicio BASIC | Seleccione Wireless. |
| TP-Link con una pestaña Avanzado | Abrir avanzado → Wireless → Configuración inalámbrica. En los modelos Wi-Fi 8 más recientes, utilice **Wi-Fi → Red principal** en su lugar. |
| PLDT Panel de control de casa con una pestaña básica | Elija Basic → Configuración de la LAN inalámbrica (WLAN) en el tablero de fibra documentado. |

Los menús varían según el modelo. Consulte la guía de menús inalámbricos NETGEAR o la guía de configuración inalámbrica TP-Link para esas interfaces documentadas. Si su página muestra un resumen Wi-Fi, busque un control de edición junto al nombre de la red. Una tabla de dispositivos conectados suele llevarte a dispositivos individuales, así que vuelve al menú principal para cambiar la red misma. Si tu modelo solo admite la gestión de aplicaciones, usa su aplicación oficial; una dirección de puerta de enlace no es una garantía de acceso web. [\[1\]](https://kb.netgear.com/24095/) [\[2\]](https://www.tp-link.com/us/support/faq/3085/)

[Imagen: Utilice una conexión LAN si necesita mantenerse conectado mientras cambia de Wi-Fi.]

Utilice una conexión LAN si necesita mantenerse conectado mientras cambia de Wi-Fi.

## ¿Qué campo debe editar?

| Lo que quieres hacer | Campo a buscar |
| --- | --- |
| Cambiar el nombre que aparece en los teléfonos | SSID o nombre de red |
| Cambiar la contraseña que usan las personas para unirse | Contraseña Wi-Fi, clave de red o clave pre-compartida |
| Comprobar si una banda está transmitiendo | Habilitar Radio Inalámbrico y el nombre de la banda |
| Crear una red separada para los visitantes | Red de invitados |

Si sólo necesita una nueva contraseña, deje la radio, el canal y el modo de seguridad en paz. Si el objetivo es nombres separados, siga la guía Wi-Fi de 2,4 GHz y 5 GHz. Siga la guía de cambio de contraseñas Wi-Fi para ayudar a actualizar los dispositivos después. [\[1\]](https://routeriphub.com/es/howto/separate-2-4-ghz-and-5-ghz-wifi/) [\[2\]](https://routeriphub.com/es/howto/change-wifi-password/)

### ¿Por qué hay un solo nombre de red?

Un router puede usar un nombre para 2,4 GHz y 5 GHz. En los modelos TP-Link con Smart Connect, un conjunto de campos se puede aplicar a ambas bandas. Comprueba las etiquetas de las bandas antes de guardar. Puede mantener un nombre compartido si ambas bandas están funcionando.

## He iniciado sesión, pero la red que uso está faltando

Supongamos que tu teléfono está conectado a **MapleHouse**, mientras que la puerta de enlace lista **MapleHouse-Old**. Si recientemente ha añadido un sistema de malla, es posible que esté mirando el Wi-Fi integrado en la puerta de enlace de su proveedor. Cambiar su contraseña podría dejar sin tocar cada dispositivo en MapleHouse.

| Lo que ves | Siguiente comprobación |
| --- | --- |
| El nombre de la red pertenece a otra caja | Mira en los propios controles de la malla o punto de acceso. |
| Una página de estado sin opciones de edición | Consulte las instrucciones de acceso del proveedor para la gestión basada en aplicaciones. [\[1\]](https://routeriphub.com/isp/) |
| Una red de invitados con un nombre similar | Regresa a la sección Wi-Fi primaria antes de guardar. |

[Imagen: Compare el nombre Wi-Fi conectado con la red que se muestra en la configuración del router.]

Compare el nombre Wi-Fi conectado con la red que se muestra en la configuración del router.

### ¿Qué pasa si el navegador se desconecta cuando guardo?

Abre la lista Wi-Fi de tu teléfono. Si ha cambiado el nombre, únase al nuevo. Si mantiene el nombre y cambió la contraseña, actualiza la conexión guardada. Confirme que tu teléfono está en Wi-Fi en lugar de datos móviles. Cuando un dispositivo se vuelva a conectar correctamente, vuelva a abrir el menú inalámbrico y confirme el nombre guardado antes de actualizar el resto.

Las rutas de menú se comprobaron con la documentación NETGEAR, TP-Link y PLDT; los nombres de red MapleHouse son ejemplos.

No se reclaman resultados de pruebas de hardware.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes NETGEAR, TP-Link and PLDT support documentation

Actualizado 29 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [Abrir el menú Wi-Fi](https://routeriphub.com/es/howto/wireless-settings-192-168-1-1/#open-the-wi-fi-menu)
- [¿Qué campo debe editar?](https://routeriphub.com/es/howto/wireless-settings-192-168-1-1/#which-field-should-you-edit)
- [He iniciado sesión, pero la red que uso está faltando](https://routeriphub.com/es/howto/wireless-settings-192-168-1-1/#im-signed-in-but-the-network-i-use-is-missing)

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

- [Por qué cambia la dirección IP de tu router →](https://routeriphub.com/es/howto/router-ip-address-keeps-changing/)
- [192.168.0.1 o 192.168.1.1 ¿Qué dirección usa tu router? →](https://routeriphub.com/es/howto/192-168-0-1-vs-192-168-1-1/)
- [Por qué puedes acceder al router desde el teléfono pero no desde la computadora →](https://routeriphub.com/es/howto/router-login-works-on-phone-not-computer/)
