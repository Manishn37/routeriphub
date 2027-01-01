# Cómo saber si tu proveedor de internet usa CGNAT

Canonical HTML: https://routeriphub.com/es/howto/saber-si-tu-isp-usa-cgnat/

Solución de problemas 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Compara la dirección IPv4 WAN en el router más cercano a tu proveedor de internet con la dirección IPv4 pública que ve un sitio web. Si la dirección WAN se encuentra entre `100.64.0.0` y `100.127.255.255` y la dirección pública es diferente, es probable que se trate de NAT de grado de operador (CGNAT). Pídele a tu proveedor que lo confirme para tu línea.

[Imagen: Portátil mostrando la dirección IPv4 WAN 100.72.8.14 junto a un router]

Busca la dirección IPv4 WAN activa en el router más cercano a tu proveedor; las etiquetas de la interfaz varían.

## Encuentra las dos direcciones que importan

La traducción de direcciones de red de grado de operador, o CGNAT, permite que un proveedor de internet comparta una sola dirección IPv4 pública entre varios clientes. Puedes navegar y ver contenido en streaming con normalidad, pero las conexiones entrantes a un servidor doméstico pueden fallar incluso con una regla de redirección de puertos correcta.

1. Usa un dispositivo conectado a tu red doméstica. Para esta comparación, evita los datos móviles, una VPN o cualquier retransmisión del navegador que cambie la dirección que ven los sitios web. Usa otro dispositivo personal si una VPN de trabajo debe permanecer activa.
2. [Abre la configuración de tu router](https://routeriphub.com/es/howto/access-my-router-settings-page/) y busca **Internet**, **WAN** o **Estado de la conexión** (Connection Status). Anota en privado la dirección IPv4 WAN activa.
3. Si tu router se conecta a una puerta de enlace del proveedor que también enruta tráfico, abre la página de estado de esa puerta de enlace. Usa su dirección orientada a internet para la comparación. Un [segundo router en modo punto de acceso](https://routeriphub.com/es/howto/two-routers-access-point-mode/) normalmente no tiene una conexión a internet separada que comprobar.
4. Desde la misma conexión, busca “cuál es mi dirección IPv4” y abre una herramienta de consulta IPv4. Si el router tiene varias conexiones WAN, confirma que la consulta usa la misma WAN activa que estás revisando. Compara ambas direcciones de inmediato. Un resultado IPv6 con dos puntos no responderá a esta pregunta.

| Lectura | ¿Usarla para esta comparación? |
| --- | --- |
| IP del teléfono o puerta de enlace predeterminada | No. Estas describen tu conexión doméstica. |
| IPv4 de Internet de la puerta de enlace del proveedor | Sí, cuando es el router más externo. |
| Resultado IPv4 de un sitio externo | Sí. Esta es la dirección que recibe el sitio. |

[Imagen: Portátil mostrando una consulta de IPv4 pública oculta junto a una libreta en blanco]

Compara tus propias lecturas completas de IPv4 en privado; la dirección pública que se muestra aquí está oculta.

## ¿Qué te dice tu dirección WAN?

| Resultado de IPv4 WAN | Qué comprobar |
| --- | --- |
| De `100.64.0.0` a `100.127.255.255` | Es un espacio de direcciones compartido según RFC 6598. Un resultado externo diferente sugiere fuertemente una traducción aguas arriba. |
| `10.x.x.x`, de `172.16.x.x` a `172.31.x.x` o `192.168.x.x` | Comprueba primero si hay otro router en casa. Los proveedores también pueden usar rangos privados. |
| Una IPv4 pública que coincide con la consulta | Es poco probable que haya CGNAT convencional en esa ruta. Revisa la aplicación y el firewall. |
| No aparece ninguna IPv4 WAN | Pregunta si el proveedor entrega IPv4 sobre IPv6 u oculta los detalles de la WAN. |

Solo una parte del rango que empieza por 100 está reservada para uso compartido. Por ejemplo, `100.128.0.1` queda fuera de ese bloque. Una dirección pública que cambia tampoco dice mucho sobre CGNAT por sí sola.

[Imagen: Puerta de enlace doméstica del proveedor y router en malla personal separados conectados por Ethernet]

Si ambos equipos enrutan, compara la dirección orientada al proveedor en lugar de asumir que la WAN de la red en malla demuestra CGNAT.

## Dos hogares, dos respuestas diferentes

| Lo que encuentras | Explicación probable |
| --- | --- |
| Tu router en malla recibe `192.168.1.20`. La puerta de enlace del proveedor tiene una IPv4 pública que coincide con la consulta. | Comprueba si tienes dos routers haciendo NAT en casa. |
| La propia puerta de enlace del proveedor recibe `100.72.8.14`. La consulta muestra una dirección pública diferente. | Pregunta al proveedor sobre CGNAT antes de cambiar la configuración del router doméstico. |

Un hogar puede tener tanto doble NAT local como CGNAT del proveedor. Eliminar la capa NAT adicional en casa no elimina la capa del proveedor. Si ambos equipos de enrutamiento propios realizan NAT, [elige qué router debe mantener el enrutamiento](https://routeriphub.com/es/howto/solucionar-doble-nat/).

Starlink documenta CGNAT como su configuración IPv4 predeterminada. Revisa la política de tu plan real antes de asumir que un router diferente cambiaría el resultado.

### ¿Qué debo preguntarle a mi ISP?

“¿Mi conexión usa IPv4 compartida o CGNAT? ¿Puedo obtener una dirección IPv4 pública que acepte conexiones entrantes? ¿Tiene algún costo mensual y hay puertos entrantes filtrados?”

Una IPv4 pública dinámica puede ser suficiente si tu servicio puede rastrear los cambios de dirección. Pregunta por direccionamiento estático solo si necesitas que el número permanezca fijo.

### ¿La redirección de puertos solucionará esto?

Una [regla de redirección de puertos en tu router](https://routeriphub.com/es/howto/port-forwarding-gaming-servers/) no puede crear una regla equivalente en el equipo del proveedor. Para [problemas de PS5 Remote Play fuera de casa](https://routeriphub.com/es/howto/ps5-remote-play-works-home-not-away/), prueba la aplicación también desde otra red. Una sesión fallida por sí sola no puede identificar CGNAT.

## Fuentes

[Registro de direcciones IPv4 de IANA](https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xhtml) · [Espacio de direcciones compartido RFC 6598](https://www.rfc-editor.org/rfc/rfc6598.html) · [Guía de CGNAT de TP-Link](https://www.tp-link.com/us/blog/3007/what-is-cgnat-how-to-fix-site-to-site-vpn-behind-it/) · [Políticas de IP de Starlink](https://starlink.com/ws/support/article/1192f3ef-2a17-31d9-261a-a59d215629f4)

No se afirman resultados de pruebas prácticas de hardware.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes IANA, RFC 6598, TP-Link y Starlink

Actualizado 1 ene 2027

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [Encuentra las dos direcciones que importan](https://routeriphub.com/es/howto/saber-si-tu-isp-usa-cgnat/#find-the-two-addresses-that-matter)
- [¿Qué te dice tu dirección WAN?](https://routeriphub.com/es/howto/saber-si-tu-isp-usa-cgnat/#what-does-your-wan-address-tell-you)
- [Dos hogares, dos respuestas diferentes](https://routeriphub.com/es/howto/saber-si-tu-isp-usa-cgnat/#two-homes-two-different-answers)
- [Fuentes](https://routeriphub.com/es/howto/saber-si-tu-isp-usa-cgnat/#sources)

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
- [Cómo usar un segundo router como punto de acceso →](https://routeriphub.com/es/howto/two-routers-access-point-mode/)
- [Cómo solucionar el doble NAT sin reemplazar tu router →](https://routeriphub.com/es/howto/solucionar-doble-nat/)
