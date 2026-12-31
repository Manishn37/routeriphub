# Qué hacer si faltan opciones de configuración en PLDT Home WiFi

Canonical HTML: https://routeriphub.com/es/howto/pldt-home-wifi-settings-missing/

Wi-Fi y redes mesh 6 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Si el panel de control de PLDT se abre a [192.168.1.1](https://routeriphub.com/es/ip/192-168-1-1/) pero faltan ajustes de Wi-Fi, primero comprueba qué dispositivo transmite la red que utiliza. Para la fibra de PLDT, consulte la sección Configuración básica → LAN inalámbrica (WLAN) o administración de cuentas por primera vez. La malla separada y los productos Smart-Powered Home Wi-Fi tienen diferentes controles.

[Imagen: Confirme que el salpicadero pertenece al dispositivo cuya configuración necesita.]

Confirme que el salpicadero pertenece al dispositivo cuya configuración necesita.

## ¿Qué dispositivo transmite tu Wi-Fi?

Comprueba la etiqueta del modelo en el dispositivo que transmite el nombre Wi-Fi que ve en tu teléfono.

- **PLDT Home Fiber:** El módem puede tener controles WLAN en su panel de control local. Utilice la siguiente comprobación de pantalla.
- Malla separada: Si configuraste el nombre Wi-Fi usando una aplicación de malla, comprueba que la aplicación. La malla de PLDT ayuda a distinguir las redes de malla y módem. [\[1\]](https://www.pldthome.com/support-wifi-mesh-system)
- PLDT Home Wi-Fi prepago o banda ancha inalámbrica: Este es un servicio inteligente en lugar del tablero de fibra ordinario. Siga el manual para el modelo exacto. Por ejemplo, la guía FX-ID4 utiliza Configuración básica → Configuración Wi-Fi. [\[1\]](https://www.pldthome.com/support-homewifi/)

[Imagen: La puerta de entrada de fibra y la malla pueden gestionar diferentes redes Wi-Fi.]

La puerta de entrada de fibra y la malla pueden gestionar diferentes redes Wi-Fi.

## ¿Qué hay en tu pantalla ahora mismo?

Para un tablero de fibra, utilice el primer encabezado después de iniciar sesión para elegir el siguiente paso.

| Pantalla que puedes ver | ¿Dónde buscar a continuación |
| --- | --- |
| Gestión de cuentas con campos para un nuevo nombre de usuario o contraseña | Comprueba toda la pantalla de configuración de la primera vez para los campos de contraseña SSID y Wi-Fi separados. |
| Pestañas básicas, de estado o de red | Expandir **Basic** y buscar la red inalámbrica LAN, **WLAN** o **Wi-Fi**. |
| Facturación, pagos o detalles de la cuenta | Usted está en el portal de la cuenta del cliente. Abre el tablero de módem local en tu red doméstica. |
| Un sistema de malla o una marca de router diferente | Identifique la red a la que se unió tu teléfono. |

Si no puede llegar a la página local, consulte las instrucciones de acceso de PLDT para el equipo en su casa. Cambiar la contraseña de su cuenta en línea no hará que aparezca una pestaña WLAN que falta. [\[1\]](https://routeriphub.com/routers/pldt/)

## Encuentre los campos de nombre de red y contraseña en el módem de fibra

1. En el teléfono, abre la configuración de Wi-Fi y anote el nombre exacto de la red junto al indicador conectado.
2. Conéctese a la red del módem PLDT. Para los modelos cubiertos por la guía de fibra de PLDT, escriba `https://192.168.1.1` en el navegador. Verifica la página antes de iniciar sesión.
3. Utilice su login actual de administrador de módem. En una pantalla pequeña, abre el menú de navegación completo y desplácese a través del formulario de configuración de la primera vez antes de salir de él.
4. En modelos cubiertos por las instrucciones de fibra Wi-Fi de PLDT, seleccione Configuración básica → LAN inalámbrica (WLAN) donde esté disponible. Busque el **nombre SSID**. Para la contraseña Wi-Fi, comprueba Seguridad → Clave precompartida bajo WLAN. [\[1\]](https://www.pldthome.com/change-wifi-password)
5. Compare el SSID en pantalla con el nombre que grabó. Ahorre sólo después de confirmar que tiene la red correcta.

| Campo | ¿Qué efecto tiene cambiarlo? |
| --- | --- |
| Nombre de usuario o contraseña del administrador | ¿Quién puede iniciar sesión en el módem |
| Nombre SSID | Los teléfonos de nombre de red y portátiles ver |
| Clave precompartida | Los dispositivos de contraseña se utilizan para unirse a esa red Wi-Fi |

Si la página ofrece bandas separadas, comprueba cada nombre antes de hacer cambios. Un cambio de contraseña guardado puede desconectar el teléfono que está utilizando. Mantenga los nuevos detalles listos para que pueda volver a conectar tus dispositivos. [\[1\]](https://routeriphub.com/es/howto/change-wifi-password/)

[Imagen: Compare el nombre administrado en la aplicación de malla con el nombre que tus dispositivos realmente unen.]

Compare el nombre administrado en la aplicación de malla con el nombre que tus dispositivos realmente unen.

## El módem lista un nombre, pero todos usan otro

Imagine que el panel de control de PLDT muestra **PLDT_HOME_A1**, mientras que su TV y teléfonos utilizan **SantosHome**. Si SantosHome es la red que creó en la aplicación Deco, cambiar PLDT_ HOME_A1 puede no tener ningún efecto en el televisor.

| Lo que encuentres | Qué hacer |
| --- | --- |
| Deco lista el nombre que usa su familia | Abre la configuración Wi-Fi de esa red en la aplicación Deco. |
| El módem y la malla usan nombres idénticos | Comprueba la vista de dispositivo conectado en la aplicación de malla para ver si tu teléfono está en la lista. |
| Sólo puede ver el estado del módem | Consulta la etiqueta del modelo y pregunta a PLDT qué Wi-Fi controla el acceso de tu cliente. |

### ¿Se oculta el nombre Wi-Fi o falta el menú?

Un SSID oculto afecta lo que los dispositivos cercanos ven al escanear. Un menú que falta se refiere a lo que puede gestionar después de iniciar sesión. Si los teléfonos no pueden encontrar una red Deco, comprueba la opción de ocultar la red en la aplicación. Si la unidad de malla está desconectada, utilice la guía de estado de Deco. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-red-light/)

### ¿Debo restablecer el módem para restaurar la configuración de WLAN?

Un restablecimiento puede borrar una configuración de trabajo sin cambiar qué menús pone a disposición el proveedor. Si aún no puede encontrar WLAN en el dispositivo correcto, dé soporte PLDT el modelo exacto del módem, los encabezados del menú que puede ver, qué configuración necesita y si un sistema de malla separado está conectado. PLDT lista 171 para asistencia. Mantenga las contraseñas de la cuenta y las fotos de la etiqueta completa privadas. [\[1\]](https://www.pldthome.com/contact)

La guía de menús se verificó con la documentación de soporte de PLDT y la guía de usuario FX-ID4. Los nombres de red de ejemplo son ilustrativos. [\[1\]](https://pldthome.com/docs/default-source/default-document-library/id4-web-ui-user-guide.pdf#page=10)

No se reclaman resultados de pruebas de hardware.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes PLDT’s Fiber, Home WiFi and mesh support documentation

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

- [¿Qué dispositivo transmite tu Wi-Fi?](https://routeriphub.com/es/howto/pldt-home-wifi-settings-missing/#which-device-broadcasts-your-wi-fi)
- [¿Qué hay en tu pantalla ahora mismo?](https://routeriphub.com/es/howto/pldt-home-wifi-settings-missing/#whats-on-your-screen-right-now)
- [Encuentre los campos de nombre de red y contraseña en el módem de fibra](https://routeriphub.com/es/howto/pldt-home-wifi-settings-missing/#find-the-network-name-and-password-fields-on-the-fiber-modem)
- [El módem lista un nombre, pero todos usan otro](https://routeriphub.com/es/howto/pldt-home-wifi-settings-missing/#the-modem-lists-one-name-but-everyone-uses-another)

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

- [Qué hacer si las opciones de Wi-Fi de Xfinity aparecen deshabilitadas →](https://routeriphub.com/es/howto/xfinity-wifi-settings-grayed-out/)
- [Cómo ver quién está conectado a tu Wi-Fi →](https://routeriphub.com/es/howto/see-who-is-connected-to-wifi/)
- [Cómo acceder a TP-Link Deco sin la aplicación →](https://routeriphub.com/es/howto/access-tp-link-deco-without-app/)
