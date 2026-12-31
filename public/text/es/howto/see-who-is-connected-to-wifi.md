# Cómo ver quién está conectado a tu Wi-Fi

Canonical HTML: https://routeriphub.com/es/howto/see-who-is-connected-to-wifi/

Wi-Fi y redes mesh 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Abre la aplicación o la configuración local del router y busque dispositivos conectados, clientes o dispositivos adjuntos. Elija la vista en línea y el filtro para Wi-Fi si está disponible. La lista muestra dispositivos, no personas individuales. Compare los detalles de conexión con el teléfono, laptop o el aparato que tiene delante para identificar una entrada.

[Imagen: La lista de dispositivos puede contener equipos inalámbricos y por cable.]

La lista de dispositivos puede contener equipos inalámbricos y por cable.

## Abrir la lista de dispositivos en vivo

1. Conéctate a tu red principal y encuentra la dirección de tu router. Si tu puerta de enlace es [192.168.1.1](https://routeriphub.com/es/ip/192-168-1-1/), introdúcela en la barra de direcciones del navegador. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/)
2. Confirme que reconoce el router y inicie sesión. Detengase antes de introducir su contraseña si la página no está familiarizada o no se puede verificar una advertencia del navegador. Si un sistema de malla proporciona su Wi-Fi, abre su aplicación también.
3. Busque la lista de dispositivos. En muchos routers NETGEAR, abre BASIC → Dispositivos adjuntos (ver las instrucciones de lista de dispositivos de NETGEAR). En algunos modelos la lista se llama Administrador de dispositivos. [\[1\]](https://kb.netgear.com/000060614/How-do-I-find-the-IP-address-of-a-device-connected-to-my-router)
4. Refresque la lista y comprueba el tipo de conexión. Cuente entradas inalámbricas activas si desea saber cuántos dispositivos están usando Wi-Fi en este momento.

Si utilizas Google Nest Wi-Fi, ve a Inicio → Wi-Fi → Dispositivos en Google Home. Guía de la lista de dispositivos de Google dice que su lista puede incluir dispositivos que utilizan la red en los últimos 30 días, por lo que comprobar el estado de conexión de cada dispositivo en lugar de contar cada entrada. [\[1\]](https://support.google.com/googlehome/answer/6263633/see-wifi-points-and-connected-devices)

| Lista o filtro | Lo que puede decirte |
| --- | --- |
| Dispositivos en línea o activos | ¿Qué dispositivos el router ve actualmente, a veces después de un breve retraso |
| Alquileres de DHCP | ¿Qué dispositivos recibieron direcciones locales, incluyendo algunos que pueden haber dejado |
| Dispositivos guardados o sin conexión | ¿Qué dispositivos recuerda el sistema |
| Dispositivos de cableado | Equipo conectado por Ethernet, incluyendo una unidad de malla o interruptor |

## Coincide con una entrada en el teléfono

Comience con un dispositivo que reconoce. Si un dispositivo inteligente Deco nunca se une, comprueba su configuración de 2,4 GHz. Es más fácil identificar un nombre desconocido una vez que sepa cómo tu router muestra su propio teléfono. [\[1\]](https://routeriphub.com/es/howto/connect-2-4-ghz-smart-devices-tp-link-deco/)

En un iPhone, abre Configuración → Wi-Fi y toque el icono de información junto a tu red actual. Busque la dirección IP y la dirección Wi-Fi que se muestran allí. En Android, abre Configuración &gt; Red e Internet → Internet y la configuración de la red conectada. Busque su dirección IP o MAC, incluyendo la dirección MAC aleatoria cuando se muestra. Las etiquetas varían según el fabricante.

| Campo de ejemplo | Teléfono | Entrada del router |
| --- | --- | --- |
| Nombre | Teléfono de Sam | Desconocido |
| IP actual | `192.168.1.36` | `192.168.1.36` |
| Dirección Wi-Fi | Finales en `A2:74` | Finales en `A2:74` |

La muestra oculta la mayor parte de la dirección de hardware. Compare el valor completo en sus propias pantallas. Una dirección IP y Wi-Fi que coincidan con la actual le dan una mejor identificación que la palabra “Desconocido.” Para entradas desconocidas y registros de dispositivos antiguos, vea por qué un router muestra dispositivos conectados desconocidos. [\[1\]](https://routeriphub.com/es/howto/unknown-devices-on-router/)

[Imagen: Compare la dirección específica de la red con la entrada correspondiente del router. Los valores mostrados son direcciones de muestra.]

Compare la dirección específica de la red con la entrada correspondiente del router. Los valores mostrados son direcciones de muestra.

### ¿Por qué la dirección Wi-Fi es diferente de la de About?

Los dispositivos Apple pueden utilizar una dirección Wi-Fi privada para cada red, y los teléfonos Android recientes pueden utilizar una dirección aleatoria. Compare la dirección específica de la red mientras está conectada. Puede dejar la configuración de privacidad habilitada. Si esa dirección cambia, el router puede mostrar una nueva entrada mientras conserva la anterior en su historial. [\[1\]](https://support.apple.com/en-us/102509)

## ¿Por qué el conde se ve mal?

| Lo que notes | Qué comprobar |
| --- | --- |
| El portal del proveedor sólo enumera un router | Un segundo router puede estar administrando los dispositivos domésticos. Abre su lista de clientes. |
| Un dispositivo aparece dos veces | Compare el estado en línea, las marcas de tiempo y si utiliza tanto Ethernet como Wi-Fi. |
| Falta el teléfono de un visitante | Consulta la red Wi-Fi de invitados y su lista de dispositivos. [\[1\]](https://routeriphub.com/es/howto/guest-wifi-network-setup/) |

Para una confirmación simple, apaga el Wi-Fi en tu propio teléfono mientras observas la lista desde un segundo dispositivo. Refresca, espera un par de minutos si el estado no ha actualizado, reconecta y comprueba qué entrada devuelve. Deje en línea el equipo médico, de seguridad y otros equipos esenciales durante esta prueba.

[Imagen: Comprueba los aparatos conectados alrededor de su casa antes de asumir que una entrada desconocida es un intruso.]

Comprueba los aparatos conectados alrededor de su casa antes de asumir que una entrada desconocida es un intruso.

## ¿Qué pasa si todavía no puedo identificar un dispositivo?

Revisa televisores domésticos, altavoces, cámaras e impresoras. Un producto puede mostrar el nombre de su fabricante de chips de red. Si tu aplicación permite apodos, etiqueta las entradas que confirmes por habitación.

Si alguien tiene acceso sin permiso, planifique un cambio de contraseña Wi-Fi cuando pueda reconectar dispositivos de confianza. Mantenga la contraseña de administrador separada. Después, comprueba la lista activa de nuevo antes de sacar conclusiones de las antiguas entradas guardadas. Para detener un dispositivo conocido o negar su acceso a la red, vea cómo bloquear un dispositivo. [\[1\]](https://routeriphub.com/es/howto/change-wifi-password/) [\[2\]](https://routeriphub.com/es/howto/block-device-from-wifi/)

Las rutas de menú y el comportamiento de la dirección se basan en la documentación de NETGEAR, Google y Apple. Las direcciones coincidentes que se muestran arriba son un ejemplo trabajado, no una prueba de dispositivo.

No se reclaman resultados de pruebas de hardware.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes NETGEAR, Google, Android and Apple support documentation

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

- [Abrir la lista de dispositivos en vivo](https://routeriphub.com/es/howto/see-who-is-connected-to-wifi/#open-the-live-device-list)
- [Coincide con una entrada en el teléfono](https://routeriphub.com/es/howto/see-who-is-connected-to-wifi/#match-one-entry-to-your-phone)
- [¿Por qué el conde se ve mal?](https://routeriphub.com/es/howto/see-who-is-connected-to-wifi/#why-the-count-looks-wrong)
- [¿Qué pasa si todavía no puedo identificar un dispositivo?](https://routeriphub.com/es/howto/see-who-is-connected-to-wifi/#what-if-i-still-cant-identify-a-device)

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

- [Cómo acceder a TP-Link Deco sin la aplicación →](https://routeriphub.com/es/howto/access-tp-link-deco-without-app/)
- [Cómo acceder a la configuración del router sin Internet →](https://routeriphub.com/es/howto/access-router-settings-without-internet/)
- [Cómo encontrar la IP del repetidor después de configurarlo →](https://routeriphub.com/es/howto/find-extender-ip-after-setup/)
