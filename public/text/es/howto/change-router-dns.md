# Cómo cambiar los servidores DNS del router

Canonical HTML: https://routeriphub.com/es/howto/change-router-dns/

Seguridad y DNS 4 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Cómo aplicar DNS personalizados en tu router]

Cómo aplicar DNS personalizados en tu router

Para cambiar el router DNS, abre la configuración del router y busque DNS en **Internet/WAN** o **LAN/DHCP**. El primero cambia el solucionador que el router utiliza en sentido ascendente; el segundo puede indicar a los clientes que resuelven utilizar directamente. Guarde primero la configuración actual, cambie una configuración y luego pruebe un dispositivo en tu red.

## Resoluciones públicas de DNS recomendadas

Utilice ambas direcciones de un proveedor y una opción de filtrado. Un dispositivo puede utilizar la segunda dirección incluso si la primera es accesible. Mezclar un solucionador de filtrado con uno no filtrado hace que el resultado sea inconsistente.

| Resolver | Par IPv4 | ¿Por qué podrías elegirlo? |
| --- | --- | --- |
| Estándar Cloudflare | `1.1.1.1`, `1.0.0.1` | Las opciones Familias de Cloudflare usan diferentes direcciones. |
| Google Public DNS | `8.8.8.8`, `8.8.4.4` | DNS público de uso general con validación DNSSEC. |
| Quad9 recomendado | `9.9.9.9`, `149.112.112.112` | Bloquea los dominios que los alimentan de amenaza Quad9 clasifican como maliciosos. |
| AdGuard DNS predeterminado | `94.140.14.14`, `94.140.15.15` | Bloquea algunos dominios de anuncios y seguimientos. No bloqueará todo ni eliminará los anuncios que compartan una dirección con el contenido que uses. |

No hay una opción más rápida para cada red. DNS puede afectar la rapidez con que termina una búsqueda de nombres, pero no aumenta la velocidad de su plan de Internet o fijar Wi-Fi débil. Un solucionador de filtrado también puede bloquear un sitio o servicio que espera utilizar. Para una primera comparación, prueba en un dispositivo antes de cambiar la configuración para todos.

