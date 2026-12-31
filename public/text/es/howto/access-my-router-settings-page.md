# Cómo abrir la página de configuración del router

Canonical HTML: https://routeriphub.com/es/howto/access-my-router-settings-page/

Inicio de sesión y acceso 6 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Conéctese al puerto principal Wi-Fi o a un puerto LAN del router que administra. Encuentre su dirección de gestión local, escríbala en la barra de direcciones de tu navegador y comprueba que se abre la página de inicio de sesión o estado esperado del router antes de introducir la contraseña de administrador. Si tu proveedor usa una aplicación, sigue sus instrucciones.

La página de configuración puede llamarse panel de administración, interfaz web o interfaz de puerta de enlace. Una vez que esté dentro, úselo para comprobar los dispositivos conectados, cambiar la configuración de Wi-Fi o revisar las opciones de seguridad del router. No tiene que cambiar nada para confirmar que está en el dispositivo correcto. Encuentre el menú de configuración inalámbrica y coincida con el nombre de la red antes de editar. [\[1\]](https://routeriphub.com/es/howto/wireless-settings-192-168-1-1/)

[Imagen: Ejemplo de flujo de trabajo para un router con gestión basada en el navegador. Utilice la dirección documentada para su modelo o configurada para tu red.]

Ejemplo de flujo de trabajo para un router con gestión basada en el navegador. Utilice la dirección documentada para su modelo o configurada para tu red.

## Respuesta rápida

| Paso | Qué hacer |
| --- | --- |
| **1** | Conecta tu teléfono o computadora a la red Wi-Fi del router, o utilice un cable Ethernet |
| **2** | Abre un navegador como Chrome, Firefox, Edge o Safari |
| **3** | Introduzca la dirección de gestión del router en la barra de direcciones del navegador |
| **4** | Comprueba que la página pertenece a tu router, luego utilice el método de inicio de sesión de sus solicitudes de modelo |
| **5** | Abre la sección de configuración que necesita |

Las direcciones comunes de gestión de routers incluyen [192.168.1.1](https://routeriphub.com/es/ip/192-168-1-1/), [192.168.0.1](https://routeriphub.com/es/ip/192-168-0-1/) y [10.0.0.1](https://routeriphub.com/es/ip/10-0-0-1/). La dirección correcta depende de la marca del router, modelo y configuración de red.

## Encuentre la dirección de administración de tu router

Comience con la red a la que está conectado. El valor de Portaway o **Router** predeterminados generalmente apunta al tráfico de enrutamiento de dispositivos para esa red. Si está tratando de administrar un punto de acceso separado o un nodo de malla, la puerta de enlace puede pertenecer al router principal. Busque ese otro dispositivo en la lista de dispositivos conectados del router principal o en la aplicación del fabricante. Para un dispositivo de malla compatible con TP-Link, consulte las comprobaciones de gestión del navegador Deco. Para una dirección fija o previamente asignada, consulte cómo acceder a un router en modo punto de acceso. [\[1\]](https://routeriphub.com/es/howto/access-tp-link-deco-without-app/) [\[2\]](https://routeriphub.com/es/howto/access-router-in-access-point-mode/)

| Su configuración | Por dónde empezar | Lo que confirma que encontró el dispositivo correcto |
| --- | --- | --- |
| Un router casero que te configuras tú mismo | Busque la puerta de entrada de la conexión activa. [192.168.1.1](https://routeriphub.com/es/ip/192-168-1-1/) y [192.168.0.1](https://routeriphub.com/es/ip/192-168-0-1/) son ejemplos, no direcciones a través del ciclo. | La página identifica la marca, modelo o proveedor esperado. |
| Un router ASUS con gestión web | Siga las instrucciones de la interfaz gráfica de ASUS para su nombre de host documentado o dirección LAN actual. [\[1\]](https://www.asus.com/support/faq/1005263/) | El inicio de sesión o la pantalla de configuración de ASUS se carga. |
| Una puerta de entrada Xfinity | Si tu modelo admite el acceso a Admin Tool, revisalo en la aplicación Xfinity antes de probar [10.0.0.1](https://routeriphub.com/es/ip/10-0-0-1/). Los modelos antiguos no necesariamente tienen este cambio. | La herramienta de administración Xfinity aparece; no cambies una configuración de acceso a menos que administres la puerta de enlace y la necesites. |
| router separado y punto de acceso | Utilice la lista de dispositivos conectados del router principal o el método de descubrimiento documentado de la unidad secundaria. Vea el modo de acceso de dos routers. [\[1\]](https://routeriphub.com/es/howto/two-routers-access-point-mode/) | El nombre del dispositivo o modelo coincide con la unidad que desee, incluso si la dirección difiere de su puerta de enlace predeterminada. |

La dirección de fábrica impresa en una etiqueta puede dejar de aplicarse si alguien cambió la dirección LAN del router o su modo de funcionamiento.

## Comprueba la etiqueta del router

Gire el router o mire su panel trasero. La etiqueta a menudo lista:

- Dirección IP de gestión predeterminada del router.
- El nombre de usuario predeterminado del administrador.
- La contraseña de administrador predeterminada.
- El nombre de la red Wi-Fi.
- La contraseña Wi-Fi.

Busque los campos marcados específicamente como **Admin**, **Login** o código de acceso al dispositivo. La etiqueta solo puede listar el nombre y la clave Wi-Fi. No asuma que los campos del ejemplo de abajo aparecerán en el suyo, o compartirá una foto de la etiqueta adhesiva. Utilice la documentación del modelo para saber qué credencial pertenece en la pantalla de inicio de sesión. Algunos modelos le piden que lo cree durante la primera configuración.

[Imagen: Sólo etiqueta de ejemplo. La dirección de imagen y el nombre de usuario no son predeterminados para probar. Comprueba la documentación de su modelo para su inicio de sesión de administración y mantenga la clave Wi-Fi separada.]

Sólo etiqueta de ejemplo. La dirección de imagen y el nombre de usuario no son predeterminados para probar. Comprueba la documentación de su modelo para su inicio de sesión de administración y mantenga la clave Wi-Fi separada.

## Paso a paso: Abrir configuración del router

[Imagen: Paso a paso: Abrir configuración del router]

Paso a paso: Abrir configuración del router

### 1. Conectarse al router

Conecta tu dispositivo a la red Wi-Fi del router. Para un acceso más fiable, utilice un cable Ethernet entre tu ordenador y uno de los puertos LAN del router.

Utilice su Wi-Fi principal en lugar de una red de invitados, que puede bloquear la interfaz local. En Ethernet, utilice un puerto LAN, no el WAN o el puerto de Internet. Si tu computadora todavía está usando Wi-Fi, desactive brevemente para comprobar si la página se abre a través de la conexión por cable. Encienda de nuevo Wi-Fi cuando termine.

### 2. Abre un navegador

Utilice Chrome, Firefox, Edge o Safari. Abre una nueva pestaña y encuentre la barra de direcciones en la parte superior de la ventana del navegador.

### 3. Introduzca la dirección de la dirección

Escriba su dirección confirmada en la barra de direcciones superior y pulse Intro. Siga las instrucciones del modelo para el nombre de host y si desea utilizar HTTP o HTTPS. Si termina en una página de resultados de búsqueda, vuelva a escribir la dirección como URL en la barra de dirección.

Confirme que el inicio de sesión del router o la página de estado que espera carga realmente. Si la marca está equivocada, la dirección conduce a un sitio web público, o el navegador presenta una advertencia de certificado inesperado, detenerse antes de introducir una contraseña. Vuelve a comprobar la red, la dirección exacta y la documentación del modelo. Lee el aviso de privacidad y comprueba el certificado de acceso del router antes de introducir credenciales. [\[1\]](https://routeriphub.com/es/howto/router-login-connection-not-private/)

### 4. Ingresar

La etiqueta, el registro de configuración y el manual tienen diferentes trabajos. El manual le indica lo que la pantalla espera; el registro de configuración le indica si alguien cambió la credencial de fábrica.

| Lo que la pantalla pide | Qué usar |
| --- | --- |
| Contraseña del administrador o prompt solo con contraseña | La contraseña de administración actual para este router. Añada un nombre de usuario solo si el modelo lo solicita. |
| Un código de acceso al dispositivo antes de cambiar una configuración | El código de dispositivo actual, como lo documenta su proveedor. Un código de etiqueta original no funcionará si fue cambiado. |
| Una nueva contraseña durante la configuración confirmada por primera vez | Cree una contraseña de administrador única y guárdela en su administrador de contraseñas. Si un router ya configurado solicita inesperadamente la configuración, verifica el dispositivo antes de continuar. |
| La aplicación del proveedor o una cuenta del proveedor | Siga las instrucciones oficiales para esa puerta de enlace. Las instrucciones de la herramienta de administración de Xfinity explican qué modelos utilizan una configuración de aplicación. [\[1\]](https://www.xfinity.com/support/articles/admin-tool-access) |

Si la pantalla esperada rechaza su contraseña, omita la lista de valores predeterminados comunes. Probar una credencial adivinada no le dice si está en el dispositivo correcto o si alguien cambió su contraseña. Vea la guía de solución de problemas de contraseña de administrador rechazada. [\[1\]](https://routeriphub.com/es/howto/192-168-1-1-admin-password-incorrect/)

### 5. Abre la configuración que necesita

Después de iniciar sesión, busque menús como:

- Inalámbrico o Wi-Fi
- LAN
- WAN o Internet
- Seguridad
- Administración
- [Dispositivos conectados: encontrar clientes activos de Wi-Fi](https://routeriphub.com/es/howto/see-who-is-connected-to-wifi/)
- Controles parentales
- Reenvío de puertos
- Actualización del firmware

Los nombres de menú varían según la marca y el modelo. No cambie la configuración que no reconoce.

## Encuentre la IP del router si fallan las direcciones comunes

Utilice los detalles de red del sistema operativo en lugar de asumir una IP común. Elija el adaptador que está conectado al router; una interfaz Ethernet desconectada o un adaptador virtual puede mostrar una dirección diferente.

### En Windows

1. Abre Configuración.
2. Vaya a Red e Internet.
3. Abre tu conexión Wi-Fi o Ethernet activa.
4. Encuentre la puerta de enlace predeterminada o la puerta de enlace por defecto IPv4.
5. Si esa etiqueta no es visible, abre el comando Prompt y ejecute `ipconfig`. Bajo el adaptador activo, note el valor IPv4 junto a la puerta de enlace predeterminada.

### En Mac

1. Abre Configuración del sistema.
2. Vaya a **Wi-Fi** o a **Network**.
3. Abre los detalles para tu conexión activa.
4. Encuentra **Router** o **Gateway**.
5. Introduzca esa dirección en tu navegador.

### En Android

1. Abre Configuración.
2. Vaya a Red e Internet o conexiones.
3. Abre la conexión **Wi-Fi**.
4. Toque tu red conectada.
5. Busque **Gateway** o **Router**.

### En el iPhone o iPad

1. Abre Configuración.
2. Ve a **Wi-Fi**.
3. Pulsa el icono de información junto a tu red conectada.
4. Encuentra a **Router**.
5. Introduzca esa dirección en tu navegador.

Introduzca la dirección en el navegador y verifica la página de inicio de sesión o la pantalla de estado esperado antes de iniciar sesión. Si Android no muestra una puerta de enlace en su modelo, utilice otro dispositivo en la misma red o la guía de descubrimiento IP router. Algunas pasarelas pueden enrutar el tráfico sin exponer una interfaz web local. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/)

## Si la página de configuración no se abre

### 1. Confirmar la conexión

Asegúrate de que tu dispositivo está conectado al router correcto. Si tiene un módem, sistema de malla, extensor o router separado, puede estar llegando a un dispositivo diferente.

Utilice una conexión Ethernet directa al router cuando sea posible. Esto elimina los problemas de señal Wi-Fi del proceso de resolución de problemas.

### 2. Comprueba la dirección

Introduzca la dirección IP exactamente. No agregue `.com` a una dirección IP.

Ejemplos correctos

- `http://192.168.1.1`
- `http://192.168.0.1`

Ejemplos incorrectos

- `192.168.l.1` (letra minúscula l)
- `192.168.1.l`
- `192.168.1.1.com`
- `192.168.1.1 acceso al router`

### 3. Confirme la dirección antes de probar otra

Si la página se multiplica, comprueba si la conexión activa todavía tiene la puerta de enlace esperada. Si pertenece a un router diferente, conéctese a la red correcta o utilice la dirección de gestión asignada por separado para el dispositivo que desee. Siga estas comprobaciones de acceso al router incorrecto. Para un tiempo de espera `192.168.1.1` confirmado, utilice la guía de resolución de problemas específica de la dirección. [\[1\]](https://routeriphub.com/es/howto/192-168-0-1-opens-wrong-router/) [\[2\]](https://routeriphub.com/es/howto/why-is-192-168-1-1-not-working/)

### 4. Comprueba si su VPN o proxy bloquea el acceso local

Un VPN o navegador gestionado puede restringir las conexiones locales. Utilice otro dispositivo personal en su propia red si está disponible. No desconecta una VPN de trabajo necesario, cambiar un proxy administrado, o evitar una advertencia de seguridad del navegador para acceder a la página.

### 5. Reinicia el router

Si el router también parece no responder desde otro dispositivo y no se está ejecutando ninguna actualización, reinicia de acuerdo con el manual. Otros usuarios perderán brevemente tu conexión. Espere hasta que sus luces normales o el estado de la aplicación regresen, vuelva a conectarse y vuelva a comprobar la puerta de enlace antes de volver a intentarlo.

El reinicio es diferente del reinicio en fábrica. Un reinicio preserva la configuración; un reinicio en fábrica los elimina.

## Si se rechaza la contraseña del router

### Comprueba el campo de contraseña correcto

La contraseña del administrador del router no es necesariamente la misma que la contraseña Wi-Fi. Comprueba el campo de etiquetado Admin Password, Router Password o Network Settings Password.

### Comprueba si se ha cambiado la contraseña

Si usted o alguien más cambió la contraseña del administrador, la contraseña original de la etiqueta ya no funcionará.

Utilice la contraseña creada durante la configuración. Si no puede recuperarla, siga el procedimiento de recuperación para su modelo exacto de router.

### No reiniciar inmediatamente

Un restablecimiento de fábrica puede borrar nombres de Wi-Fi personalizados, contraseñas, controles parentales, reglas de transferencia de puertos y otra configuración. Antes de considerar un restablecimiento, comprueba que puede restaurar el servicio de Internet después. Dependiendo de su proveedor, es posible que necesite activar, iniciar sesión en una cuenta o configurar la etiqueta del router. Si el router está gestionado por el proveedor, pregunte al proveedor antes de reiniciar.

Utilice un restablecimiento sólo después de comprobar las instrucciones exactas para su modelo de router. Cuando se requiera un restablecimiento genuino, consulte nuestra Guía de restablecimiento de fábrica de 30 segundos. [\[1\]](https://routeriphub.com/es/howto/30-second-hard-factory-reset/)

## Errores comunes

- Usando datos móviles en lugar de conectarse a la red del router.
- Mecanografiar la dirección de la dirección en un motor de búsqueda.
- Introducir la contraseña Wi-Fi como contraseña de administrador del router.
- Suponiendo que cada router use `192.168.1.1`.
- Añadir `.com` a una dirección IP.
- Reajuste de fábrica antes de comprobar instrucciones de recuperación específicas del modelo.

## FAQs

### ¿Cuál es la dirección de página más común de configuración del router?

Las direcciones más comunes son 192.168.1.1 y 192.168.0.1. Algunos routers y pasarelas utilizan diferentes direcciones, como 10.0.0.1 ó 192.168.1.254.

### ¿Necesito acceso a Internet para abrir la configuración del router?

Una interfaz web local compatible puede funcionar incluso cuando su servicio de Internet está apagado. Su teléfono o computadora todavía necesita una conexión de trabajo con el router, y el modelo debe permitir el acceso a la web local. Algunas aplicaciones o sistemas gestionados por la nube pueden requerir Internet para su propio inicio de sesión.

Para un corte, utilice la configuración del router sin guía de Internet para recopilar información de estado local antes de reiniciar. [\[1\]](https://routeriphub.com/es/howto/access-router-settings-without-internet/)

### ¿Qué nombre de usuario y contraseña debo usar?

Utilice la contraseña de administrador actual para este router e introduzca un nombre de usuario sólo si el modelo pide uno. Una etiqueta que muestra sólo una clave Wi-Fi no proporciona la contraseña de administrador.

### ¿Por qué puedo conectarme a Wi-Fi pero no abrir la página del router?

Puede estar usando la dirección de gestión incorrecta, conectado a un dispositivo diferente, o usando una configuración del navegador que bloquea la dirección local. Confirme la dirección de la puerta de enlace y pruebe una conexión Ethernet directa.

### ¿Puedo acceder a la configuración del router desde mi teléfono?

Sí. Conecta tu teléfono a la red Wi-Fi del router, abre un navegador e introduzca la dirección de gestión del router en la barra de direcciones.

### ¿Es la página de configuración del router segura de usar?

Utilice una conexión local de confianza y una contraseña de administración fuerte y única. Comprueba que la página pertenece a tu router antes de iniciar sesión. Detenga si la página parece desconocida o el navegador muestra una advertencia de seguridad inesperada, y verifica la dirección y cualquier instrucción de certificado con el fabricante.

## En resumen

Encuentre la dirección del dispositivo que tiene la intención de administrar, luego comprueba la pantalla antes de iniciar sesión. Si la página de inicio de sesión se abre pero rechaza su contraseña, la conexión ya no es lo primero que debe solucionarse; comprueba la credencial actual de administración y las opciones de recuperación del fabricante.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes ASUS Web GUI, Xfinity Admin Tool and Microsoft ipconfig documentation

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

- [Respuesta rápida](https://routeriphub.com/es/howto/access-my-router-settings-page/#quick-answer)
- [Encuentre la dirección de administración de tu router](https://routeriphub.com/es/howto/access-my-router-settings-page/#find-your-routers-management-address)
- [Comprueba la etiqueta del router](https://routeriphub.com/es/howto/access-my-router-settings-page/#check-the-router-label)
- [Paso a paso: Abrir configuración del router](https://routeriphub.com/es/howto/access-my-router-settings-page/#step-by-step-open-router-settings)
- [Encuentre la IP del router si fallan las direcciones comunes](https://routeriphub.com/es/howto/access-my-router-settings-page/#find-the-router-ip-if-common-addresses-fail)
- [Si la página de configuración no se abre](https://routeriphub.com/es/howto/access-my-router-settings-page/#if-the-settings-page-will-not-open)
- [Si se rechaza la contraseña del router](https://routeriphub.com/es/howto/access-my-router-settings-page/#if-the-router-password-is-rejected)
- [Errores comunes](https://routeriphub.com/es/howto/access-my-router-settings-page/#common-mistakes)
- [FAQs](https://routeriphub.com/es/howto/access-my-router-settings-page/#faqs)
- [En resumen](https://routeriphub.com/es/howto/access-my-router-settings-page/#bottom-line)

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
- [JioFi Hotspot Login →](https://routeriphub.com/es/howto/jiofi-local-html-login/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Ingeniero de soporte de redes • Más de 12 años

Setup methods checked against ASUS, Xfinity and Microsoft documentation.
