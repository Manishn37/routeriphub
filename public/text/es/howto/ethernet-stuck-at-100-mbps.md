# Qué hacer si la conexión Ethernet no supera los 100 Mbps

Canonical HTML: https://routeriphub.com/es/howto/ethernet-stuck-at-100-mbps/

Wi-Fi y redes mesh 4 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Qué hacer si la conexión Ethernet no supera los 100 Mbps]

Si tu computadora sigue probando alrededor de 95 Mbps en un plan de 500 Mbps, comprueba su velocidad de enlace Ethernet antes de llamar a su proveedor de Internet. Una lectura de 100 Mbps apunta a un límite en esa conexión cableada local. Una lectura de 1 Gbps descarta ese enlace en particular, así que revisa el resto de la ruta siguiente.

## Primero, asegúrate de que la prueba está usando Ethernet

Conecta el ordenador a un puerto LAN en el router principal. Un cable Cat 5e o Cat 6 es útil aquí porque puede dejar fuera temporalmente cualquier conector de pared, adaptador de línea eléctrica o interruptor. Deje el cable de Internet del router conectado. Apagar Wi-Fi en el ordenador para esta prueba y comprobar que todavía puede llegar a Internet. Si no puede, fijar la conexión por cable antes de comparar las velocidades de descarga.

Utilice el mismo servidor de prueba de velocidad para ambas ejecuciones si tiene una opción, y pausa las descargas grandes que controla. Restaurar Wi-Fi cuando haya terminado.

## Encuentre la velocidad de enlace en Windows 11

Abrir Configuración → Red e Internet → **Ethernet**. En las nuevas versiones de Windows 11, busque la velocidad de enlace (recibir/transmitir) en los detalles de Ethernet. Si no lo puede encontrar allí, pulse **Windows + R**, introduzca `ncpa.cpl`, pulse Enter y haga doble clic en el adaptador Ethernet conectado. Busque Velocidad en la ventana de estado. Si ve varios adaptadores Ethernet, desconecta y vuelva a conectar el cable de prueba para identificar el activo.

[Imagen: Pantalla de ejemplo: la velocidad de enlace es de 100 Mbps en cada dirección.]

Pantalla de ejemplo: la velocidad de enlace es de 100 Mbps en cada dirección.

Un número como **100 Mbps** o **1.0 Gbps** le dice lo que el equipo negoció con el dispositivo en el otro extremo del cable. No es la velocidad que compró de su proveedor de Internet. La prueba de velocidad es generalmente por debajo de la tasa de enlace porque alguna capacidad va a llevar el tráfico en sí. Es por eso que un resultado alrededor de 95 Mbps es una pista útil, no prueba por sí solo.

| Velocidad y resultado del enlace | Qué comprobar a continuación |
| --- | --- |
| 100 Mbps, con pruebas alrededor de 95 Mbps | Reemplace el cable y luego pruebe otro puerto LAN con capacidad de gigabit. Comprueba la velocidad de enlace después de cada cambio. |
| 1 Gbps o más, pero las pruebas todavía cerca de 95 Mbps | El enlace cableado del ordenador no está limitado a 100 Mbps. Comprueba el enlace orientado a Internet del router y cualquier equipo entre el router y el proveedor. |
| La conexión directa es rápida, pero su ruta habitual es lenta | Reconectar el conector de pared, el interruptor o el adaptador uno a la vez. El primer cambio que devuelve el resultado lento estrecha la búsqueda. |

## Comprueba la velocidad de enlace en macOS o Linux

- **macOS:** Con Wi-Fi apagado para la prueba, ejecute route -n obtener predeterminado en Terminal. Tenga en cuenta el valor de la interfaz:, luego ejecute `ifconfig en0`, reemplazando en0 con ese valor. En una interfaz con cable activo, la línea `media:` puede mostrar `100baseTX` (100 Mbps) o `1000baseT` (1 Gbps).
- **Linux:** Con Wi-Fi apagado, ejecute `ip route show default` y note la interfaz después de `dev`. Si es su interfaz física Ethernet, ejecute `ethtool enp3s0`, reemplazando enp3s 0 con esa interfaz. Busque Velocidad: 100Mb/s o Velocidad: 1000Mb/s. Es posible que necesite instalar primero ethtool.

