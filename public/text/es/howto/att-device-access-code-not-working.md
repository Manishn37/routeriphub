# Qué hacer si no funciona el código de acceso del dispositivo de AT&T

Canonical HTML: https://routeriphub.com/es/howto/att-device-access-code-not-working/

Inicio de sesión y acceso 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Si su puerta de enlace AT&T rechaza el Código de Acceso al Dispositivo en [192.168.1.254](https://routeriphub.com/es/ip/192-168-1-254/), lea la etiqueta en la puerta de enlace que está conectada ahora. Busque Código de Acceso al dispositivo o la etiqueta equivalente de código de administrador en su modelo. Si alguien cambió ese código, el valor impreso puede dejar de funcionar.

[Imagen: Alcanzar la página de pasarela no significa que la configuración protegida acepte el código.]

Alcanzar la página de pasarela no significa que la configuración protegida acepte el código.

## ¿Por qué puedo abrir la puerta de entrada pero aún así obtener un aviso de contraseña?

Algunas pasarelas de AT&T le permiten ver la información de conexión antes de pedir un código. Puede ver el prompt sólo cuando abre una configuración protegida o intenta guardar un cambio. Alcanzar la página de estado le indica que la conexión funciona. La puerta de enlace todavía necesita permiso para hacer la edición. Las instrucciones de paso BGW210 y BGW320 de AT&T documentan un prompt de código de acceso para esa configuración avanzada en particular. [\[1\]](https://www.att.com/support/article/internet/KM1322413/)

| Donde aparece el prompt | Qué usar |
| --- | --- |
| Su teléfono le pide que se una a la red doméstica | Contraseña Wi-Fi actual |
| La puerta de enlace pide Código de acceso al dispositivo | Código actual para esa puerta de enlace en particular |
| Smart Home Manager te pide que inicies sesión | La cuenta AT&T asociada al servicio de Internet |

Si sólo desea conectar un nuevo televisor, comprueba primero la contraseña Wi-Fi. Cambiar el código de acceso de la puerta de enlace no actualizará la contraseña que necesita la televisión.

## Comprueba el código en la puerta de entrada derecha

1. Conéctese al Wi-Fi de la puerta principal de AT&T o a un puerto LAN disponible. Si utiliza un sistema de malla separado, comprueba dónde conduce el cable del router de malla.
2. Abre la dirección local y utilice el método HTTP o HTTPS documentado para su puerta de enlace. Si la página muestra una marca inesperada o una advertencia de seguridad del navegador que no puede verificar, pare antes de introducir el código e identifique la puerta de enlace a la que está conectado. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/)
3. Encuentre la etiqueta de código de acceso en la unidad actual; su colocación varía según el modelo. Si AT&T reemplazó la puerta de enlace, deje de lado cualquier fotografía de la etiqueta anterior.
4. Limpiar cualquier valor que el navegador llenó. Escriba el código exactamente como impreso si no se modifica. De lo contrario, utilice el que se establece. Ver si hay caracteres similares y espacios adicionales si lo copió.
5. Si la puerta de enlace muestra un mensaje de bloqueo, siga el período de espera en la pantalla. Mantenga el código y cualquier fotografía de la etiqueta privada.

[Imagen: Use la etiqueta en la puerta de enlace instalada. Mantenga los códigos privados.]

Use la etiqueta en la puerta de enlace instalada. Mantenga los códigos privados.

### La puerta de enlace de reemplazo mantuvo mi nombre Wi-Fi. ¿El código es el mismo?

Un nombre Wi-Fi familiar no establece qué código de dispositivo es válido. Sus teléfonos pueden volver a conectarse automáticamente mientras la unidad de reemplazo tiene su propio código impreso. Comprueba el modelo y la etiqueta en la unidad instalada antes de utilizar una entrada guardada antigua.

## ¿Puedo terminar la tarea de otra manera?

| Lo que necesitas | Siguiente paso |
| --- | --- |
| Cambiar el nombre o contraseña de Wi-Fi | Para un BGW320, documentos AT&T abren Smart Home Manager, seleccionando Mi Wi-Fi y seleccionando **Edit**ar junto a la configuración. Los menús pueden diferir en otros equipos. |
| Comprueba qué router gestiona su Wi-Fi | Compare el nombre Wi-Fi de la aplicación con el que se unió el teléfono. |
| Configure su propio router | Comprueba la guía de conexión de pasarela AT&T antes de cambiar la configuración de paso. [\[1\]](https://routeriphub.com/es/howto/which-port-plug-router-att-gateway/) |

Smart Home Manager puede manejar algunas tareas de rutina. Si la interfaz local requiere un código de acceso para un cambio avanzado específico, siga la guía de pasarela de AT&T para ese modelo. [\[1\]](https://routeriphub.com/isp/att-fiber-gateway-login-admin-access/)

[Imagen: Algunos cambios de rutina Wi-Fi se pueden hacer a través de Smart Home Manager.]

Algunos cambios de rutina Wi-Fi se pueden hacer a través de Smart Home Manager.

## ¿Y si el código fue cambiado y nadie lo sabe?

La guía de recuperación de código de acceso de AT&T documenta un restablecimiento de fábrica como una forma de restaurar la configuración original, incluido el código de acceso, cuando se pierde uno personalizado. Antes de hacer eso, pregunte a la persona que instaló la pasarela si guardaron el código actualizado. Si la etiqueta está dañada o no se puede leer, póngase en contacto con AT&T primero. [\[1\]](https://www.att.com/support/article/internet/KM1049866/)

| Antes de un reinicio | ¿Por qué importa? |
| --- | --- |
| Grabe el nombre Wi-Fi y cualquier configuración de red personalizada que pueda ver. | Es posible que necesite volver a conectar los dispositivos después. |
| Comprueba si utiliza las reglas de paso IP o de reenvío. | Su propio router o servicios pueden necesitar que se restablezcan esos ajustes. |
| Elija un momento en el que la conexión puede desconectarse. | El reinicio elimina la configuración personalizada e interrumpe el servicio. Si una alarma, dispositivo médico o servicio de teléfono doméstico depende de la puerta de enlace, organice ayuda primero. |

### ¿Desconectar la puerta de enlace restaurará el código impreso?

Un reinicio ordinario conserva la configuración guardada. Si necesita restaurar el código de fábrica, utilice el procedimiento de reinicio documentado de AT&T para el modelo de pasarela exacto y confirme que puede leer su etiqueta primero. Después de recuperar el acceso, guarde el nuevo código por separado de su contraseña Wi-Fi. [\[1\]](https://www.att.com/support/article-modal/internet/KM1010361/)

*Por RouterIPHub · El propietario del sitio Vikas Behl. Esta guía sigue las instrucciones publicadas de AT&T sobre pasarela y Smart Home Manager. No se reclaman resultados de pruebas de hardware.*

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes AT&T gateway and Smart Home Manager support documentation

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

- [¿Por qué puedo abrir la puerta de entrada pero aún así obtener un aviso de contraseña?](https://routeriphub.com/es/howto/att-device-access-code-not-working/#why-can-i-open-the-gateway-but-still-get-a-password-prompt)
- [Comprueba el código en la puerta de entrada derecha](https://routeriphub.com/es/howto/att-device-access-code-not-working/#check-the-code-against-the-right-gateway)
- [¿Puedo terminar la tarea de otra manera?](https://routeriphub.com/es/howto/att-device-access-code-not-working/#can-i-finish-the-task-another-way)
- [¿Y si el código fue cambiado y nadie lo sabe?](https://routeriphub.com/es/howto/att-device-access-code-not-working/#what-if-the-code-was-changed-and-nobody-knows-it)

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

- [Qué hacer si 192.168.1.1 rechaza la contraseña de administrador →](https://routeriphub.com/es/howto/192-168-1-1-admin-password-incorrect/)
- [Cómo configurar el Wi-Fi desde 192.168.1.1 →](https://routeriphub.com/es/howto/wireless-settings-192-168-1-1/)
- [Por qué cambia la dirección IP de tu router →](https://routeriphub.com/es/howto/router-ip-address-keeps-changing/)
