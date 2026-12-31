# Qué hacer si la aplicación ASUS Router no funciona

Canonical HTML: https://routeriphub.com/es/howto/asus-router-app-not-working/

Wi-Fi y redes mesh 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Si la aplicación muestra el router como fuera de línea, probar la dirección actual del router desde el mismo teléfono.]

Si la aplicación muestra el router como fuera de línea, probar la dirección actual del router desde el mismo teléfono.

Cuando la aplicación ASUS Router dice que tu router está fuera de línea, comprueba Router o Gateway en la configuración Wi-Fi de tu teléfono. Si el ASUS es tu router principal y ese campo muestra [192.168.50.1](https://routeriphub.com/es/ip/192-168-50-1/), ábrelo en el navegador del mismo teléfono. Ver la pantalla de inicio de sesión de ASUS esperada confirma que el teléfono puede llegar al router. Si también puede iniciar sesión, comprueba los permisos de aplicación a continuación.

## ¿Qué dirección debe escribir?

Conéctese a su Wi-Fi principal. Una red de invitados puede permitirle navegar por Internet mientras bloquea el acceso al router. Si acaba de cambiar su nombre de Wi-Fi en la aplicación, únase a la nueva red antes de intentarlo de nuevo.

| Teléfono | Dónde encontrar la dirección del router |
| --- | --- |
| **iPhone o iPad** | Abrir Configuración → Wi-Fi. Toque el i junto a la red conectada. Bajo la dirección IPv4, lea el router. |
| **Android** | Abre Configuración → Wi-Fi o Red & Internet → Internet. Toque el engranaje junto a la red conectada. Busque Gateway bajo detalles de red o Avanzado. |

Si la dirección IP dice 192.168.50.23 y Router dice 192.168.50.1, la dirección que termina en 23 pertenece a tu teléfono. Utilice la que está junto a Router. Copiar la puerta de enlace exactamente, incluso si no termina en 1.

Si Android oculta la puerta de enlace, encontrar la dirección del router en otro dispositivo conectado a la misma Wi-Fi. Deje la configuración IP del teléfono en paz. [\[1\]](https://routeriphub.com/es/howto/access-my-router-settings-page/)

## ¿Qué pasa cuando abres 192.168.50.1?

En el mismo teléfono, escriba `192.168.50.1` en la barra de direcciones del navegador, sustituyendo su puerta de enlace si difiere. Comprueba que la página pertenece a tu router antes de introducir una contraseña. Una insignia “No segura” en una página HTTP sencilla significa que la conexión no está cifrada. Una advertencia inesperada de privacidad de página completa o certificado es diferente: detenga y verifica que haya llegado a tu router ASUS antes de introducir cualquier contraseña.

| ¿Qué se abre? | Qué hacer a continuación |
| --- | --- |
| **El tablero de ASUS después de iniciar sesión** | Tu teléfono puede llegar al router. Cerrar sesión y comprobar los permisos de la aplicación de abajo. |
| **Una página de inicio de sesión de ASUS que rechaza la contraseña** | Comprueba el acceso del administrador del router guardado durante la configuración. La contraseña Wi-Fi puede ser diferente. |
| **Página de configuración de su proveedor de Internet** | No introduzca su contraseña ASUS allí. Comprueba si el ASUS es un punto de acceso. |
| **Nada carga** | Pruebe otro dispositivo en el mismo Wi-Fi, luego un portátil conectado a un puerto LAN por Ethernet si está disponible. |

Si otro dispositivo entra, comprueba el nombre Wi-Fi del teléfono de nuevo. Una VPN personal puede bloquear las conexiones locales. En Wi-Fi de confianza, detenga brevemente, vuelva a probar la página y vuelva a encenderla.

Si ningún dispositivo llega a la página, confirme que ASUS es el router principal. Si lo es y no se está ejecutando ninguna actualización de firmware, reinicielo una vez. Espere hasta que vuelva Wi-Fi, y vuelva a comprobar la puerta de enlace. Deje el botón Reset en paz.

## El navegador funciona. ¿Cómo puedo reconectar la aplicación ASUS Router?

Safari puede abrir la página del router incluso cuando la aplicación ASUS Router no tiene permiso para encontrar dispositivos en tu red.

[Imagen: El navegador funciona. ¿Cómo puedo reconectar la aplicación ASUS Router?]

El navegador funciona. ¿Cómo puedo reconectar la aplicación ASUS Router?

| Teléfono | Permiso para comprobar |
| --- | --- |
| **iPhone o iPad** | Vaya a Configuración → Privacidad y seguridad → Red local. Encienda el router ASUS. Si falta, vuelva a abrir la aplicación e intenta añadir el router de nuevo. Observe si hay un aviso de permiso. |
| **Android** | Abrir Configuración → Aplicaciones → router ASUS → Permisos. Si los dispositivos cercanos aparecen y se deniega, permitidlo y reintentémoslo. Si la opción no está disponible, omitid esta comprobación; los permisos varían según la versión de Android y la aplicación. |

1. Reabrir la aplicación. Si has gestionado más de un router ASUS, abre el menú lateral y selecciona el que te conecta.
2. Si falta el router, toque + y seleccione Administrar un router conectado si está disponible. Omitir la configuración de un nuevo router en una red existente. [\[1\]](https://www.asus.com/support/faq/1042433/)
3. Introduzca el nombre de usuario y contraseña del administrador del router que utilizó en el navegador. Confirme que la aplicación muestra el modelo esperado y su nombre actual de Wi-Fi.

Si todavía no se conecta, actualizar la aplicación y reiniciar el teléfono. En el navegador, buscar Administración → Actualización de firmware para comprobar si hay una actualización del router.

## ¿Por qué la puerta de enlace abre el router de mi proveedor?

En el modo de punto de acceso, la unidad ASUS proporciona Wi-Fi mientras que el tráfico de rutas de caja de su proveedor. Es por eso que la puerta de enlace del teléfono puede abrir la página del proveedor incluso cuando el nombre de Wi-Fi dice ASUS. [\[1\]](https://routeriphub.com/es/howto/two-routers-access-point-mode/)

[Imagen: ¿Por qué la puerta de enlace abre el router de mi proveedor?]

¿Por qué la puerta de enlace abre el router de mi proveedor?

Abre la lista de dispositivos conectados del router principal. Encuentre la unidad ASUS por nombre de modelo o dispositivo y escriba su dirección asignada en tu navegador. Si aparece la página de inicio de sesión de ASUS, usted ha encontrado el punto de acceso. Comprueba de nuevo esa lista si su dirección cambia. Si la dirección ASUS habitual ya no se abre, encuentre la dirección IP actual del router. [\[1\]](https://routeriphub.com/es/howto/asus-router-ip-address-changed/)

## Preguntas frecuentes

### Olvidé la contraseña de cuatro dígitos de la aplicación. ¿Necesito restablecer el router?

No. El código de cuatro dígitos desbloquea la aplicación en el teléfono. Primero confirma que puedes iniciar sesión a través del navegador con la contraseña del administrador del router. Para un código de aplicación olvidado, ASUS recomienda eliminar y reinstalar la aplicación. Puede que tenga que volver a añadir tu router después de cada sesión. [\[1\]](https://www.asus.com/support/faq/1046102/)

### ¿Por qué funciona la aplicación en casa Wi-Fi pero falla en los datos móviles?

La dirección 192.168.50.1 es local a tu red. Escribirlo a través de datos móviles no llegará normalmente a tu router de casa. Si anteriormente utilizaste el acceso remoto, comprueba la configuración de conexión remota de la aplicación cuando estés en casa y confirma que tu Internet está funcionando.

### ¿Qué pasa si la aplicación ASUS Router se cierra tan pronto como la abro?

Cierra y vuelve a abrir la aplicación, reinicia el teléfono y comprueba si hay actualizaciones en la tienda de aplicaciones. Si el navegador aún abre el panel de control, úsalo para cualquier configuración que necesites ahora. Guarda la versión de la aplicación y el modelo de teléfono en caso de que necesites informar del fallo.

### ¿Por qué mi contraseña Wi-Fi funciona en el teléfono pero falla en la página de acceso ASUS?

Unirse a Wi-Fi y entrar en el router son pasos separados. Comprueba su administrador de contraseñas para el inicio de sesión del administrador del router que ha guardado durante la configuración. Si no puede recuperarlo, comprueba lo que necesitará antes de un restablecimiento de fábrica. Un restablecimiento borra la configuración de Internet que su proveedor puede necesitar para reconectarse. [\[1\]](https://routeriphub.com/howto/reset-router/)

*Esta guía se basa en la documentación de soporte ASUS, Apple y Android. No incluye resultados de pruebas de dispositivos prácticos.*

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes ASUS Support, Apple Support and Android Help

Actualizado 22 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [¿Qué dirección debe escribir?](https://routeriphub.com/es/howto/asus-router-app-not-working/#which-address-should-you-type)
- [¿Qué pasa cuando abres 192.168.50.1?](https://routeriphub.com/es/howto/asus-router-app-not-working/#what-happens-when-you-open-192168501)
- [El navegador funciona. ¿Cómo puedo reconectar la aplicación ASUS Router?](https://routeriphub.com/es/howto/asus-router-app-not-working/#the-browser-works-how-do-i-reconnect-the-asus-router-app)
- [¿Por qué la puerta de enlace abre el router de mi proveedor?](https://routeriphub.com/es/howto/asus-router-app-not-working/#why-does-the-gateway-open-my-providers-router)
- [Preguntas frecuentes](https://routeriphub.com/es/howto/asus-router-app-not-working/#frequently-asked-questions)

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

- [ASUS Router Speedtest →](https://routeriphub.com/es/howto/asus-router-speedtest-not-working/)
- [Windows 11 Wi-Fi After Sleep →](https://routeriphub.com/es/howto/windows-11-wifi-disconnects-after-sleep/)
- [Internet Slow at Night →](https://routeriphub.com/es/howto/why-is-my-internet-slow-at-night/)
