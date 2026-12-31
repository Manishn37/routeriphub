# Cómo vaciar la caché de DNS en Windows, Mac y Chrome

Canonical HTML: https://routeriphub.com/es/howto/how-to-flush-dns-cache/

Seguridad y DNS 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Si un sitio web no abre en tu computadora pero funciona en otro dispositivo en el mismo Wi-Fi, una entrada DNS rancio es una posibilidad. En Windows, ejecutar ipconfig / flushdns. Si sólo Chrome falla, eliminar su caché de host primero. En un Mac que utiliza `mDNSResponder`, vea los pasos de Terminal abajo.

| Donde falla | ¿Qué limpiar | Lo que deberías ver |
| --- | --- | --- |
| Varias aplicaciones de Windows | Caché del solucionador de DNS de Windows: `ipconfig /flushdns` | Windows confirma que el DNS Resolver Cache fue coloreado. |
| Varias aplicaciones Mac | Siga los pasos de Mac que se indican a continuación si su versión utiliza `mDNSResponder` | Comprobar si hay errores, luego volver a probar el mismo nombre de host. |
| Sólo Chrome en este dispositivo | Caché de host Chrome: cromo://net-internas/#dns | El botón Clear host caché puede no mostrar un mensaje de éxito. Reintentar el sitio. |

DNS es la forma en que tu dispositivo busca la dirección para un nombre de host. Una caché local puede recordar una respuesta antigua o una búsqueda fallida. Limpiar la caché hace que el dispositivo o aplicación deje caer lo que recordaba; el servicio DNS que pide a continuación puede tener su propia respuesta en caché. Es por eso que el rubor no corregirá un error tipográfico, publicar un registro que falta, o traer un sitio web fuera de línea de nuevo.

## Ventanas

### Windows 11 y Windows 10

1. Abre Inicio, busque el programa de órdenes y seleccione Ejecutar como administrador. Si se trata de un ordenador administrado, no deje de lado el indicador de administrador.
2. Ejecute `ipconfig /flushdns` y pulse Intro.
3. Busque con éxito el DNS Resolver Cache. Abre el nombre de host exacto de nuevo y ver si el navegador todavía muestra el mismo error. Si Chrome solo todavía falla, siga los pasos de Chrome a continuación.

La documentación de ipconfig de Microsoft explica que el comando borra entradas en caché, incluyendo entradas negativas (buscaciones fallidas en caché). No cambia la configuración del adaptador, elegir un servidor DNS diferente o borrar las cachés de otros dispositivos. Si su comando muestra un error, no asuma que la caché fue borrada. [\[1\]](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig)

[Imagen: Ejemplo: Windows confirma el color de la caché del solucionador. Pruebe el sitio por separado.]

Ejemplo: Windows confirma el color de la caché del solucionador. Pruebe el sitio por separado.

### Windows 8 y Windows 7

En estas versiones anteriores de Windows, abre Inicio, busque el programa de comandos, haga clic con el botón derecho y seleccione Ejecutar como administrador. Use `ipconfig /flushdns` y busque la confirmación. Reabra el mismo sitio. El comando no arreglará un navegador que ya no puede conectarse a un sitio moderno, y no es una razón para seguir utilizando una versión de Windows en línea no soportado.

## Mac

### macOS con mDNSResponder

Cheque menú Apple → Acerca de este Mac para que sepa qué versión está resolviendo problemas. Si sólo una aplicación falla, deje de usar y vuelva a abrir esa aplicación antes de cambiar cualquier cosa en todo el sistema. Si varias aplicaciones en este Mac no están de acuerdo con otro dispositivo en el mismo Wi-Fi, una comprobación de caché local tiene más sentido.

Si tu Mac utiliza `mDNSResponder` como su solucionador de sistema y tienes acceso a administrador, abre **Terminal** y ejecuta:

```
sudo killall -HUP mDNSResponder
```

