# ¿No funciona fritz.repeater? Cómo encontrar la IP del FRITZ!Repeater

Canonical HTML: https://routeriphub.com/es/howto/fritz-repeater-not-working/

Inicio de sesión y acceso 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Para un repetidor ya conectado, selecciónelo en el FRITZ!Box Mesh Overview. Con otro router, encuentre el repetidor en la lista de dispositivos conectados de ese router y utilice su IP actual.]

Para un repetidor ya conectado, selecciónelo en el FRITZ!Box Mesh Overview. Con otro router, encuentre el repetidor en la lista de dispositivos conectados de ese router y utilice su IP actual.

Si `fritz.repeater` no se abre después de la configuración, comience con la dirección que el repetidor utiliza ahora. En una malla FRITZ!Box, abre el repetidor de **Home Network → Mesh**. En otro router, encuentre el repetidor en la lista de dispositivos conectados y abre la IP que se muestra allí. Si los dispositivos conectados a través del repetidor todavía tienen Internet, el acceso directo puede ser la única cosa que está roto. No debe tener que restablecer el repetidor para obtener su configuración de nuevo.

## Comprueba tu conexión y la dirección del navegador

Únete a la red Wi-Fi principal o conéctate por Ethernet a la red doméstica. El Wi-Fi de huéspedes puede permitirte navegar por la web mientras bloqueas las páginas de configuración locales. En un teléfono, comprueba dos veces la red Wi-fi a la que te uniste. A continuación, escriba `http://fritz.repeater` en la barra de direcciones del navegador. Incluya http:// para que el navegador abre una dirección en lugar de iniciar una búsqueda. Utilice la dirección sólo en su propia red; un resultado de búsqueda pública pidiendo la contraseña de tu dispositivo no es el repetidor.

