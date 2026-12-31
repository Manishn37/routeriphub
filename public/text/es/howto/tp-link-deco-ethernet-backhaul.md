# Cómo conectar unidades TP-Link Deco entre sí por Ethernet

Canonical HTML: https://routeriphub.com/es/howto/tp-link-deco-ethernet-backhaul/

Wi-Fi y redes mesh 4 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Unidad Deco con cable Ethernet conectado a una toma RJ45 de pared]

Conecta el cable únicamente a una toma de red RJ45 que forme parte de tu red doméstica, nunca a una toma eléctrica.

Si la Wi-Fi funciona abajo pero se arrastra arriba, abre el mapa de red de la aplicación Deco, toque la unidad de arriba y comprueba si se conecta mediante Ethernet o Wi-Fi. Si ya has conectado un cable pero la aplicación todavía muestra Wi-Fi, prueba la ruta con cable antes de cambiar la configuración o restablecer cualquier cosa.

## Comprueba el Deco arriba en la aplicación

Abre la aplicación Deco y seleccione tu red. Abre su mapa de red, luego toque la unidad de satélite arriba, no el principal Deco. Busque la conexión con el resto de la malla. La etiqueta y el diseño exactos pueden variar con su modelo y versión de aplicación.

[Imagen: Comprueba el Deco arriba en la aplicación]

Comprueba el Deco arriba en la aplicación

Este enlace entre las unidades de malla se llama **backhaul**. Su teléfono se puede conectar al arriba Deco sobre Wi-Fi mientras que el arriba Deco sí se conecta de nuevo a través de Ethernet. El icono Wi-Fi en tu teléfono no le dice cómo funciona ese segundo enlace. Si las conexiones también caen, comprueba qué unidad Deco está fallando. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-keeps-disconnecting/)

| Lo que muestra la aplicación Deco | Qué hacer a continuación |
| --- | --- |
| Ethernet | Prueba cerca del nodo de arriba y compara con el mismo dispositivo cerca del Deco principal. |
| Wi-Fi y no hay cable | Mueva el satélite más cerca de un Deco que funciona y vuelva a probar. Un aterrizaje arriba puede obtener una mejor señal que la esquina de un dormitorio. |
| Wi-Fi aunque el cable está conectado | Comprueba a dónde conduce el cable, a continuación, pruebe un cable conocido-bueno directamente entre las unidades. |
| Sin conexión o una luz roja | Utilice las comprobaciones Deco de luz roja primero. Esta prueba necesita el nodo de arriba para estar en línea. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-red-light/) |

## Si está cableado pero todavía muestra Wi-Fi

