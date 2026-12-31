# Cómo configurar el reenvío de puertos para juegos y servidores

Canonical HTML: https://routeriphub.com/es/howto/port-forwarding-gaming-servers/

Seguridad y DNS 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Por qué falla el envío de puertos incluso con reglas correctas]

Por qué falla el envío de puertos incluso con reglas correctas

Respuesta rápida: La mayoría de los juegos en línea no necesitan reenvío manual de puertos. Si usted está alojando un servidor de juegos en su propia red, primero asegúrate de que funciona localmente y que tu ISP admite conexiones IPv4 entrantes. Luego reenvía sólo el puerto y protocolo de los documentos del juego. Retire esa regla cuando deje de alojar.

Una regla de reenvío envía tráfico entrante en un puerto externo específico a una aplicación en un dispositivo. No concede permiso para unirse al juego por sí mismo. Mantenga el servidor actualizado, encienda los controles de acceso del juego o el listado de permisos cuando esté disponible, y no publique configuración de router, escritorio remoto, cámaras o páginas de gestión de almacenamiento sólo para llegar a ellos fuera de casa.

## Configuración paso a paso de reenvío de puerto

1. Primero prueba el servidor localmente. Inicie el servidor de juego y conéctese desde otro dispositivo en tu red doméstica. Si esto falla, comprueba la configuración del juego y su firewall de host antes de editar el router. Una regla de reenvío no puede iniciar un servidor parado.
2. Reserva la dirección LAN actual del servidor. Usa la reserva DHCP en el router que da direcciones. Elige el servidor real de la lista de clientes; sus interfaces cableadas e inalámbricas pueden tener diferentes direcciones. Reconéctalo y confirma la misma IP local que se asigna. No es necesario que establezca manualmente una IP estática en el servidor también.
3. Haga una regla estrecha en su propio router. Busque Port Forwarding o Servidores Virtuales en la ayuda de su modelo. La guía de TP-Link muestra cómo las etiquetas varían según el router. Utilice las instrucciones actuales del servidor del editor del juego para el puerto externo, el puerto de escucha del servidor y si necesita TCP o UDP. Utilice la dirección LAN reservada como destino. No seleccione una amplia gama o ambos protocolos a menos que el editor lo requiera. [\[1\]](https://www.tp-link.com/us/support/faq/1379/)
4. Comprueba el firewall del host y verifica con el juego. Mantenga el firewall activado. Si es necesario, permita el tráfico específico del servidor del juego como está documentado para ese host. Use un dispositivo que controle en una conexión separada para probar el juego en sí. Una prueba de la misma Wi-Fi usando tu dirección pública puede fallar incluso cuando la regla funciona, porque no todos los routers envían esa conexión de vuelta al interior.
5. Eliminar la regla cuando haya terminado. En tu router, deshabilitar o eliminar la regla y eliminar cualquier excepción de firewall de host temporal que ha añadido. Comprueba la lista del router para las reglas más antiguas que ya no utiliza.

## Por qué falla el envío de puertos incluso con reglas correctas

| Lo que ves | Lo que te dice |
| --- | --- |
| Ni siquiera un dispositivo en tu casa Wi-Fi puede unirse. | Comprueba que el servidor se está ejecutando y utilizando el puerto y protocolo esperados. |
| Los jugadores locales pueden unirse; el jugador externo no puede. | Comprueba la regla guardada y la dirección asignada al servidor. A continuación, ver si tu router está detrás de otra pasarela o el ISP utiliza IPv4 compartido. |
| Un cheque reporta un puerto TCP cerrado para un juego de solo UDP. | Es comprobar el protocolo equivocado. Utilice el juego o prueba documentada del servidor en lugar de confiar en un verificador de puerto genérico. |
| La unión con el domicilio público falla sólo desde el interior de la misma casa. | Prueba desde una conexión separada. El router puede no admitir el envío de conexiones entrantes de vuelta a la LAN. |

Doble NAT: Si un portal ISP se encuentra delante de tu router personal, tu router puede tener una dirección WAN privada, aunque el portal tiene una pública. Marque qué casilla realiza el enrutamiento antes de añadir una segunda regla. Si sólo utiliza el segundo router para Wi-Fi, el modo de punto de acceso puede evitar el doble NAT. Si desea que su propio router a cargo, comprueba el puente soportado del proveedor o opciones de paso y no cambie la puerta de enlace del proveedor sin las instrucciones adecuadas. [\[1\]](https://routeriphub.com/es/howto/fiber-ont-bridge-mode-setup/)

IPv4 compartido: Una dirección WAN en `100.64.0.0/10` es una pista de que tu ISP puede utilizar NAT de grado de operador. Bajo CGNAT, reenvío en tu router por sí solo no puede hacer un trabajo de conexión IPv4 entrante no solicitado. Pregunte al proveedor qué planes admiten las conexiones entrantes, o utilice el servidor o relé alojado del juego. No intenta resolver el problema abriendo más puertos o deshabilitando el cortafuegos.

### Referencias para las preguntas frecuentes

- [Ayuda de Internet en el hogar de T-Mobile](https://www.t-mobile.com/support/home-internet/connect)
- [Documentos de Starlink compartidos IPv4 por defecto](https://starlink.com/support/article/1192f3ef-2a17-31d9-261a-a59d215629f4)

## FAQs

### ¿Debería asignar una IP estática antes de reenviar un puerto?

Utilice una dirección local estable para el servidor. Una reserva DHCP es generalmente la opción más simple en un router de casa: el router le da al servidor la misma dirección sin la configuración manual de red en el host. Después de reconectar el servidor, confirme que la dirección reservada coincide con la regla.

### ¿Por qué mi puerto reenviado no funciona en T-Mobile 5G o Starlink?

La ayuda de Internet en el hogar de T-Mobile dice que sus pasarelas no ofrecen controles de transferencia de puertos. Los documentos de Starlink comparten IPv4 por defecto y diferentes opciones dependiendo del equipo y el servicio. Consulte las instrucciones del proveedor para su línea antes de cambiar las reglas locales.

[Imagen: FAQs]

FAQs

## En resumen

Si no alojas un servidor, deja el reenvío solo a menos que el editor del juego diga que lo necesitas. Para su propio servidor, probar que funciona localmente, reservar su dirección, hacer la regla más pequeña las necesidades del juego y verificar con un cliente autorizado en una conexión separada. Si el ISP no admite la entrada IPv4, más reglas del router no lo arreglarán.

[Imagen: En resumen]

En resumen

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

FuentesTP-Link, T-Mobile and Starlink documentation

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

- [Configuración paso a paso de reenvío de puerto](https://routeriphub.com/es/howto/port-forwarding-gaming-servers/#step-by-step-port-forwarding-setup)
- [Por qué falla el envío de puertos incluso con reglas correctas](https://routeriphub.com/es/howto/port-forwarding-gaming-servers/#why-port-forwarding-fails-even-with-correct-rules)
- [FAQs](https://routeriphub.com/es/howto/port-forwarding-gaming-servers/#faqs)
- [En resumen](https://routeriphub.com/es/howto/port-forwarding-gaming-servers/#bottom-line)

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

- [Change Router DNS →](https://routeriphub.com/es/howto/change-router-dns/)
- [Guest Wi-Fi Setup →](https://routeriphub.com/es/howto/guest-wifi-network-setup/)
- [Flush DNS Cache →](https://routeriphub.com/es/howto/how-to-flush-dns-cache/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Ingeniero de soporte de redes • Más de 12 años

Basado en la documentación de fabricantes y proveedores.