Si el nombre todavía no se carga, vaya directamente a la vista general de malla o asignado-IP comprobar a continuación. Si la página del dispositivo derecho se abre pero aparece en blanco o sólo en parte cargas, pruebe una ventana privada o un navegador diferente antes de limpiar los datos del navegador habitual. Consulte la guía de solución de problemas de la interfaz de FRITZ para más comprobaciones. [\[1\]](https://uk.fritz.com/service/knowledge-base/dok/FRITZ-Mesh-Set-4200/420_User-interface-of-FRITZ-Repeater-cannot-be-opened/)

## ¿Usando una caja FRITZ? Abre el repetidor desde Mesh Overview

1. Abre `http://fritz.box` o la IP local actual de FRITZ!Box. Si su configuración utiliza un dispositivo FRITZ! diferente como el Maestro de malla, comience con ese dispositivo.
2. Vaya a Home Network → Malla y encuentre su repetidor. Si tiene más de uno, comprueba la etiqueta del modelo y del dispositivo antes de elegir una entrada.
3. Seleccione el nombre del repetidor o enlace para abrir sus ajustes. Si está marcado sin conexión, comprueba la conexión primero en lugar de probar repetidamente el enlace.

Si la pantalla dice FRITZ!Box después de abrirlo, todavía estás en el router. Siga la entrada del repetidor de Mesh Overview para llegar al dispositivo correcto. Un router IP copiado de los detalles Wi-Fi de tu teléfono por lo general, le llevará al router, también. Es un punto de partida para encontrar el repetidor, no la propia dirección del repetidor. Vea los pasos oficiales de Mesh Overview. [\[1\]](https://fritz.com/en/apps/knowledge-base/FRITZ-Box-7583-VDSL/412_Opening-the-user-interface-of-FRITZ-Repeater/)

## ¿Usando otro router? Encuentre la IP asignada del repetidor

Abre la página de administración del router principal y busque Dispositivos conectados, Dispositivos adjuntos o Clientes DHCP. Encuentre el repetidor por nombre o coincida con el identificador del dispositivo en su etiqueta si el nombre no está claro. Introduzca la dirección IPv4 del repetidor en tu navegador con `http://` en el frente. Por ejemplo, si tu router lista el repetidor en `192.168.10.23`, ingrese `http://192.168.10.23`. Utilice la dirección en su propia lista de dispositivos, no el ejemplo.

[Imagen: ¿Usando otro router? Encuentre la IP asignada del repetidor]

¿Usando otro router? Encuentre la IP asignada del repetidor

Algunos routers no convierten los nombres de dispositivos en direcciones locales, por lo que `Fritz.repeater` puede fallar incluso mientras la IP se abre normalmente. Utilice la IP asignada en ese caso. Si guardaste un marcador antes de reemplazar el router o cambiar tu red, busca la IP actual de nuevo en lugar de asumir que el marcador sigue apuntando al repetidor. ¿Necesitas encontrar primero el router principal? Comience con cómo encontrar la dirección IP de tu router. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/)

## Utilice 192.168.178.2 sólo cuando su modelo y configuración coincidan

FRITZ enumera 192.168.178.2 como una dirección de establecimiento de fábrica para modelos documentados, incluidos el 1200 AX y el 2400. Si la suya es nueva o ya está en la configuración de fábrica, siga las instrucciones de configuración para ese modelo exacto, únase a tu red de configuración y pruebe la dirección de fábrica si está documentada. Una vez que esté emparejada, utilice la dirección mostrada por el router. No hay razón para restablecer una unidad de trabajo sólo para hacer la dirección de fábrica utilizable de nuevo. [\[1\]](https://fritz.com/en/apps/knowledge-base/fritz-wlan-repeater-n-g-int/412_Opening-the-user-interface-of-FRITZ-Repeater)

[Imagen: Utilice 192.168.178.2 sólo cuando su modelo y configuración coincidan]

Utilice 192.168.178.2 sólo cuando su modelo y configuración coincidan

## Si el repetidor está desconectado, primero arregle la conexión

Si ni Mesh Overview ni la lista de dispositivos del router muestran el repetidor como en línea, comprueba la energía y el enlace de vuelta al router. Para una configuración inalámbrica, pruebe un socket más cerca del router y comprueba el indicador de conexión utilizando el manual del modelo. Si está cableado, comprueba que el cable Ethernet está sentado en ambos extremos. A continuación, refresque la lista de dispositivos y pruebe su enlace IP o malla actualizada. Si el repetidor todavía no se conecta, utilice las instrucciones de configuración de FRITZ para su modelo y tipo de conexión. Un restablecimiento de fábrica borra la configuración, así que déjela hasta que esté listo para configurar el repetidor de nuevo.

## Errores comunes de configuración para evitar

- Abrir el router en su lugar: `fritz.box` abre el FRITZ!Box, no el repetidor. Elija el repetidor de Mesh Overview.
- Reutilizar un marcador antiguo: Un reemplazo de router o una asignación DHCP diferente puede hacer que la dirección guardada se arruine.
- Reiniciar cuando falla el acceso directo: Si la IP asignada todavía abre la configuración, mantenga la configuración actual. Para otros modelos, consulte el directorio de configuración del extensor Wi-Fi. [\[1\]](https://routeriphub.com/extenders/)

## FAQs

### ¿Por qué me envía a un motor de búsqueda el tecleo fritz.repeater?

Escriba la dirección completa http://fritz.repeater en la barra de direcciones del navegador mientras está conectado a tu red doméstica. Si todavía no se abre, pruebe la IP actual del repetidor.

### ¿Por qué mi Wi-Fi funciona si Fritz.repeater no se abre?

El repetidor puede seguir pasando tráfico cuando el nombre del acceso directo falla. Si su IP se abre directamente, no es necesario cambiar la configuración de Wi-Fi.

### ¿Por qué dejó de funcionar 192.168.178.2 después de emparejar mi repetidor?

Es una dirección de fábrica en ciertos modelos. Una vez emparejada, tu red puede asignar al repetidor una dirección diferente. Comprueba la vista general de malla o la lista de dispositivos.

### ¿Por qué la puerta de enlace predeterminada abre mi router en lugar de mi repetidor?

El gateway es normalmente el router de tu red. El repetidor tiene una dirección de gestión separada; búsquela en la interfaz del router.

### ¿Debo restablecer mi FRITZ!Repetir si no aparece en línea?

Comprueba la potencia y tu conexión inalámbrica o Ethernet primero. Siga las instrucciones de reconexión específicas del modelo. Reinicia sólo como último recurso, porque necesitará configurarlo de nuevo.

## En resumen

Utilice el FRITZ!Box Mesh Overview o la IP listada del repetidor después del emparejamiento. Mantenga la dirección de fábrica para dispositivos compatibles en la configuración de fábrica.

RouterIPHub · Based on official support documentation

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [Comprueba tu conexión y la dirección del navegador](https://routeriphub.com/es/howto/fritz-repeater-not-working/#check-your-connection-and-the-browser-address)
- [¿Usando una caja FRITZ? Abre el repetidor desde Mesh Overview](https://routeriphub.com/es/howto/fritz-repeater-not-working/#using-a-fritz-box-open-the-repeater-from-mesh-overview)
- [¿Usando otro router? Encuentre la IP asignada del repetidor](https://routeriphub.com/es/howto/fritz-repeater-not-working/#using-another-router-find-the-repeater-s-assigned-ip)
- [Utilice 192.168.178.2 sólo cuando su modelo y configuración coincidan](https://routeriphub.com/es/howto/fritz-repeater-not-working/#use-192-168-178-2-only-when-your-model-and-setup-match)
- [Si el repetidor está desconectado, primero arregle la conexión](https://routeriphub.com/es/howto/fritz-repeater-not-working/#if-the-repeater-is-offline-fix-the-connection-first)
- [Errores comunes de configuración para evitar](https://routeriphub.com/es/howto/fritz-repeater-not-working/#common-setup-mistakes-to-avoid)
- [FAQs](https://routeriphub.com/es/howto/fritz-repeater-not-working/#faqs)
- [En resumen](https://routeriphub.com/es/howto/fritz-repeater-not-working/#bottom-line)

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

- [Fix the TP-Link Modem Login →](https://routeriphub.com/es/howto/tplinkmodem-net-not-working/)
- [JioFi Hotspot Login →](https://routeriphub.com/es/howto/jiofi-local-html-login/)
- [ATTWiFiManager Login →](https://routeriphub.com/es/howto/attwifimanager-login/)