Primero comprueba cómo está configurado el sistema. En la aplicación Deco, vaya a Más → Modo de operación avanzado → y note el modo actual. No necesita cambiar los modos para esta prueba. La guía de modo de operación de TP-Link muestra una pantalla de ejemplo. [\[1\]](https://www.tp-link.com/us/support/faq/1842/)

| Modo actual | A donde debería llevar el cable de arriba |
| --- | --- |
| Modo router | A un puerto LAN en el Deco principal, o a un interruptor conectado a ese puerto LAN. No conectar el satélite al router ISP o cambiar delante del Deco principal. |
| Modo Punto de acceso | A otro Deco o a la LAN del router principal. El Deco principal todavía necesita una conexión por cable a la red existente. |

Si el cableado se ve bien, lleve temporalmente la unidad de arriba cerca del Deco principal y conecta los dos con un cable **Ethernet** corto, conocido y bueno. Mantenga el cable de Internet del Deco principal en su lugar. Reabrir el mapa de red y confirmar si el satélite muestra Ethernet ahora. Para las unidades ya añadidas a la malla, el enlace cableado aparece automáticamente. La guía de backhaul de TP-Link cubre esta comprobación. [\[1\]](https://www.tp-link.com/us/support/faq/1794/)

[Imagen: Mantenga el cable de Internet de la unidad principal conectado y enlace los dos nodos directamente para esta prueba.]

Mantenga el cable de Internet de la unidad principal conectado y enlace los dos nodos directamente para esta prueba.

Si Ethernet aparece en el cable corto, vuelva a conectar una parte de la ruta original a la vez: la ejecución de la pared, luego el interruptor, según corresponda. Comprueba la aplicación después de cada cambio. Si el cable corto todavía muestra Wi-Fi, pruebe otro puerto LAN disponible. Un puerto asignado a IPTV no puede ser utilizado para el backhaul Deco. Comprueba su modelo exacto y revisión de hardware antes de cambiar una configuración.

Si el satélite se mantiene en Ethernet con el cable corto pero vuelve a Wi-Fi sólo cuando el interruptor está de vuelta en la ruta, pruebe un puerto de interruptor diferente o un interruptor conocido compatible. TP-Link señala que algunos interruptores bloquean el puerto durante el cambio de lugar debido a la detección de bucles, o no pasan las necesidades de tráfico Deco para backhaul. Comprueba la guía del proveedor de interruptores antes de cambiar las protecciones.

## Si ya muestra Ethernet pero arriba sigue siendo lento

Ejecute la misma prueba de velocidad en el mismo dispositivo junto al Deco principal y junto a la unidad de arriba. Utilice el mismo servidor de prueba si puede. Para una comparación completa, siga la guía de velocidad Deco de tres pruebas. Si la aplicación muestra a qué nodo está conectado el dispositivo de prueba, verifica que haya cambiado arriba antes de comparar los resultados. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-slow-speed/)

Si arriba Wi-Fi es todavía más lento y usted tiene un portátil con Ethernet más un puerto libre en el satélite, ejecutar una prueba más por cable. Apagar el Wi-Fi del portátil brevemente para confirmar que está utilizando el cable. Si la prueba por cable es más rápida, concéntrate en el enlace inalámbrico a tu dispositivo. Si la prueba por cables también es lenta, compara el resultado por cable en el Deco principal antes de culpar a la cobertura de arriba.

Comprueba las velocidades de puerto en ambos modelos Deco y cualquier cambio entre ellos. Diferentes modelos Deco pueden compartir una malla, pero una unidad con puertos Ethernet de 100 Mbps, como un Deco E4, todavía puede limitar la ruta con cable. Si el enlace de su portátil o prueba de velocidad está consistentemente cerca de ese techo, utilice las comprobaciones de velocidad de enlace Ethernet para reducirlo. [\[1\]](https://routeriphub.com/es/howto/ethernet-stuck-at-100-mbps/)

## Preguntas frecuentes

### ¿Todos mis Decos necesitan Ethernet?

No. Una unidad de arriba con cable puede compartir una malla con unidades sin cable. Comprueba cada satélite por separado en la aplicación.

### ¿Apaga el backhaul Ethernet el Wi-Fi de arriba?

No. Cambia la conexión entre las unidades Deco. Los teléfonos y otros dispositivos inalámbricos pueden unirse al arriba Deco a través de Wi-Fi.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes TP-Link Deco support documentation

Actualizado 21 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

[Consultar todas las soluciones de TP-Link Deco por síntoma (en inglés)](https://routeriphub.com/howto/tp-link-deco-troubleshooting/)

### Índice de contenidos

- [Comprueba el Deco arriba en la aplicación](https://routeriphub.com/es/howto/tp-link-deco-ethernet-backhaul/#check-the-upstairs-deco-in-the-app)
- [Si está cableado pero todavía muestra Wi-Fi](https://routeriphub.com/es/howto/tp-link-deco-ethernet-backhaul/#if-its-wired-but-still-shows-wi-fi)
- [Si ya muestra Ethernet pero arriba sigue siendo lento](https://routeriphub.com/es/howto/tp-link-deco-ethernet-backhaul/#if-it-already-shows-ethernet-but-upstairs-is-still-slow)
- [Preguntas frecuentes](https://routeriphub.com/es/howto/tp-link-deco-ethernet-backhaul/#frequently-asked-questions)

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

- [Wi-Fi Slow in One Room →](https://routeriphub.com/es/howto/wifi-slow-in-one-room/)
- [Ethernet Link Speed →](https://routeriphub.com/es/howto/ethernet-stuck-at-100-mbps/)
- [Beryl AX Hotel Wi-Fi Login →](https://routeriphub.com/es/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/)
