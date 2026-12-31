# Qué hacer si aparece «La conexión no es privada» al acceder al router

Canonical HTML: https://routeriphub.com/es/howto/router-login-connection-not-private/

Inicio de sesión y acceso 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Si ve “Su conexión no es privada” al abrir [192.168.1.1](https://routeriphub.com/es/ip/192-168-1-1/), pare antes de introducir una contraseña. Comprueba la dirección en su puerta de enlace actual y leer el código de error del navegador. Algunos routers utilizan un certificado autofirmado, pero la advertencia por sí sola no puede decirle qué dispositivo respondió.

[Imagen: Detener antes de introducir credenciales cuando el navegador no puede establecer HTTPS de confianza.]

Detener antes de introducir credenciales cuando el navegador no puede establecer HTTPS de confianza.

## ¿Es lo mismo que la etiqueta HTTP “No es segura”?

No. Una página HTTP normal puede cargar con una etiqueta No segura porque tu conexión no está cifrada. Un error de privacidad HTTPS de página completa puede significar que el navegador no pudo verificar la identidad del sitio. Tampoco debe ser tratado como prueba de que usted llegó a tu router. Una advertencia roja de sitio inseguro es otra razón para salir inmediatamente. [\[1\]](https://support.google.com/chrome/answer/95617)

[Imagen: Comprueba la puerta de enlace actual en la red doméstica de confianza; la dirección por sí sola no verifica el certificado.]

Comprueba la puerta de enlace actual en la red doméstica de confianza; la dirección por sí sola no verifica el certificado.

## Comprueba a dónde le llevó el navegador

Supongamos que normalmente inicia sesión en casa usando un marcador. Usted lleva el mismo portátil a la casa de un familiar, haga clic en el marcador y obtener una advertencia de certificado. Ambos routers pueden utilizar la misma IP local. Su marcador todavía apunta al mismo número, pero ha llegado a una red diferente.

1. Cierra cualquier página de inicio de sesión que haya abierto mediante un resultado de búsqueda. Únase a tu red Wi-Fi principal o conéctese directamente a tu router por Ethernet.
2. Encuentra la puerta de enlace en la conexión activa. En un iPhone, comprueba **Router** en los detalles de la red Wi-Fi actual. En Windows, busque Gateway por defecto bajo el adaptador activo en `ipconfig`. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/)
3. Comprueba las instrucciones de inicio de sesión locales para su modelo exacto del router. Introduzca la dirección documentada directamente y mire la barra de direcciones de nuevo una vez que la página se asienta.

| Donde aterrices | Qué hacer |
| --- | --- |
| Un sitio web no relacionado o un registro público de Wi-Fi | Cierra, revisa la red a la que te uniste. |
| Portal de su proveedor cuando esperaba un router de malla | Utilice la aplicación del sistema de malla o encuentre su dirección de gestión. |
| La dirección local esperada con una advertencia | Lea los detalles de error antes de decidir cómo iniciar sesión. |

## Significado del error del certificado

La ayuda de Chrome para errores de certificado explica que varios problemas pueden producir el mismo título. Expande los detalles para leer el código. Puede hacer eso sin continuar con el formulario de inicio de sesión. [\[1\]](https://support.google.com/chrome/answer/95669?hl=en)

| Error contiene | Qué comprobar primero |
| --- | --- |
| `DATE_INVALID` | Comprueba el reloj de tu dispositivo. Si es correcto, el certificado puede estar caducado o no es válido todavía. |
| `COMMON_NAME_INVALID` | Compare el nombre del host en las instrucciones del fabricante con la dirección que ha introducido. |
| `AUTHORITY_INVALID` | El navegador no puede establecer la confianza en el emisor. Un certificado generado localmente es una posible razón. |

ASUS documenta un certificado autofirmado en sus routers y muestra `https://www.asusrouter.com:8443` en su ejemplo HTTPS. Ese puerto pertenece al ejemplo. Añadiendolo a la dirección de un router no relacionado no se corregirá un error de certificado. [\[1\]](https://www.asus.com/us/support/faq/1034294/)

[Imagen: Comprueba el modelo exacto del router con sus instrucciones oficiales de soporte.]

Comprueba el modelo exacto del router con sus instrucciones oficiales de soporte.

## Cuando la advertencia es nueva

Una advertencia que comienza después de reemplazar una puerta de enlace merece un nuevo cheque, incluso si conservas el antiguo nombre Wi-Fi. Abre la aplicación del fabricante si ya estaba emparejada. Compara el modelo del router que muestra con la etiqueta de tu equipo.

| Cuando aparezca la advertencia | Siguiente paso |
| --- | --- |
| Un portátil de trabajo, incluso en sitios web ordinarios | Pregunte al administrador de TI sobre la configuración de certificados del dispositivo. |
| Sólo la página del router, en dos dispositivos | Comprueba las instrucciones HTTPS del fabricante y las actualizaciones disponibles del router. [\[1\]](https://routeriphub.com/es/howto/check-router-security-updates/) |
| Una página que le pide que instale un certificado de una fuente desconocida | Cierra y póngase en contacto con el fabricante a través de su sitio oficial de soporte. |

### ¿Debo cambiar a HTTP o hacer clic?

Evite enviar una contraseña de administrador a través de una conexión no cifrada. Saber el número de puerta de enlace es sólo una comprobación; no establece que el certificado pertenece a tu router. Si tu router tiene un método documentado para establecer HTTPS de confianza, sigue las instrucciones oficiales del modelo exacto. De lo contrario, usa la aplicación oficial o pídele a tu proveedor que confirme el método de inicio de sesión soportado. Mantenga los certificados de tu navegador de verificación habilitada. No instale un certificado de la página de advertencia o apague el software de seguridad sólo para superarlo.

### ¿Y si no hay advertencia y la página sólo se apaga?

El navegador nunca pudo haber llegado al router. Siga las comprobaciones de conexión 192.168.1.1 antes de cambiar cualquier configuración de seguridad. [\[1\]](https://routeriphub.com/es/howto/why-is-192-168-1-1-not-working/)

*Guía editorial de RouterIPHub verificada con documentación de soporte del fabricante del navegador y del router; los escenarios son ilustrativos, no resultados de pruebas del dispositivo.*

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes Google Chrome and ASUS browser-security support documentation

Actualizado 30 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [¿Es lo mismo que la etiqueta HTTP “No es segura”?](https://routeriphub.com/es/howto/router-login-connection-not-private/#is-this-the-same-as-the-http-not-secure-label)
- [Comprueba a dónde le llevó el navegador](https://routeriphub.com/es/howto/router-login-connection-not-private/#check-where-the-browser-took-you)
- [Significado del error del certificado](https://routeriphub.com/es/howto/router-login-connection-not-private/#what-the-certificate-error-means)
- [Cuando la advertencia es nueva](https://routeriphub.com/es/howto/router-login-connection-not-private/#when-the-warning-is-new)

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

- [Cómo cambiar la dirección IP de la red LAN del router →](https://routeriphub.com/es/howto/change-router-lan-ip-address/)
- [Cómo acceder a la configuración de un router de fibra Huawei →](https://routeriphub.com/es/howto/access-huawei-fiber-router-settings/)
- [Qué hacer si no funciona el código de acceso del dispositivo de AT&T →](https://routeriphub.com/es/howto/att-device-access-code-not-working/)