El valor de puerta de enlace identifica el router, no la velocidad de enlace. Si la ruta predeterminada apunta a una interfaz VPN o virtual, identifique el adaptador con cable físico en su lugar. Si el adaptador no informa de una tasa, comprueba el estado del puerto en el dispositivo en el otro extremo del cable, si tiene esa opción.

## Cambiar una cosa a la vez

1. Pruebe un cable que usted sabe que ha alcanzado velocidades de gigabit antes. Mantenga el mismo puerto del router. Si la lectura sube a **1.0 Gbps**, repita la prueba de velocidad. El cable original o tu conexión fue una causa probable. Echa un vistazo a ambos enchufes y el gato de pared si hay uno. Un enchufe suelto o contacto dañado puede evitar que un enlace gigabit se presente. Si funciona con un cable corto directamente al router pero cae a 100 Mbps en el gato de pared, concéntrese en el gato o el cable que atraviesa la pared.
2. Pruebe otro puerto LAN. Comprueba las especificaciones para el puerto del router y el adaptador Ethernet o USB del ordenador. Algunos equipos soportan sólo 100 Mbps. Un cable nuevo no puede convertir un puerto de 100 Mbps en un gigabit uno. Deje **Speed & Duplex** en la negociación automática si su adaptador expone esa configuración. Los dos puertos necesitan acordar una tarifa. Forzar gigabit no arreglará un cable dañado o un puerto limitado a 100 Mbps, y puede dejarlo sin un enlace.
3. Si el ordenador muestra 1 Gbps pero la prueba sigue siendo lenta, comprueba aguas arriba. Si tu router muestra la velocidad de WAN negociada, comprueba que es más rápido que 100 Mbps. Un enlace gigabit desde el ordenador al router no prueba que el router tenga un enlace gigabit a tu módem o caja de fibra.

[Imagen: Cambiar una cosa a la vez]

Cambiar una cosa a la vez

## Cuándo contactar a su proveedor de Internet

Si los enlaces relevantes del ordenador y del router son más rápidos que 100 Mbps, ejecute una segunda prueba por cable en un momento diferente o en otro dispositivo si está disponible. Dígale al proveedor su velocidad de plan, los resultados de la prueba de descarga, cuando se ha probado y si se cableó directamente al router principal. No se restablece de fábrica un router de trabajo sólo para diagnosticar un techo de velocidad.

Si las velocidades por cable son normales pero las velocidades inalámbricas son bajas, utilice las guías de solución de problemas Wi-Fi para aislar el lado inalámbrico. Si necesita encontrar la configuración de tu router primero, comience con el directorio IP del router. [\[1\]](https://routeriphub.com/es/howto/) [\[2\]](https://routeriphub.com/es/ip/)

Fuentes: Solución de problemas Ethernet de Microsoft y guía de TP-Link para puerto router y velocidades de enlace. [\[1\]](https://support.microsoft.com/en-au/windows/experience/connectivity-networking/fix-ethernet-connection-problems-in-windows) [\[2\]](https://www.tp-link.com/us/support/faq/2435/)

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes Microsoft Support and TP-Link documentation

Actualizado 21 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [Primero, asegúrate de que la prueba está usando Ethernet](https://routeriphub.com/es/howto/ethernet-stuck-at-100-mbps/#first-make-sure-the-test-is-using-ethernet)
- [Encuentre la velocidad de enlace en Windows 11](https://routeriphub.com/es/howto/ethernet-stuck-at-100-mbps/#find-the-link-speed-in-windows-11)
- [Comprueba la velocidad de enlace en macOS o Linux](https://routeriphub.com/es/howto/ethernet-stuck-at-100-mbps/#check-link-speed-on-macos-or-linux)
- [Cambiar una cosa a la vez](https://routeriphub.com/es/howto/ethernet-stuck-at-100-mbps/#change-one-thing-at-a-time)
- [Cuándo contactar a su proveedor de Internet](https://routeriphub.com/es/howto/ethernet-stuck-at-100-mbps/#when-to-contact-your-internet-provider)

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

- [Beryl AX Hotel Wi-Fi Login →](https://routeriphub.com/es/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/)
- [TP-Link Deco Red Light →](https://routeriphub.com/es/howto/tp-link-deco-red-light/)
- [Smart Plug 2.4 GHz Wi-Fi →](https://routeriphub.com/es/howto/smart-plug-wont-connect-2-4-ghz-wifi/)