La parte `-HUP` importa. Envía una señal al servicio nombrado; no es un comando para forzarlo a salir. El código fuente de resolución de macOS publicado por Apple muestra el controlador de depuración de registros en caché y reiniciar consultas DNS en esa versión. No asuma que todas las versiones anteriores utilizan el mismo servicio. [\[1\]](https://github.com/apple-oss-distributions/mDNSResponder/blob/mDNSResponder-2559.40.32/mDNSMacOSX/daemon.c#L621-L634)

Si Terminal pide tu contraseña, no se hará eco de lo que escribas. Sólo proceder en un Mac que administra. Un retorno silencioso a la solicitud no confirma que el sitio está fijo. Volver a abrir el mismo nombre de host. Si Terminal informa que no se encontró ningún proceso de coincidencia o que no tiene permiso, pare en lugar de probar un nombre de servicio diferente.

### Versiones de macOS anteriores

No asuma que las mismas instrucciones de Terminal se aplican a cada Mac antiguo. Algunas versiones anteriores utilizaron diferentes servicios. Confirme las instrucciones para la versión exacta antes de utilizar un comando de administrador. Para un primer paso de menor riesgo, deje de usar y vuelva a abrir las aplicaciones afectadas, o reinicia el Mac si el problema afecta a varias aplicaciones y puede interrumpir su trabajo. Reintenta el mismo nombre de host antes de cambiar la configuración de DNS.

## Google Chrome

Si otro navegador en el mismo dispositivo abre el sitio, pero Chrome no, empezar con Chrome en lugar de la router.

[Imagen: Google Chrome]

Google Chrome

1. Introduzca cromo://net-internos / #dns en la barra de direcciones de Chrome .
2. Haga clic en Borrar caché de host. Puede no hacer nada visible cuando se hace clic.
3. Abre el mismo nombre de host de nuevo. Si está comparando navegadores, asegúrate de que ambos utilizan el mismo nombre de Host, incluyendo cualquier prefijo `www.`.

La pestaña **Sockets** en cromo://net-internals / #sockets tiene un control de las piscinas de socket Flush separado. Generalmente no lo necesita para limpiar la caché de Chrome. Si aún sospecha que una conexión reutilizada, guardar el trabajo activo del navegador y dejar de fumar y volver a abrir Chrome. La apertura de conexiones puede interrumpir las pestañas en uso. No limpie las cookies, el historial de navegación o las contraseñas guardadas sólo para solucionar problemas con un nombre de host.

En un navegador gestionado, la página interna puede no estar disponible. Si no se abre, comparar con otro navegador y preguntar a su administrador en lugar de cambiar las políticas o instalar una extensión.

## Cuándo se debe eliminar el DNS

DNS también puede estar funcionando cuando un sitio muestra **HTTP 403**, **404** o una advertencia de certificado. Estos son diferentes modos de fallo. Un color de caché no es una razón para evitar una advertencia del navegador. Si un inicio de sesión del router falla en una dirección numérica como [192.168.1.1](https://routeriphub.com/es/ip/192-168-1-1/), la dirección numérica en sí no necesita búsqueda DNS. Comience con las comprobaciones de acceso del router en su lugar. [\[1\]](https://routeriphub.com/es/howto/access-my-router-settings-page/)

[Imagen: Cuándo se debe eliminar el DNS]

Cuándo se debe eliminar el DNS

Las pistas más limpias son un sitio web recientemente movido que todavía se abre en su antiguo servidor en un solo dispositivo, o un nombre de host que solía fallar pero ahora funciona en otro dispositivo. Comprueba la URL exacta primero. Si casi todo falla, ver si el dispositivo tiene acceso a Internet antes de asumir que DNS es la culpa.

| Síntoma | Primera comprobación | Lo que el resultado te dice |
| --- | --- | --- |
| `DNS_PROBE_FINISHED_NXDOMAIN` | Comprueba la ortografía y compare el mismo nombre de host en otro dispositivo. | Si ambos dispositivos fallan, es posible que falte un registro o una respuesta aguas arriba. Es poco probable que los sofocos locales repetidos ayuden. |
| `ERR_NAME_NOT_RESOLVED` | Pruebe la dirección exacta en un segundo navegador. | Si sólo Chrome falla, borrar la caché de Chrome. Si ambos fallan, comparar otro dispositivo antes de cambiar la configuración. |
| `DNS_PROBE_STARTED` no desaparece | Pruebe un sitio de trabajo conocido no relacionado. | Si varios sitios fallan, primero solucione la conexión o el solucionador. El mensaje por sí solo no identifica la causa. |
| `DNS_PROBE_FINISHED_BAD_CONFIG` | Comprueba si se trata de una red de trabajo/VPN o de un dispositivo de inicio con DNS configurado manualmente. | No sobrescriba los ajustes requeridos. En un dispositivo de casa, compare primero con un dispositivo de trabajo. |

## Si el problema continúa

- Sólo este dispositivo falla: Pruebe un segundo navegador y comparar con otro dispositivo en la misma red. Si recientemente cambió una configuración del navegador, comprueba que antes de hacer cambios en todo el router.
- Todo en casa falla Wi-Fi, pero el celular funciona: Comprueba si otros sitios web funcionan en Wi-Fi. Si no funciona, comience con Wi-Fi conectado pero sin Internet. Si reinicia el router, utilice su control de alimentación o desenchufe y vuelva a conectarlo. Espere un breve corte para todos en la red. Espere a que el indicador de Internet vuelva a su estado habitual antes de volver a probar. No presione el botón de fábrica-restablecer, que puede borrar su configuración. [\[1\]](https://routeriphub.com/es/howto/wifi-connected-no-internet-android-iphone/)
- El mismo dominio falla en redes no relacionadas: Si es dueño del dominio, compare las respuestas DNS usando el [Comprobador de Propagación DNS](https://routeriphub.com/tools/dns-propagation/). Un resultado es un punto de comparación, no prueba de lo que tu navegador está usando. Si usted no es dueño del sitio y otros sitios funcionan, el operador del sitio puede tener que arreglar el registro. Cuando un registro acaba de cambiar, un solucionador de aguas arriba puede mantener la respuesta anterior hasta que su vida útil de caché expire. Un flujo local no acortar que esperar.
- El problema sólo ocurre en una VPN o red de trabajo: Pregúntele al administrador de red antes de cambiar DNS o desactivar protecciones requeridas. Algunos nombres de host privados solo se resuelven a través de la conexión aprobada. Para su propio equipo doméstico, revise la guía DNS del router antes de hacer un cambio que afecta a todos. [\[1\]](https://routeriphub.com/es/howto/change-router-dns/)

## FAQs

### ¿Qué es lo que realmente hace la caché DNS?

Elimina las entradas de búsqueda en caché para la capa que se limpia. Windows’ comando despeja la caché de resolución de Windows DNS. Botón de Chrome limpia su caché de host. Ni limpia la caché del servicio DNS o actualizaciones de los registros de un sitio web.

### ¿Cuándo debería tirar mi caché DNS?

Pruébelo cuando un dispositivo o navegador todavía no puede resolver una dirección que funciona en otro lugar, especialmente después de un cambio de nombre de host. Una comparación con otro dispositivo es más útil que el lavado repetido cuando el mismo error aparece en todas partes.

### ¿El lavado de DNS elimina mi historial de navegación o contraseñas guardadas?

No. Los comandos de caché en esta guía no aclaran el historial del navegador, contraseñas guardadas o cookies. No es necesario utilizar el control de navegación de Delete de Chrome.

### ¿Qué significa 'Error exitoso de la Caché Resolver DNS'?

Significa que el comando de caché de Windows se ha completado. No confirma que el nombre de host ahora resuelve o que el sitio web es accesible. Reabrir la dirección para comprobar por separado.

### ¿Por qué necesito limpiar la caché DNS de Chrome por separado de Windows o Mac?

Es posible que no sea necesario. Pruebe la caché de host de Chrome si el problema aparece en Chrome, pero la misma dirección ya funciona en otro navegador, o si el sistema operativo no cambió lo que muestra Chrome.

### ¿Qué pasa si el lavado DNS no corrige mi error de conexión?

Compare el mismo nombre de host en otro navegador, en otro dispositivo, luego en una red diferente. El patrón ayuda a distinguir un navegador, conexión a casa o problema de sitio web. No vuelva a configurar tu router de fábrica para un solo sitio web que falla.

## En resumen

Limpiar la caché donde aparece el problema, luego volver a probar la misma dirección. Si un solo nombre de host falla en varias redes, es poco probable que una caché local de color lo arregle. Si cada sitio falla sólo en su Wi-Fi, solucione los problemas de conexión antes de cambiar DNS.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes Microsoft ipconfig documentation, Apple mDNSResponder source, and Chromium net-internals source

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

- [Ventanas](https://routeriphub.com/es/howto/how-to-flush-dns-cache/#windows-dns-flush)
- [Mac](https://routeriphub.com/es/howto/how-to-flush-dns-cache/#mac-dns-flush)
- [Google Chrome](https://routeriphub.com/es/howto/how-to-flush-dns-cache/#google-chrome-dns-flush)
- [Cuándo se debe eliminar el DNS](https://routeriphub.com/es/howto/how-to-flush-dns-cache/#when-to-flush-dns)
- [Si el problema continúa](https://routeriphub.com/es/howto/how-to-flush-dns-cache/#if-the-problem-continues)
- [FAQs](https://routeriphub.com/es/howto/how-to-flush-dns-cache/#faqs)
- [En resumen](https://routeriphub.com/es/howto/how-to-flush-dns-cache/#bottom-line)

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

- [Port Forwarding Guide →](https://routeriphub.com/es/howto/port-forwarding-gaming-servers/)
- [Change Router DNS →](https://routeriphub.com/es/howto/change-router-dns/)
- [Guest Wi-Fi Setup →](https://routeriphub.com/es/howto/guest-wifi-network-setup/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Ingeniero de soporte de redes • Más de 12 años

Commands and terminology checked against documentation; no physical hardware test is claimed.
