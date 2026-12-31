# Qué hacer si un solo dispositivo no se conecta al Wi-Fi de Deco

Canonical HTML: https://routeriphub.com/es/howto/one-device-wont-connect-deco-wifi/

Wi-Fi y redes mesh 8 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Respuesta rápida

Cuando un dispositivo no se conecta a Deco Wi-Fi, pruebe un segundo dispositivo en la misma red en la misma habitación. Si funciona, comprueba dónde se detiene el primer dispositivo. Falta un nombre Wi-Fi, una contraseña rechazada y una conexión sin internet cada llamada para una solución diferente.

[Imagen: Compare otro dispositivo en la misma habitación antes de cambiar la configuración de malla.]

Compare otro dispositivo en la misma habitación antes de cambiar la configuración de malla.

## Comience con el mensaje en el dispositivo

| Lo que ves | Qué comprobar primero |
| --- | --- |
| Tu red Deco no aparece | Bandas Wi-Fi compatibles y si la red es visible |
| El prompt de contraseña sigue devolviendo | Nombre exacto de Wi-Fi, contraseña guardada y compatibilidad de seguridad |
| El dispositivo permanece en “Obtención de la dirección IP” | Configuración IP automática y el router que reparte direcciones |
| Conectado, sin internet | Controles de acceso y si el dispositivo puede llegar a la web |
| Se une, luego se cae cuando se mueve | El comportamiento vinculado Deco y roaming |

Mantenga el teléfono de trabajo conectado. Es posible que lo necesite para abrir la aplicación Deco. Evite cambiar la contraseña del hogar mientras todavía está tratando de arreglar un solo dispositivo.

## Falta el nombre Wi-Fi

Abre Más → Configuración Wi-Fi en el teléfono de trabajo. Compare el nombre que aparece allí con la lista del dispositivo problema. Comprueba si la red principal está oculta y si una banda que el dispositivo soporta está habilitada.

Una impresora más antigua puede ver la red principal de 2,4 GHz y nunca mostrar una red separada de 6 GHz. Si la impresora lista varias redes vecinas, su radio está al menos escaneando. Si no muestra nada junto al Deco principal, comprueba el modo inalámbrico de la impresora antes de cambiar la malla.

