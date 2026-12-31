# Cómo usar un segundo router como punto de acceso

Canonical HTML: https://routeriphub.com/es/howto/two-routers-access-point-mode/

Wi-Fi y redes mesh 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Verificar Cero Doble NAT]

Verificar Cero Doble NAT

Utilice el modo de punto de acceso (AP) integrado del segundo router si tiene uno, y conecta el cable Ethernet al puerto que especifica su manual. Si no hay modo AP, utilice una configuración manual de LAN a LAN sólo si el segundo router le permite cambiar su dirección LAN y apagar su servidor DHCP. Deje el router principal a cargo.

El cable por sí solo no determina cómo se comporta la segunda caja. Un puerto WAN en modo router normalmente pone a los clientes detrás de un segundo router; el mismo puerto puede ser el enlace ascendente correcto en un modelo que lo reutiliza en modo AP. Comprueba la configuración del modo antes de mover cables. Para el equipo de malla TP-Link, utilice la guía de modo de punto de acceso Deco. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-access-point-mode/)

## Pasos de configuración de puntos de acceso

| Lo que el segundo router soporta | Qué instrucciones de uso | Enlace ascendente desde el router principal |
| --- | --- | --- |
| Modo AP incorporado | Activar el modo y seguir el asistente de configuración | Principal router LAN → el puerto AP especificado para su modelo |
| No hay modo AP, pero la dirección LAN editable y la configuración DHCP | Configure el segundo router manualmente antes de unirse a las redes | router principal LAN → router secundario LAN |
| Ninguna de las opciones está documentada o disponible | Detenga y comprueba el modelo exacto o utilice un punto de acceso dedicado | No conecta dos routers con configuraciones de LAN en conflicto |