En una red que utiliza tanto IPv4 como IPv6, sus clientes pueden aprender IPv6 DNS por separado. Utilice el par IPv6 documentado del solucionador si tu router ofrece una configuración correspondiente, en lugar de poner una dirección IPv4 en un campo IPv6. No apague IPv6 sólo para hacer que la prueba se ajuste. La documentación de configuración de Google Public DNS muestra cómo la configuración difiere por dispositivo y versión IP. [\[1\]](https://developers.google.com/speed/public-dns/docs/using)

## Cómo aplicar DNS personalizados en tu router

### 1. Elija si desea cambiar el router o un dispositivo

Si sólo un teléfono o navegador tiene un problema, primero comprueba ese dispositivo. Un cambio de router es útil cuando administra la red y quiere una configuración común para los dispositivos que utilizan DNS automático. Si toda la red se desconecta repentinamente, comprueba la conexión primero. Un nuevo solucionador no restaurará una línea desconectada. [\[1\]](https://routeriphub.com/es/howto/wifi-connected-no-internet-android-iphone/)

### 2. Encontrar los controles DNS correctos

Abre la página de configuración del router desde su propia red. Confirme que llegó al router esperado antes de iniciar sesión. Si el router utiliza [192.168.1.1](https://routeriphub.com/es/ip/192-168-1-1/), abre esa dirección directamente; de lo contrario, utilice la dirección que se muestra en el dispositivo. Grabe el modo y direcciones DNS actuales, o guarde una copia privada de la configuración correspondiente. A continuación, comprueba las instrucciones del modelo. La guía DNS de TP-Link separa su configuración de Internet de los routers DHCP en tu módem DSL. [\[1\]](https://routeriphub.com/es/howto/access-my-router-settings-page/) [\[2\]](https://www.tp-link.com/us/support/faq/1712/)

| Ajuste | Lo que puede cambiar | Lo que puede ver en un cliente |
| --- | --- | --- |
| Internet/WAN DNS | El solucionador de aguas arriba del router, si proporciona DNS a los clientes. | El cliente puede mostrar la dirección LAN del router como DNS. Eso puede ser normal si el router reenvía búsquedas. |
| LAN/DHCP DNS | Los servidores DNS entregaron a los clientes mientras recibían o renovaban una concesión DHCP. | Un cliente configurado para DNS automático puede mostrar las direcciones IP del proveedor después de reconectarse. |
| Dispositivo o navegador DNS | Resolver para ese dispositivo o navegador, de acuerdo con sus propios ajustes. | El cliente o la aplicación pueden continuar usando su DNS personalizado, incluso después de un cambio de router. |

Si tu impresora o servidor utiliza un nombre de host privado, tenga en cuenta la resolución de nombre local. Señalar clientes directamente al DNS público puede impedir que los nombres suministrados por el router o la red se resuelvan. Pruebe cualquier servicio local del que dependa antes de lanzar el cambio.

### 3. Introduzca el par y aplicar

Elija **DNS** manual en el control DNS, introduzca ambas direcciones y guarde. No cambie toda la conexión WAN a IP estática sólo para hacer que los campos DNS sean editables. Los campos de dirección toman números; una función DNS cifrada puede en su lugar pedir un nombre de host o un endpoint HTTPS. Utilícelo sólo si tu router y el solucionador elegido soportan el mismo protocolo. Escribir la IP de un solucionador público en un campo DNS regular no cifra la conexión.

### 4. Verificar desde un cliente

Reconecta un dispositivo que utiliza la configuración automática de red o renueva su concesión DHCP como el fabricante del dispositivo recomienda. Revisa su configuración DNS, y luego abre dos sitios web no relacionados. Si cambiaste WAN DNS y el cliente sigue listando el router, comprueba el valor de DNS en el router en lugar de tratar esa pantalla como un fallo. Una búsqueda manual contra un servidor específico comprueba que el servidor; no prueba que el navegador lo está utilizando.

El navegador Secure DNS, una VPN o un perfil DNS por dispositivo puede anular la configuración del router. Compare la aplicación o dispositivo que realmente utiliza. Si un sitio web todavía abre una dirección obsoleta, la guía de caché DNS explica cuando se limpia una caché local ayuda. No hay necesidad de tirar todos los dispositivos automáticamente. [\[1\]](https://routeriphub.com/es/howto/how-to-flush-dns-cache/)

### 5. Retroceda si los sitios normales dejan de cargar

Devuelve la configuración a su valor automático o personalizado anterior, guarda y reconecta el dispositivo de prueba. Si un nombre de host local se rompió después de una edición LAN/DHCP, restaura primero la configuración DNS DHCP anterior. Comprueba cómo el proveedor suministra DNS si su puerta de enlace no expone la configuración. No vuelva a configurar el router de fábrica o cambie cómo se conecta la puerta de enlace sólo para deshacer una edición DNS.

## FAQs

### ¿El cambio de router DNS afecta a dispositivos locales como 192.168.1.1?

Una IP numérica como 192.168.1.1 no necesita una búsqueda DNS. Un nombre de dispositivo local puede seguir dependiendo del router o de un servidor DNS local. Pruebe los nombres y servicios de red que utiliza antes de aplicar DNS público a todos los clientes.

### ¿Por qué mi router ISP hace gris la configuración DNS?

Algunos portales gestionados por el proveedor restringen esos controles. Comprueba la documentación del modelo o pregunte al proveedor si la configuración está disponible. Si sólo necesita un solucionador diferente en un dispositivo que administra, pruebe la configuración del dispositivo en lugar de cambiar el modo de funcionamiento de la puerta de enlace.

[Imagen: FAQs]

FAQs

## En resumen

Elija si el router o los dispositivos deben hacer búsquedas, introduzca un par de solucionadores correspondientes y pruebe. Escriba la configuración anterior para que pueda deshacer el cambio si los sitios públicos o los nombres de dispositivos locales dejan de funcionar.

[Imagen: En resumen]

En resumen

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes TP-Link and official Cloudflare, Google, Quad9 and AdGuard resolver documentation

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

- [Resoluciones públicas de DNS recomendadas](https://routeriphub.com/es/howto/change-router-dns/#recommended-public-dns-resolvers)
- [Cómo aplicar DNS personalizados en tu router](https://routeriphub.com/es/howto/change-router-dns/#how-to-apply-custom-dns-on-your-router)
- [FAQs](https://routeriphub.com/es/howto/change-router-dns/#faqs)
- [En resumen](https://routeriphub.com/es/howto/change-router-dns/#bottom-line)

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

- [Port Forwarding Guide →](https://routeriphub.com/es/howto/port-forwarding-gaming-servers/)
- [Guest Wi-Fi Setup →](https://routeriphub.com/es/howto/guest-wifi-network-setup/)
- [Flush DNS Cache →](https://routeriphub.com/es/howto/how-to-flush-dns-cache/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Ingeniero de soporte de redes • Más de 12 años

Router settings and DNS addresses checked against vendor and resolver documentation.