Pruebe el dispositivo cerca del Deco principal. Si la red aparece sólo allí, compare la cobertura en las dos habitaciones. Un problema de rango puede parecer una red que falta. [\[1\]](https://routeriphub.com/es/howto/wifi-slow-in-one-room/)

## La contraseña funciona en otros dispositivos

Un teléfono que ya está conectado puede estar usando una contraseña guardada. Comprueba la contraseña Wi-Fi actual en la aplicación Deco antes de eliminar la red guardada en el dispositivo que falla. Utilice la contraseña para ese nombre Wi-Fi específico. La contraseña de tu cuenta de TP-Link te inicia en la aplicación.

| Dispositivo | Eliminar sólo la entrada de Wi-Fi guardada |
| --- | --- |
| iPhone o iPad | En Configuración → Wi-Fi, pulse el botón de información al lado de la red o pulse **Edit**ar para encontrar redes guardadas y luego elija Olvidar esta red si está disponible. |
| Ventanas 11 | Abrir Configuración → Red e Internet → Wi-Fi → Administrar redes conocidas. Seleccione la red guardada y elija Olvidar. |
| Impresora o TV | Utilice su menú de configuración inalámbrica para seleccionar la red de nuevo. Comprueba las instrucciones del fabricante antes de limpiar otros ajustes. |

Inscríbase de nuevo y introduzca manualmente la contraseña verificada. Si ha cambiado el router recientemente, las credenciales antiguas pueden permanecer incluso cuando reutilizó el nombre de la red. [Apple](https://support.apple.com/en-us/102480) y [Microsoft](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) documentan los controles de la red guardada. Apple señala que olvidar una red también puede eliminar sus credenciales guardadas de otros dispositivos en la misma cuenta de Apple usando iCloud Keychain. Mantén otra forma de trabajar para administrar el Deco antes de hacerlo; también puedes apagar y volver a encender el Wi-Fi primero.

Si la contraseña es correcta, comprueba los modos de seguridad que se enumeran en el manual del dispositivo. Para dispositivos que utilizan Wi-Fi 7 MLO, compare las redes regulares y MLO. Una impresora antigua que sólo admite WPA2 no puede unirse a una red WPA3 solo. Si tu modelo ofrece una red IoT protegida separada, pruébala con un modo de seguridad protegido y compatible, como WPA2-Personal para un dispositivo que lo requiera. Deja la red principal protegida; no crees una red abierta. La guía de aplicaciones Deco de TP-Link documenta la configuración de banda de IoT y seguridad. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-wifi-7-mlo-not-working/) [\[2\]](https://static.tp-link.com/upload/manual/2025/202501/20250108/1910013892_Deco%20App%20User%20Guide_FW1.12.0.pdf#page=69)

[Imagen: Comprueba el nombre exacto de la red y la contraseña guardadas antes de olvidar la entrada.]

Comprueba el nombre exacto de la red y la contraseña guardadas antes de olvidar la entrada.

### Comprueba si Deco está rechazando este dispositivo en particular

En las redes que lo soportan, abre Security → Control de acceso Wi-Fi. En el modo Lista de bloques, comprueba si el dispositivo fue bloqueado accidentalmente. En el modo Permitir lista, sólo los dispositivos aprobados pueden unirse a la red protegida (el acceso de invitados puede tener una excepción). Haga que el propietario de la red revise la entrada. El firmware antiguo puede ofrecer un menú de lista de bloques.

Compare la dirección Wi-Fi que el dispositivo utiliza para esta red con la entrada en Deco. Un iPhone puede usar una dirección Wi-Fi privada que difiere de la de la caja. Verifica esa dirección antes de editar una regla de acceso. Puede dejar la protección de privacidad activada. Recheque la dirección actual después de olvidarse y vuelva a una red porque puede haber cambiado. [\[1\]](https://support.apple.com/en-us/102509)

La guía de control de acceso de TP-Link explica por qué el menú puede faltar en sistemas mixtos. Todas las unidades necesitan soportar la función. [\[1\]](https://www.tp-link.com/us/support/faq/3833/)

## El dispositivo se une pero no se conecta

Busque en los detalles de red del dispositivo una dirección IP y una puerta de enlace predeterminada. Si previamente asignó una IP manual en otra red, escriba los valores antiguos. En un dispositivo personal que normalmente utiliza DHCP, devuelve la asignación IP a la conexión automática y reconecta. Deje la configuración asignada de un dispositivo de trabajo/escuela gestionado solo y pregunte a su administrador. Si un PC de Windows muestra una dirección IPv4 169.254.x.x sin una pasarela IPv4 y las páginas fallan, es posible que no haya recibido una concesión DHCP DHCP; eso por sí solo no descarta el funcionamiento de IPv6.

| Comparación | Qué intentar después |
| --- | --- |
| El dispositivo se une a una red de invitados protegida pero falla en la principal | Compare el modo de seguridad de la red principal y las reglas de acceso. El Wi-Fi de los huéspedes puede limitar el acceso a la impresora local. |
| Un dispositivo tiene una IP válida y una pasarela, pero su acceso a Internet está bloqueado | Pida al propietario de la red que comprueba cualquier perfil de Deco Family o Controles Parentales y restricciones de tiempo antes de cambiar la configuración del router. [\[1\]](https://www.tp-link.com/us/support/faq/2996/) |
| Un PC de Windows se une pero los sitios web no se abrirán | Siga las ventanas conectadas sin controles de Internet. [\[1\]](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/) |
| Un teléfono se une pero las aplicaciones fallan | Si es seguro, apague los datos celulares brevemente y pruebe las comprobaciones de conexión del iPhone y Android. Encienda los datos celulares de nuevo después de la prueba. [\[1\]](https://routeriphub.com/es/howto/wifi-connected-no-internet-android-iphone/) |

## Intenta un cambio de itinerancia solo si fallan las comprobaciones más simples

Algunos dispositivos clientes tienen problemas para unirse cuando Fast Roaming está activado. En Más → Avanzado → Fast Roading, tenga en cuenta la configuración original. Si está activada, elija un momento tranquilo para apagarla para una prueba. Fast Roaming es un ajuste de red, por lo que otros dispositivos pueden verse afectados. Pruebe el mismo dispositivo en el mismo lugar.

Restaurar la configuración si no hace ninguna diferencia. Si desactivarlo constantemente ayuda, comprueba para una actualización al controlador Wi-Fi o firmware del cliente. Guía de conexión de TP-Link describe este problema de compatibilidad. [\[1\]](https://www.tp-link.com/us/support/faq/2718/)

## Preguntas frecuentes

[Imagen: Comprueba los detalles de la propia red de la impresora antes de cambiar el router.]

Comprueba los detalles de la propia red de la impresora antes de cambiar el router.

### Mi impresora se muestra en línea. ¿Por qué no puedo imprimir?

La impresora puede haberse unido con éxito mientras que el equipo todavía apunta a su antigua dirección, o el equipo y la impresora pueden estar en redes que no pueden llegar a la otra. Comprueba los detalles de la red actual de la impresora en la entrada guardada del equipo. Para una impresora HP, utilice la impresora comprueba después de un cambio de router. [\[1\]](https://routeriphub.com/es/howto/hp-printer-offline-after-router-change/)

### ¿Debería restablecer el Deco principal para un dispositivo?

Normalmente no. Pruebe ese dispositivo en otra red de confianza y vea si puede conectarse allí. Si falla en ambos, póngase en contacto con el fabricante del dispositivo con el error exacto. Si falla sólo en Deco, incluya su modelo y la configuración de red que comparó.

**Cómo comprobamos esta guía**

Comprobamos el consejo de compatibilidad de TP-Link junto con las instrucciones de configuración de red de Apple y Microsoft. No realizamos pruebas de hardware prácticas.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes TP-Link support documentation and Apple/Microsoft device guidance

Actualizado 30 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

[Consultar todas las soluciones de TP-Link Deco por síntoma (en inglés)](https://routeriphub.com/howto/tp-link-deco-troubleshooting/)

### Índice de contenidos

- [Comience con el mensaje en el dispositivo](https://routeriphub.com/es/howto/one-device-wont-connect-deco-wifi/#start-with-the-message-on-the-device)
- [Falta el nombre Wi-Fi](https://routeriphub.com/es/howto/one-device-wont-connect-deco-wifi/#the-wi-fi-name-is-missing)
- [La contraseña funciona en otros dispositivos](https://routeriphub.com/es/howto/one-device-wont-connect-deco-wifi/#the-password-works-on-other-devices)
- [El dispositivo se une pero no se conecta](https://routeriphub.com/es/howto/one-device-wont-connect-deco-wifi/#the-device-joins-but-doesnt-get-online)
- [Intenta un cambio de itinerancia solo si fallan las comprobaciones más simples](https://routeriphub.com/es/howto/one-device-wont-connect-deco-wifi/#try-a-roaming-change-only-if-simpler-checks-fail)
- [Preguntas frecuentes](https://routeriphub.com/es/howto/one-device-wont-connect-deco-wifi/#frequently-asked-questions)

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

- [Cómo configurar TP-Link Deco como punto de acceso →](https://routeriphub.com/es/howto/tp-link-deco-access-point-mode/)
- [Qué hacer si tu TP-Link Deco se reinicia solo →](https://routeriphub.com/es/howto/tp-link-deco-keeps-restarting/)
- [Cómo conectar dispositivos inteligentes de 2,4 GHz a TP-Link Deco →](https://routeriphub.com/es/howto/connect-2-4-ghz-smart-devices-tp-link-deco/)
