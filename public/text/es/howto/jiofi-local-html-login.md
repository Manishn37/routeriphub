# Cómo iniciar sesión en jiofi.local.html

Canonical HTML: https://routeriphub.com/es/howto/jiofi-local-html-login/

Inicio de sesión y acceso 4 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Cómo iniciar sesión en jiofi.local.html]

Respuesta rápida: Únete a la Wi-Fi de tu punto de acceso JioFi y escribe `http://jiofi.local.html` directamente en la barra de direcciones de tu navegador. Esto abre la configuración local del punto de acceso, no tu cuenta de MyJio. Si la página no se carga, primero comprueba que estás conectado al punto de acceso. A continuación, prueba la dirección del router que se muestra para esa conexión Wi-Fi. Un plan de datos agotado no detiene el inicio de sesión local.

Comprueba qué dispositivo tiene. Esta guía es para el punto de acceso JioFi de bolsillo, incluyendo el JMR1140 y M2S. Para una conexión doméstica, utilice MyJio para ajustes de wi-fi JioFiber o JioHome para ajustes de wi -fi JioAirFiber. [\[1\]](https://www.jio.com/help/faq/jiofiber/manage-jiofiber/device/how-to-change-jiofiber-router-wifissid-password-received-with-jiofiber-connection/) [\[2\]](https://www.jio.com/help/faq/jio-apps/jiohome/mynetwork/how-do-i-change-the-wi-fi-password/)

## Abrir la página de acceso de JioFi

1. Enciende el punto de acceso y espera a que aparezca su nombre de red Wi-Fi. Únete a esa red. En modelos compatibles con ajustes de fábrica, la guía de conexión de Jio muestra dónde encontrar la contraseña Wi-Fi inicial dentro de la cubierta de la batería. Si lo cambiaste, usa la contraseña actual en su lugar. Confirma que el teléfono muestra Conectado junto al nombre de la red del hotspot, incluso si también dice que no hay Internet. [\[1\]](https://www.jio.com/help/faq/devices/jiofi/how-do-i-use-my-jiofi-device/)
2. Escriba la dirección local completa con `http://`. Si ve los resultados de la búsqueda, vuelva a escribir la dirección completa, incluida http://, en la barra de direcciones. Detenga si el navegador aterriza en una página pública pidiendo detalles de su cuenta de Jio; la configuración local no necesita esa cuenta. Jio documenta este nombre de host local en su guía de inicio rápido JMR1140 y M2S guía de inicio rápido. [\[1\]](https://jep-asset.akamaized.net/jio/faqs/JioFi%20LED/jmr_1140_qsg-fifth.pdf#page=11) [\[2\]](https://jep-asset.akamaized.net/jio/faqs/JioFi%20LED/m2s_qsg-sixth.pdf#page=12)
3. Elija Iniciar sesión en la página de Hotspot. Utilice la contraseña de administración que ha establecido o las instrucciones para su modelo exacto si todavía tiene ajustes de fábrica. La contraseña que une el Wi-Fi del hotspot, la contraseña de administración para su configuración y el inicio de sesión de MyJio son independientes.

## Si la página JioFi no se abre

| Lo que ves | Dónde buscar primero |
| --- | --- |
| No aparece ninguna red JioFi en ninguno de los dos dispositivos cercanos. | Comprueba la energía y despertar el punto de acceso. El navegador no está involucrado todavía. |
| Wi-Fi está conectado, pero el nombre del host no se carga. | Manténgase en JioFi Wi-Fi y pruebe la dirección del router de los informes de tu dispositivo. |
| La página JioFi se abre, pero los sitios web no. | Comprobar la señal móvil, la activación SIM y el balance de datos. |
| La página muestra el inicio de sesión de JioFi esperado, pero rechaza su contraseña. | Utilice las instrucciones de recuperación de administración-login del modelo. No cambie la tecla Wi-Fi para arreglarlo. |

Falta el nombre Wi-Fi: Comprueba la batería y despierte el punto de acceso. En el M2S y JMR1140, Jio documenta una pulsación corta del botón de encendido para despertar una unidad de sueño. El M2S puede dejar de transmitir su nombre Wi-Fi mientras duerme. Actualizar la lista de la red después de despertarlo. Si un segundo dispositivo cercano también no puede ver la red, centrarse en el punto de acceso en lugar de cambiar el navegador del primer teléfono o la configuración DNS.

El navegador busca o tiempos fuera: Volver a abrir la configuración de Wi-Fi y confirmar que el teléfono no se ha cambiado a otra red guardada. Dar a la página una vez más probar en JioFi Wi-Fi, incluso si el teléfono dice que no hay Internet. Si el teléfono sigue cambiando a datos móviles, apague brevemente los datos móviles mientras se prueba y vuelva a encenderlos cuando esté listo.

El nombre del host sigue fallando: Utilice la guía de búsqueda de direcciones del **router** mientras está conectado a JioFi. En un iPhone, pulse el botón de información junto a la red Wi-Fi y lea el campo Router. En Windows, ejecute `ipconfig` y mire el Portal de acceso predeterminado para el adaptador Wi-Fi activo, no para Ethernet o una VPN. Si acaba de cambiar de otra red, comprueba el nombre Wi-Fi antes de confiar en la dirección. Si la dirección mostrada es `192.168.225.1`, escriba `http://192.168.225.1`. Si muestra una dirección IPv4 diferente, utilice esa. No cambie la IP de tu teléfono para que coincida con un ejemplo. Si la dirección abre la página de JioFi esperada pero el nombre del host sigue fallando, use la dirección para esta sesión. No hay necesidad de restablecer el punto de acceso o cambiar DNS sólo para obtener el acceso directo de nuevo. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/)

La página se abre pero los sitios web no lo hacen: Usted ha confirmado la conexión local. Ahora comprueba la señal móvil del punto de acceso, la activación SIM y los datos disponibles. Utilice la guía de indicadores de Jio para su modelo. Un restablecimiento no arreglará un plan agotado o una recepción móvil deficiente. Si otro dispositivo conectado puede navegar, en su lugar, concéntrese en el primer dispositivo. [\[1\]](https://www.jio.com/help/faq/devices/jiofi/what-does-jiofi-led-indicators-signify-details-about-battery-signal-strength-wi-fi-status/)

## Cambiar la contraseña Wi-Fi sin un restablecimiento

En la interfaz web, busque la configuración inalámbrica y la clave de seguridad para tu red (SSID). Escriba la nueva llave en algún lugar seguro antes de guardarla. Si está cambiando la llave para un punto de acceso compartido de bolsillo, avise a cualquiera que la use primero. Guardar la clave puede desconectar el dispositivo que está utilizando para administrar el punto de acceso también. Eso se espera: seleccione tu red JioFi de nuevo e introduzca la nueva clave, a continuación, reabra la página de configuración para confirmar que está conectado. Si también cambiaste el nombre de la red, busca el nuevo nombre.

[Imagen: Cambiar la contraseña Wi-Fi sin un restablecimiento]

Cambiar la contraseña Wi-Fi sin un restablecimiento

## Errores comunes que hay que evitar

- Cambiar la contraseña de administrador cuando se pretendía cambiar Wi-Fi. Uno protege la página de configuración; los otros controles que los dispositivos pueden unirse. Comprueba la etiqueta junto al campo antes de guardar.
- Reiniciar cuando un dispositivo no se conecta. Primero probar otro dispositivo en el mismo punto de acceso. Si funciona, olvide la red JioFi en el dispositivo que falla y vuelva a conectarse con la clave actual. No limpie el punto de acceso sólo para borrar la contraseña guardada de un dispositivo.
- Intentar una dirección fija desde un tutorial antiguo. Utilice la puerta de enlace de los informes de dispositivos conectados. Si abre el panel de control de otro router o una página desconocida, pare antes de introducir credenciales.

[Imagen: Errores comunes que hay que evitar]

Errores comunes que hay que evitar

## FAQs

### ¿Puedo abrir jiofi.local.html sin datos?

Sí, la página de configuración se ejecuta en el punto de acceso. Todavía tiene que unirse a su Wi-Fi, pero cargar la página local no requiere una conexión a Internet móvil de trabajo.

### ¿Por qué se desconecta mi teléfono después de guardar una nueva contraseña Wi-Fi?

Todavía puede tener la vieja clave guardada. Seleccione el punto de acceso e introduzca la nueva clave. Si no se pide una, olvide primero esa red.

### ¿La contraseña dentro de la cubierta de la batería es mi contraseña de administrador?

La guía de conexión de Jio la utiliza para unirse a Wi-Fi en modelos compatibles. Siga la documentación exacta del modelo para el inicio de sesión de administración web separado.

### ¿Puedo usar 192.168.225.1 en lugar del nombre del host?

Úselo si coincide con la puerta de enlace que muestra el dispositivo conectado o la dirección documentada para su configuración exacta. No asuma que todos los puntos de acceso JioFi lo utilizan.

### ¿Qué pasa si he olvidado la contraseña de administración?

Pruebe la contraseña que ha configurado y comprueba las instrucciones de recuperación de su modelo. Un restablecimiento de fábrica es el último recurso. Limpia la configuración personalizada, por lo que comprueba que puede leer los detalles de Wi-Fi de fábrica y tener las instrucciones de configuración del modelo antes de restablecer. Planea volver a conectar tus dispositivos después.

## En resumen

Únete a tu wi-fi JioFi, escribe `http://jiofi.local.html`, y accede con la contraseña de administrador del hotspot. Si la dirección no se carga, comprueba tu dirección actual del router antes de volver a configurarla.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

FuentesJio device support and JioFi manuals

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

- [Abrir la página de acceso de JioFi](https://routeriphub.com/es/howto/jiofi-local-html-login/#open-the-jiofi-login-page)
- [Si la página JioFi no se abre](https://routeriphub.com/es/howto/jiofi-local-html-login/#if-the-jiofi-page-won-t-open)
- [Cambiar la contraseña Wi-Fi sin un restablecimiento](https://routeriphub.com/es/howto/jiofi-local-html-login/#change-the-wi-fi-password-without-a-reset)
- [Errores comunes que hay que evitar](https://routeriphub.com/es/howto/jiofi-local-html-login/#common-mistakes-to-avoid)
- [FAQs](https://routeriphub.com/es/howto/jiofi-local-html-login/#faqs)
- [En resumen](https://routeriphub.com/es/howto/jiofi-local-html-login/#bottom-line)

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

- [Fix fritz.repeater →](https://routeriphub.com/es/howto/fritz-repeater-not-working/)
- [Fix the TP-Link Modem Login →](https://routeriphub.com/es/howto/tplinkmodem-net-not-working/)
- [ATTWiFiManager Login →](https://routeriphub.com/es/howto/attwifimanager-login/)
