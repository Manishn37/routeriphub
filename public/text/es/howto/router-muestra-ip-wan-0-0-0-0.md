# ¿Por qué mi router muestra 0.0.0.0 como su IP WAN?

Canonical HTML: https://routeriphub.com/es/howto/router-muestra-ip-wan-0-0-0-0/

Solución de problemas 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Una dirección IPv4 WAN de `0.0.0.0` suele significar que el router no ha obtenido una dirección IPv4 utilizable en esa conexión. Comprueba si el puerto WAN detecta un cable y luego verifica cómo asigna direcciones tu proveedor. Si internet sigue funcionando, confirma que estás consultando la conexión activa.

[Imagen: Portátil junto a un router mostrando Dirección IPv4 de Internet 0.0.0.0 y Desconectado]

Confirma que el cero está en el campo de dirección IPv4 de Internet o WAN, no solo en un campo de ruta o DNS.

## ¿Dónde ves los ceros?

Un router puede asignar una dirección local a tu portátil y abrir su página de configuración incluso cuando la conexión a internet ha fallado. Por ejemplo, acceder a [192.168.0.1](https://routeriphub.com/es/ip/192-168-0-1/) solo demuestra que puedes comunicarte con un dispositivo de tu red doméstica.

[Abre el panel del router](https://routeriphub.com/es/howto/access-my-router-settings-page/) y busca en **Internet** o **WAN**. En algunos routers TP-Link, abre **Advanced → Status**. Anota el nombre exacto del campo.

| Campo que muestra ceros | Qué significa para esta comprobación |
| --- | --- |
| Dirección IPv4 de Internet activa | Empieza por la conexión WAN que se indica a continuación. |
| WAN secundaria o de respaldo | Comprueba qué conexión lleva el tráfico. Un puerto inactivo puede no tener dirección. |
| Destino de ruta `0.0.0.0/0` | Esto identifica una ruta IPv4 predeterminada. Busca el campo separado de dirección WAN. |
| Dirección de puerta de enlace o DNS | Revisa el campo separado de dirección IPv4 WAN activa antes de sacar conclusiones. |

## ¿El router detecta el cable?

1. Sigue el cable Ethernet desde el módem o terminal de fibra hasta el puerto **WAN** o **Internet** del router. Comprueba la asignación de puertos si tu modelo tiene puertos configurables.
2. Presiona ambos conectores Ethernet hasta que queden bien sujetos. Deja la fibra óptica en su sitio.
3. Actualiza la pantalla de estado y busca un cambio de **Desconectado** (Unplugged) a una velocidad de conexión o **Enlace activo** (Link up). Si sigue diciendo desconectado, prueba con un cable Ethernet que sepas que funciona.
4. Compara el indicador de servicio del equipo aguas arriba con su manual. Un enlace Ethernet activo puede coexistir con un corte del proveedor.

| Lo que ves ahora | Dónde mirar a continuación |
| --- | --- |
| WAN desconectada con dos cables | Confirma el puerto habilitado en el módem o la puerta de enlace. |
| Enlace Ethernet activo, luz de servicio anormal | Comprueba si hay un corte del proveedor o un problema de activación. |
| Enlace activo, servicio normal, IPv4 sigue en cero | Revisa el tipo de conexión guardado. |

[Imagen: Cable Ethernet azul entre un puerto LAN de un módem y un puerto WAN de un router]

Identifica el puerto de Internet real y confirma la conexión física.

## Haz coincidir el tipo de conexión con tu servicio

Revisa la documentación o la configuración del router anterior antes de cambiar este campo. Un router recién instalado puede detectar el cable perfectamente y aun así tener el método de inicio de sesión incorrecto.

| Requisito del proveedor | Siguiente paso |
| --- | --- |
| IP automática o DHCP | Usa **Renovar** (Renew) si aparece disponible. Después de reemplazar un router, pregunta si el proveedor necesita liberar una concesión anterior o registrar el nuevo equipo. |
| PPPoE | Comprueba si hay un error de autenticación. Confirma el nombre de usuario y la contraseña del servicio con el ISP. |
| IPv4 estática | Compara la dirección, la subred y la puerta de enlace proporcionadas con los valores guardados. No copies la dirección de tu portátil. |

Si el proveedor requiere una VLAN de Internet específica, pide su configuración exacta. Cuando uses [un router personal detrás de una puerta de enlace de fibra](https://routeriphub.com/es/howto/fiber-ont-bridge-mode-setup/), confirma qué equipo debe establecer la conexión antes de introducir los datos de PPPoE.

[Imagen: Portátil con opciones genéricas de Tipo de conexión WAN: IP dinámica DHCP, PPPoE e IP estática]

Usa solo el tipo de conexión especificado por tu proveedor; las etiquetas del menú varían.

### ¿Qué pasa si los sitios web siguen cargando?

Compruébalo desde un segundo dispositivo con los datos móviles desactivados temporalmente. Revisa la WAN activa, el estado de IPv6 y si la unidad está actuando como punto de acceso. Pregunta a tu ISP cómo entrega IPv4 si utiliza un servicio basado en IPv6. Evita cambiar una configuración que funciona solo para rellenar un campo.

### ¿Cuándo debo llamar al proveedor?

Si el puerto correcto tiene enlace y el tipo de conexión esperado sigue fallando, facilita a soporte los modelos de los equipos, la hora del fallo y el mensaje de estado exacto. Menciona si un router anterior funcionaba con ese mismo cable e incluye la zona horaria si compartes la hora de un corte. Mantén las contraseñas de cuenta y otros datos identificativos fuera de las capturas de pantalla.

## Fuentes

[Comprobaciones de dirección WAN de TP-Link](https://www.tp-link.com/us/support/faq/1556/) · [Solución de problemas de internet de ASUS](https://www.asus.com/us/support/faq/1030645/) · [Detección de puerto WAN de TP-Link](https://service-provider.tp-link.com/faq/361/) · [Ejemplo de ruta predeterminada de Microsoft](https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-netroute)

No se afirman resultados de pruebas prácticas de hardware.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes Documentación de TP-Link, ASUS y Microsoft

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

- [¿Dónde ves los ceros?](https://routeriphub.com/es/howto/router-muestra-ip-wan-0-0-0-0/#where-do-you-see-the-zeros)
- [¿El router detecta el cable?](https://routeriphub.com/es/howto/router-muestra-ip-wan-0-0-0-0/#does-the-router-detect-the-cable)
- [Haz coincidir el tipo de conexión con tu servicio](https://routeriphub.com/es/howto/router-muestra-ip-wan-0-0-0-0/#match-the-connection-type-to-your-service)
- [Fuentes](https://routeriphub.com/es/howto/router-muestra-ip-wan-0-0-0-0/#sources)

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
- [Cómo configurar la ONT de fibra en modo puente →](https://routeriphub.com/es/howto/fiber-ont-bridge-mode-setup/)
- [Cómo solucionar el doble NAT sin reemplazar tu router →](https://routeriphub.com/es/howto/solucionar-doble-nat/)
