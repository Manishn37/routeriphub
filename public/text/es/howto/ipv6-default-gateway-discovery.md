# Cómo identificar la puerta de enlace predeterminada de IPv6

Canonical HTML: https://routeriphub.com/es/howto/ipv6-default-gateway-discovery/

Restablecimiento y modo puente 4 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Salida de ipconfig con una puerta de enlace IPv4]

Esta salida muestra una puerta de enlace IPv4 (192.168.1.1), no una IPv6. Busca por separado la dirección IPv6 del adaptador activo, normalmente fe80::…

Para encontrar su puerta de enlace IPv6 por defecto, busque la ruta predeterminada en el adaptador Wi-Fi o Ethernet que está utilizando. Su próximo salto a menudo comenzará con `fe80:`. Eso es normal. El siguiente salto te dice a dónde va el tráfico IPv6, pero no te dice qué dirección abrir para la configuración del router.

## Puntos destacados de la arquitectura de pasarela IPv6

La puerta de enlace y tu dispositivo pueden tener direcciones locales de enlace. Una dirección de `fe80::/10` es utilizable en el enlace local. Cuando usted ve una dirección local de enlace en la lista de direcciones de su adaptador, que pertenece a tu dispositivo. Para encontrar el router, mire el siguiente salto en la tabla de rutas. Puede ser `fe80::1` u otra dirección.

Cómo llega la ruta. En muchas redes, el router envía anuncios IPv6 Router desde su dirección local de enlace. Un router no cero le dice al dispositivo que puede considerar al remitente como un router predeterminado. Estos mensajes utilizan el multicast IPv6 o, en algunos casos, una respuesta unicast; no son transmisiones. IPv4 puede aprender su propia puerta de enlace a través de DHCP o utilizar ajustes manuales. Los dos valores predeterminados pueden coexistir: su puerta IPv4 podría ser [192.168.1.1](https://routeriphub.com/es/ip/192-168-1-1/) mientras que IPv6 utiliza un siguiente salto separado. Vea IPv6 Veighbor Discovery, sección 6.3.4. [\[1\]](https://www.rfc-editor.org/rfc/rfc4861.html#section-6.3.4)

Abrir la configuración del router es una tarea separada. Utilice la aplicación documentada del modelo, nombre de host o IP de gestión. Una dirección local de enlace pertenece a una interfaz particular, por lo que es posible que vea un sufijo como `%en0`. No asuma que un valor de la tabla de ruta es una URL del navegador de trabajo. El estándar de identificador de zona IPv6 no define cómo obtener uno en un navegador. [\[1\]](https://www.rfc-editor.org/rfc/rfc9844.html#section-5)

## Encuentre su puerta de enlace IPv6 predeterminada en Terminal

Ejecute el comando para tu computadora mientras está conectado a la red que desea comprobar. Estos comandos muestran rutas; no cambian ninguna configuración.

**Windows PowerShell**

```
Get-NetRoute -AddressFamily IPv6 -DestinationPrefix '::/0' |
    Format-Table InterfaceAlias, InterfaceIndex, NextHop
```

Encuentre la fila para el adaptador Wi-Fi o Ethernet que está utilizando realmente. A continuación, lea su **NextHop**. Si ve un adaptador VPN, así como Wi-Fi, que son diferentes rutas; no utilice la primera fila como prueba de que pertenece al router de casa.

**Terminal macOS**

```
netstat -rn -f inet6 | grep '^default'
```

Encuentre la fila predeterminada asociada con la interfaz de red activa y lea su columna **Gateway**. Una dirección como `fe80::1%en0` combina una dirección de siguiente salto y un identificador de interfaz local. El nombre de la interfaz es un ejemplo, no un valor fijo para cada Mac.

**Terminal Linux**

```
ip -6 route show default
```

Lea la dirección después de `via` y la interfaz después de `dev`, si se muestra. Si ve varias rutas, coincida con la interfaz de la Wi-Fi o cable que está resolviendo problemas en lugar de asumir que cualquier entrada pertenece a tu router.

| Lo que ves | Cómo leerlo |
| --- | --- |
| Un `fe80:` siguiente salto en el adaptador derecho | Normal para IPv6. No prueba que el Internet funciona o que el router acepta logins web allí. |
| Rutas predeterminadas en varios adaptadores | Comprueba qué adaptador está resolviendo problemas. Una VPN u otra conexión de red puede tener un valor predeterminado separado. |
| No hay valor predeterminado IPv6 en ese adaptador | No ha encontrado una ruta IPv6 predeterminada en ese enlace. IPv4 puede seguir funcionando; no deshabilite IPv6 basado en este resultado por sí solo. |

## FAQs

### ¿Por qué mi puerta de enlace por defecto IPv6 fe80::1 en lugar de 192.168.1.1?

Tu router puede tener un enlace-local IPv6 siguiente salto como fe80::1 y una dirección privada de gestión IPv4 como 192.168.1.1 al mismo tiempo. Ninguna de las direcciones es obligatoria para su modelo.

### ¿Puedo abrir mi página de inicio de sesión del router usando una dirección local de enlace IPv6?

No asuma que el próximo salto es una dirección de acceso. Utilice la aplicación, nombre de host o dirección de gestión de su fabricante de routers o documentos del proveedor. Si ve una página de inicio de sesión inesperada o un aviso de certificado, verifica que haya alcanzado el dispositivo correcto antes de introducir sus credenciales.

[Imagen: FAQs]

FAQs

## En resumen

Utilice la tabla de rutas para ver cómo tu dispositivo llega a otras redes IPv6. Si estás tratando de cambiar una configuración de Wi-Fi o abrir un tablero de instrumentos, sigue la guía de configuración del router y comprueba la dirección que tu dispositivo realmente reporta en lugar de adivinar a partir de un ejemplo. [\[1\]](https://routeriphub.com/es/howto/access-my-router-settings-page/) [\[2\]](https://routeriphub.com/es/howto/find-router-ip/)

[Imagen: En resumen]

En resumen

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes IETF IPv6 Neighbor Discovery and Zone Identifiers; Microsoft Get-NetRoute; Apple netstat and Linux iproute2 documentation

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

- [Puntos destacados de la arquitectura de pasarela IPv6](https://routeriphub.com/es/howto/ipv6-default-gateway-discovery/#ipv6-gateway-architecture-highlights)
- [Encuentre su puerta de enlace IPv6 predeterminada en Terminal](https://routeriphub.com/es/howto/ipv6-default-gateway-discovery/#find-your-ipv6-default-gateway-in-terminal)
- [FAQs](https://routeriphub.com/es/howto/ipv6-default-gateway-discovery/#faqs)
- [En resumen](https://routeriphub.com/es/howto/ipv6-default-gateway-discovery/#bottom-line)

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
- [Fiber ONT Bridging →](https://routeriphub.com/es/howto/fiber-ont-bridge-mode-setup/)
- [AT&T Gateway Router Ports →](https://routeriphub.com/es/howto/which-port-plug-router-att-gateway/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Ingeniero de soporte de redes • Más de 12 años

Commands and terminology checked against documentation; no physical hardware test is claimed.