1. Configure el segundo router por separado. Primero comprueba la dirección actual del router principal. Si necesita el método manual, también encuentre su máscara de subred y rango DHCP en sus ajustes. Luego conecta un portátil a un puerto LAN en el segundo router, dejando el enlace Ethernet entre routers desconectados. Apague temporalmente el Wi-Fi del portátil si todavía está conectado al router principal. Confirme que ha abierto la configuración del segundo router antes de cambiar cualquier cosa. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/)
2. Busque el modo AP integrado. Seleccione si su modelo lo soporta. Las instrucciones del modo AP de ASUS muestran un ejemplo: deja que el router principal asigne una dirección, y luego conéctese al enlace uplink WAN o LAN soportado en el AP. No aplique la dirección manual y los pasos de DHCP que se encuentran abajo en la parte superior de la configuración integrada a menos que las instrucciones del modelo las llamen. Después de conectarse, comprueba que la página de configuración reporta el modo de acceso a puntos. [\[1\]](https://www.asus.com/support/faq/1015009/)
3. Manual solamente: dé a Router 2 su propia dirección LAN. Siga la ruta manual en la guía de configuración AP de TP-Link para dispositivos compatibles. Utilice una dirección gratuita en la subred de Router 1 pero fuera de su piscina de direcciones automáticas. Por ejemplo, si el router 1 usa `192.168.1.1/24` y asigna direcciones de `192.168.1.100` a [192.168.1.2](https://routeriphub.com/es/ip/192-168-1-2/)54, puede usar 192.168.1.2 para el router 2 si esa dirección no está asignada ni reservada. Anótela. Es posible que tenga que volver a conectarse y abrir la nueva dirección después de guardar. [\[1\]](https://www.tp-link.com/us/support/faq/1384/)
4. Sólo manual: apague DHCP en Router 2. Desactive su servidor DHCP antes de conectar ambos routers. Deje DHCP activado en Router 1. Si su portátil pierde tu conexión con Router 2 en este punto, eso no significa que la configuración falló: ningún dispositivo en el cable aislado está repartiendo nuevas direcciones. Después de hacer el enlace, vuelva a conectar el portátil para que el router principal pueda darle un nuevo concesión DHCP.
5. Da al punto de acceso un nombre Wi-Fi. Un nombre diferente facilita la primera prueba de conexión: puedes saber exactamente qué unidad se unió el teléfono. Puede utilizar el mismo nombre, contraseña y configuración de seguridad compatible más tarde, pero los dispositivos deciden cuándo cambiar; los nombres coincidentes no añadirán roaming malla. Si establece 2.4 canales de GHz manualmente, evite utilizar el mismo canal ocupado en puntos de acceso cercanos.
6. Conecta un enlace Ethernet. Con el modo AP integrado, utilice el puerto designado en la guía de modelos. Con la configuración manual, ejecute un cable Ethernet entre un puerto **LAN** en cada router y deje el puerto WAN/Internet secundario sin usar. Lea las etiquetas de puerto impresas en lugar de depender del color.

## Verificar Cero Doble NAT

Comience con un cliente en el Wi-Fi del segundo **router**. En los detalles de la red del cliente, comprueba el campo IP, subred y Router o Por defecto Gateway. En el ejemplo anterior, el cliente debe recibir una dirección en la subred principal y mostrar `192.168.1.1` como su puerta de enlace. El punto de acceso secundario tiene su propia dirección de gestión, que no es la puerta de enlace del cliente. Si su puerta de enlace cambia entre salas, compare la dirección de cada red. Vea qué hacer cuando la puerta de enlace abre el router incorrecto. Para iniciar sesión en la unidad secundaria después de la configuración, busque su dirección de administración de AP. [\[1\]](https://routeriphub.com/es/howto/router-ip-address-keeps-changing/) [\[2\]](https://routeriphub.com/es/howto/192-168-0-1-opens-wrong-router/) [\[3\]](https://routeriphub.com/es/howto/access-router-in-access-point-mode/)

| Lo que ves | Qué comprobar a continuación |
| --- | --- |
| El cliente obtiene una dirección de la red principal y lista Router 1 como pasarela | Carga una página web nueva a través de Wi-Fi. Para un teléfono, apague brevemente los datos móviles para que no pueda enmascarar una conexión Wi-Fi fallida. |
| El cliente todavía lista Router 2 como puerta de enlace en una subred diferente | Recomprueba el modo de funcionamiento, el puerto seleccionado de enlace ascendente y, para la conversión manual, si el servidor DHCP de Router 2 está desactivado. Reconecta el cliente antes de leer la dirección de nuevo. |
| Internet funciona, pero la antigua dirección de acceso Router 2 ya no se abre | Busque la AP en los dispositivos conectados del router 1 si utiliza dirección automática. Para la configuración manual, utilice la dirección que asignó. El campo de entrada normalmente apunta a Router 1, no a la AP. |

Si su máscara es diferente del ejemplo, utilice la calculadora de subred para comprobar el rango de direcciones. La impresión y el casting locales pueden seguir dependiendo del aislamiento de la red de invitados o de la configuración del dispositivo. Esta comprobación le indica si la segunda caja está actuando como un router separado. No prueba que una puerta de enlace ISP o red de portadora aguas arriba no está utilizando NAT. Si intencionalmente necesita una subred de enrutamiento separada, siga los pasos de cambio y reversión de la dirección LAN. [\[1\]](https://routeriphub.com/tools/subnet-calculator/) [\[2\]](https://routeriphub.com/es/howto/change-router-lan-ip-address/)

## FAQs

[Imagen: FAQs]

FAQs

### ¿En qué puerto conecto el cable Ethernet en el segundo router?

Utilice el enlace ascendente documentado del modelo en modo AP integrado. Algunos dispositivos, incluyendo el ejemplo ASUS, permiten WAN o LAN. Con conversión manual, conecta LAN en el router principal a LAN en el segundo router, dejando vacío el puerto WAN del segundo router.

### ¿Por qué debo desactivar DHCP en el segundo router?

En una configuración manual de LAN a LAN, los dos cuadros comparten una red. Si ambos asignan direcciones, algunos dispositivos pueden recibir la puerta de enlace incorrecta u otra configuración. Mantenga el servidor DHCP del router principal habilitado. En el modo AP integrado, siga las instrucciones del modelo en lugar de desactivar manualmente las características del modo ya maneja.

## En resumen

Elija el modo AP integrado cuando su modelo lo admita y siga sus instrucciones de enlace ascendente. Para una conversión manual, utilice una dirección no utilizada en la subred principal, desactive el servidor DHCP secundario y conecta LAN-to-LAN. Confirme que el cliente puede navegar y utiliza el router principal como pasarela; guarde la dirección separada del AP para futuros cambios.

[Imagen: En resumen]

En resumen

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes ASUS and TP-Link access-point setup documentation

Actualizado 18 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [Pasos de configuración de puntos de acceso](https://routeriphub.com/es/howto/two-routers-access-point-mode/#access-point-configuration-steps)
- [Verificar Cero Doble NAT](https://routeriphub.com/es/howto/two-routers-access-point-mode/#verifying-zero-double-nat)
- [FAQs](https://routeriphub.com/es/howto/two-routers-access-point-mode/#faqs)
- [En resumen](https://routeriphub.com/es/howto/two-routers-access-point-mode/#bottom-line)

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

- [Windows Wi-Fi: No Internet →](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/)
- [Install a WiFi Extender →](https://routeriphub.com/es/howto/install-wifi-extender/)
- [Change Tenda WiFi Password →](https://routeriphub.com/es/howto/change-tenda-wifi-password-without-previous-password/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Ingeniero de soporte de redes • Más de 12 años

Setup methods checked against ASUS and TP-Link documentation.
