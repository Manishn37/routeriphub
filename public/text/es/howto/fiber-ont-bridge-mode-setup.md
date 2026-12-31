# Cómo configurar la ONT de fibra en modo puente

Canonical HTML: https://routeriphub.com/es/howto/fiber-ont-bridge-mode-setup/

Restablecimiento y modo puente 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: FAQs]

FAQs

Respuesta rápida: Si sólo necesita una mejor conexión Wi-Fi, mantenga el enrutamiento de la pasarela ISP y utilice su propio router en modo punto de acceso. Si tu router necesita administrar la conexión en sí, comprueba qué modo admite su proveedor. El modo Puente de la puerta de cable de AT&T, un Fios ONT separado, funciona de manera diferente.

Un terminal de red óptica (ONT) convierte la conexión de fibra a un formulario que su equipo de red puede utilizar. Puede ser una caja separada o parte de una puerta de enlace. El modo puente normalmente desactiva el enrutamiento en la puerta de enlace del proveedor; IP Passthrough entrega la dirección IPv4 de la conexión a un router mientras que el gateway del proveedor permanece en la configuración. Ninguna de las dos opciones promete una IP pública, y las reglas de equipamiento y servicio del ISP siguen aplicándose.

| Proveedor | Equipo o dirección a comprobar | Qué confirmar |
| --- | --- | --- |
| [Fibra AT&T](https://routeriphub.com/isp/att-fiber-gateway-login-admin-access/) | BGW320 o BGW210; [192.168.1.254](https://routeriphub.com/es/ip/192-168-1-254/) en una puerta de entrada sin cambios | Utilice IP Passthrough si es compatible. El BGW permanece conectado a la línea. |
| [Verizon Fios](https://routeriphub.com/isp/verizon-fios-gateway-login-admin-access/) | Separar el router ONT y Fios; el router utiliza comúnmente [192.168.1.1](https://routeriphub.com/es/ip/192-168-1-1/) | Confirme si ONT Ethernet está activo y si su configuración de servicio es compatible con un router personal. Pregunte sobre los equipos de TV y otros servicios combinados antes de cambiar cables. |
| [CenturyLink / Fibra cuántica](https://routeriphub.com/isp/centurylink-modem-login-admin-access/) | Busque el modelo gateway o SmartNID; utilice su dirección local documentada | Confirme si el puente transparente es compatible y dónde el proveedor espera cualquier etiquetado VLAN. La guía WAN de CenturyLink dirige a los usuarios a apoyar la configuración de transporte en su área. No asuma que una sola VLAN funciona para todas las líneas. [\[1\]](https://www.centurylink.com/home/help/internet/modems-and-routers/advanced-setup/wan-settings.html) |
| [Xfinity xFi](https://routeriphub.com/isp/xfinity-gateway-login-admin-access/) | Puerta de cable en este ejemplo; [10.0.0.1](https://routeriphub.com/es/ip/10-0-0-1/) es una dirección local común | Xfinity documenta el modo puente por separado. Desactiva el enrutamiento de pasarela y la red Wi-Fi privada. Comprueba las limitaciones de servicio y equipo antes de cambiar de modo. [\[1\]](https://www.xfinity.com/support/articles/wireless-gateway-enable-disable-bridge-mode) |

Antes de empezar, registre la configuración de disposición de cable y pasarela de trabajo. Comprueba que tiene el equipo requerido y que sabe cómo restaurar la configuración antigua. Si el proveedor administra la caja o la opción necesaria no es visible, póngase en contacto con el proveedor en lugar de cambiar la configuración no relacionada. Antes de cambiar de modo, identifique la configuración local disponible de Huawei ONT si es su equipo. [\[1\]](https://routeriphub.com/es/howto/access-huawei-fiber-router-settings/)

## Cómo configurar el paso de fibra de AT&T BGW320 IP

Utilice esta sección para una pasarela AT&T que está autorizado a administrar. Si sólo desea que su nuevo router transmita Wi-Fi, configurarlo como un punto de acceso en su lugar. [\[1\]](https://routeriphub.com/es/howto/two-routers-access-point-mode/)

[Imagen: Cómo configurar el paso de fibra de AT&T BGW320 IP]

Cómo configurar el paso de fibra de AT&T BGW320 IP

1. Mantenga el BGW conectado tal como está. Ejecute Ethernet desde un puerto **LAN** de BGW hasta el puerto **WAN** de su propio router. Confirme el enlace Ethernet antes de hacer un cambio de configuración.
2. Abre la página de administración local de BGW desde tu red y comprueba que la pantalla es la puerta de enlace esperada. Abre **Firewall → IP Passthrough** y utilice el código de acceso de dispositivos de la puerta de enlace si se le solicita.
3. Para una pasarela con esas opciones, elija **Passthrough** y DHCPS-fijo. Instrucciones IP Passthrough de AT&T describen la selección de un dispositivo que debe recibir el alquiler IPv4. Coincide con la entrada a la dirección **WAN** MAC de tu router se muestra en su página de estado. No seleccione un portátil, interruptor, o la interfaz Wi-Fi del router. [\[1\]](https://www.att.com/support/smallbusiness/article-modal/internet/KM1188700/)
4. Guarde la configuración y deja que tu router obtenga o renueve su concesión DHCP automático de WAN. Si es necesario, siga las instrucciones de reinicio del proveedor. Comprueba la página de estado de WAN, a continuación, confirme que un teléfono o computadora conectado a tu router puede navegar.
5. Deje el Wi-Fi de la pasarela en paz para esa primera prueba. Después de tanto el acceso y el trabajo de servicio, usted puede decidir si guardarlo para un dispositivo que todavía depende de él o apagarlo para evitar la transmisión de una red adicional. No deshabilite los filtros de paquetes ni apague el firewall de su propio router para esta configuración.

Si tu router recibe una dirección privada desde la pasarela AT&T, primero comprueba que ha seleccionado la interfaz WAN correcta y que la concesión DHCP se ha actualizado. Si todavía no se ve bien, pídele a AT&T que confirme la dirección esperada para tu línea en lugar de cambiar las reglas del cortafuegos o asumir que todos los planes se comportan de la misma manera. Si se pierde el acceso a Internet, revertir la configuración que cambió utilizando los pasos documentados de la pasarela y volver a la disposición de cable de trabajo conocido. Evite un restablecimiento de fábrica sólo para deshacer un solo cambio.

## FAQs

### ¿Qué pasa si no enciendo el modo Bridge al conectar mi propio router?

Si ambos dispositivos están actuando como routers, su hogar puede tener dos capas de NAT. La navegación normal puede seguir funcionando, pero algunos juegos y conexiones entrantes pueden no funcionar. Si su objetivo principal es la cobertura Wi-Fi, utilice el modo de punto de acceso en su propio dispositivo y deje la puerta de enlace existente a cargo de enrutamiento.

### ¿Debo desactivar Wi-Fi en la pasarela ISP después de habilitar IP Passthrough?

Es opcional con AT&T IP Passthrough. Primero comprueba el acceso a Internet y Wi-Fi de tu propio router, y comprueba si algo todavía utiliza la red de pasarela ISP. Un modo diferente puede comportarse de manera diferente: Xfinity Bridge Mode desactiva el Wi-Fi privado de la puerta de enlace como parte del interruptor.

## En resumen

Mantenga la configuración de trabajo del proveedor si todo lo que necesita es una mejor cobertura. Si su propio router necesita hacerse cargo de la enrutamiento, confirme su equipo exacto y el modo soportado por el proveedor, haga un cambio a la vez y verifica que un cliente cableado o inalámbrico en tu router puede navegar antes de eliminar la red antigua.

[Imagen: En resumen]

En resumen

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

FuentesAT&T, Verizon, CenturyLink, Quantum Fiber and Xfinity documentation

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

- [Cómo configurar el paso de fibra de AT&T BGW320 IP](https://routeriphub.com/es/howto/fiber-ont-bridge-mode-setup/#how-to-configure-atandt-fiber-bgw320-ip-passthrough)
- [FAQs](https://routeriphub.com/es/howto/fiber-ont-bridge-mode-setup/#faqs)
- [En resumen](https://routeriphub.com/es/howto/fiber-ont-bridge-mode-setup/#bottom-line)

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

- [Router Factory Reset →](https://routeriphub.com/es/howto/30-second-hard-factory-reset/)
- [IPv6 Gateway Discovery →](https://routeriphub.com/es/howto/ipv6-default-gateway-discovery/)
- [AT&T Gateway Router Ports →](https://routeriphub.com/es/howto/which-port-plug-router-att-gateway/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Ingeniero de soporte de redes • Más de 12 años

Basado en la documentación de fabricantes y proveedores.
