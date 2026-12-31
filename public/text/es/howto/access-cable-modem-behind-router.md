# Cómo acceder a un módem de cable conectado a un router

Canonical HTML: https://routeriphub.com/es/howto/access-cable-modem-behind-router/

Acceso a la red 6 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Cómo acceder a un módem de cable conectado a un router]

Deje el módem de cable conectado a tu router. Si el manual de tu módem lista [192.168.100.1](https://routeriphub.com/es/ip/192-168-100-1/) como su dirección de estado, unirse a su Wi-Fi principal y abrir esa dirección en un navegador. Tu router puede utilizar una dirección de puerta de enlace diferente y aún así le permite llegar al módem.

## Pruebe esto antes de desconectar el router

Siga el cable coaxial redondo desde la pared. En una configuración de dos cajas, va al módem del cable. Un cable Ethernet entonces corre desde el módem al puerto de **Internet** o **WAN** en el router Wi-Fi. Lea el número de modelo en la caja con el cable coaxial.

Si esa misma caja también proporciona su Wi-Fi, es posible que tenga una puerta de enlace combinada. Comprueba las instrucciones de inicio de sesión para su proveedor de Internet primero. Su dirección puede depender de si está funcionando como un router o en modo puente. [\[1\]](https://routeriphub.com/isp/)

Para un módem de cable separado, intenta abrir dos pestañas en el mismo dispositivo. La primera pestaña es una rápida comprobación de que puede llegar al router. Puede saltarse si ya sabe que el router funciona.

1. Conéctese al Wi-Fi principal del router o conecta un ordenador a un puerto LAN en el router.
2. En la primera pestaña, abre la página de configuración del router. Déjala abierta para que puedas comparar las dos pantallas. [\[1\]](https://routeriphub.com/es/howto/access-my-router-settings-page/)
3. En la segunda pestaña, escriba la dirección documentada del módem. Para un NETGEAR CM1000 compatible, los documentos de NETGEAR acceden a través de un router: introduzca `http://192.168.100.1` en la barra de direcciones. [\[1\]](https://kb.netgear.com/000059644/How-do-I-log-in-to-my-NETGEAR-cable-modem/)
4. Comprueba el nombre y modelo del producto. Si ha confirmado que es tu módem y le pide que inicie sesión, utilice las credenciales de administrador del módem.

Por ejemplo, un portátil en `192.168.1.26` puede llegar a tu router en [192.168.1.1](https://routeriphub.com/es/ip/192-168-1-1/) y tu módem de cable en `192.168.100.1`. No es necesario cambiar la dirección del portátil simplemente porque el tercer número difiere.

## ¿Qué muestra cada pestaña?

[Imagen: Cómo acceder a un módem de cable conectado a un router]

| Resultado | Siguiente comprobación |
| --- | --- |
| Configuración del router en una pestaña y información del cable en la otra | Ha llegado a ambos dispositivos. Deje los cables en su lugar. |
| Se abre el router, el módem se apaga | Confirme el modelo exacto del módem y vea si su manual admite el acceso a través de un router. |
| Ambas pestañas muestran el router | Compare las direcciones finales en el navegador. Comprueba si el router utiliza `192.168.100.1`. |
| Ninguna página se abre | Confirma que estás en la red doméstica. Si el router está gestionado por la aplicación, comprueba su estado en la aplicación. |

Si el router ya usa `192.168.100.1`, una solicitud a esa dirección desde la red doméstica puede llegar al propio router. Hay un problema menos evidente si el router utiliza `192.168.100.254` con la máscara de subred `255.255.255.0`. Un ordenador en esa red normalmente espera encontrar la dirección del módem en el lado de casa del router. Da soporte a ambos números para que puedan comprobar si hay superposición.

Deténgase ante una advertencia de certificado inesperada o un acceso desconocido. Confirme el método de conexión documentado del modelo antes de introducir credenciales.

## Dónde encontrar las lecturas del módem

Un módem puede mostrar un formulario de inicio de sesión o llevarlo directamente a su pantalla de estado. El mismo modelo puede comportarse de manera diferente después de una actualización de firmware.

| Modem de cable | Dónde buscar |
| --- | --- |
| NETGEAR CM1000 | Desde **BASIC Home**, elija Conexión de cable para ver el enlace de cable. |
| ARRIS SB8200 | Busque **Conexión**. Algunos firmware anteriores lo abren directamente, mientras que otras versiones le piden que inicie sesión. |

Si está resolviendo problemas con una falla, haga una captura de pantalla antes de reiniciar cualquier cosa. Para ayudar a interpretar los campos, consulte nuestra guía de señales de módem 192.168.100.1. El reloj de registro del módem puede diferir de su hora local. [\[1\]](https://routeriphub.com/es/howto/check-modem-signal-levels/)

| Información a guardar | Qué comparar |
| --- | --- |
| Bloqueo de canal de corriente descendente, potencia y relación señal-ruido | Los mismos canales durante el servicio normal y durante la deserción |
| Estado del canal ascendente y transmisión de energía | Qué canales permanecen en uso cuando la conexión se cae |
| Registro de eventos, si está disponible | Mensajes que se repiten cerca del tiempo de interrupción |

Si necesita compartir una captura de pantalla públicamente, ocultar números de serie, direcciones MAC y direcciones IP públicas. Para un corte en todo el hogar, también comprueba el tiempo de funcionamiento del sistema de tu router antes de desenchufarlo. Esa lectura ayuda a distinguir un reinicio del router de una pérdida de servicio de cable. [\[1\]](https://routeriphub.com/es/howto/router-keeps-restarting/)

## ¿Enchufará la ayuda al router?

[Imagen: Cómo acceder a un módem de cable conectado a un router]

Antes de desconectar el módem, comprueba el acceso a través de una conexión por cable al router. Deje el cable Ethernet entre el módem y el router conectado. Conecta un portátil a un puerto LAN en el router, no su puerto de Internet o WAN. Apagar temporalmente el Wi-Fi del portátil y volver a probar la dirección documentada del módem.

Si se abre la página del módem, recolecte las lecturas allí. Comprueba si el dispositivo inalámbrico se ha conectado a una red Wi-Fi de invitados u otra red que restrinja el acceso a dispositivos locales. No hay necesidad de debilitar el aislamiento de los invitados sólo para abrir la página de estado. [\[1\]](https://routeriphub.com/es/howto/guest-wifi-network-setup/)

Si la página todavía se apaga, comprueba las instrucciones del modelo antes de pasar a la prueba de modem directo a continuación. Restaurar el Wi-Fi del portátil después de la comprobación.

## ¿Cuándo vale la pena una prueba directa de Ethernet?

Utilice una conexión directa cuando la documentación del módem lo recomienda y todavía no puede abrir la página a través del router. Desconectar el router puede llevar a toda la casa fuera de línea. Si alguien está en una llamada, guardar la prueba para más tarde.

1. Guarde las instrucciones del módem para su uso fuera de línea. Fotografíe las conexiones de cable y note cualquier configuración de Ethernet personalizada en el ordenador.
2. Siga las instrucciones para el puerto Ethernet de su modelo. Mantenga el cortafuegos del ordenador encendido y apague su Wi-Fi para que sepa qué conexión está probando. No deshabilite el firewall ni active el uso compartido de archivos para esta prueba; un ordenador directamente conectado puede tener una dirección de Internet pública.
3. Abre la dirección de estado documentada. Si el fabricante solicita una IP manual temporal, siga el procedimiento para ese modelo y registre el resultado.
4. Restaurar la configuración original de la red del ordenador, volver a conectar el cable WAN del router y encender Wi-Fi de nuevo. Comprueba que un dispositivo en el Wi-Fi casero puede cargar un nuevo sitio web.

ARRIS documenta una solución de página de estado específica para varios módems SURFboard. Incluye restaurar el direccionamiento automático después en computadoras que normalmente usan DHCP. Evite cambiar la configuración de Internet de un router que funciona solo para leer una tabla de señales. [\[1\]](https://arris.my.salesforce-sites.com/consumers/articles/Knowledge/Workaround-Accessing-the-Cable-Modem-Status-Page/)

## Preguntas frecuentes

### ¿Puedo comprobar el módem mientras internet está caído?

A menudo, sí. El módem puede mostrar diagnósticos locales mientras está tratando de volver a conectarse con el proveedor. Si está utilizando un teléfono, mantenerlo en el Wi-Fi principal. Si el módem se está reiniciando, espere a que sus luces se asienten antes de intentarlo de nuevo.

### ¿Puedo utilizar un puerto Ethernet de repuesto en mi módem?

Verifica las instrucciones del modelo. ARRIS documenta un procedimiento de diagnóstico de segundo puerto para el SB8200 y otros modelos. Un enchufe Ethernet de repuesto por sí solo no garantiza una segunda conexión a Internet. Su proveedor controla cuántos dispositivos pueden recibir direcciones de Internet.

### ¿Qué debo decirle a mi proveedor si la página todavía no se abre?

Dé soporte al modelo de módem, la dirección que intentó y si funcionó sobre Ethernet directo. Mencione si la página del router se abrió al mismo tiempo. Pregunte si su firmware permite el acceso local al estado y si el soporte puede comprobar el historial de señales alrededor de su corte.

*Referencia independiente RouterIPHub. Esta guía utiliza documentación de soporte del fabricante y una red de dos dispositivos ejemplo, no una prueba de hardware práctica.*

*Comprobado con documentación oficial de soporte. Las fotos son guías visuales generadas para los pasos documentados; no se reclaman pruebas de dispositivos de control o resultados medidos.*

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes ARRIS and NETGEAR support documentation

Actualizado 27 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [Pruebe esto antes de desconectar el router](https://routeriphub.com/es/howto/access-cable-modem-behind-router/#try-this-before-unplugging-the-router)
- [¿Qué muestra cada pestaña?](https://routeriphub.com/es/howto/access-cable-modem-behind-router/#what-does-each-tab-show)
- [Dónde encontrar las lecturas del módem](https://routeriphub.com/es/howto/access-cable-modem-behind-router/#where-to-find-the-modem-readings)
- [¿Enchufará la ayuda al router?](https://routeriphub.com/es/howto/access-cable-modem-behind-router/#will-plugging-into-the-router-help)
- [¿Cuándo vale la pena una prueba directa de Ethernet?](https://routeriphub.com/es/howto/access-cable-modem-behind-router/#when-is-a-direct-ethernet-test-worth-it)
- [Preguntas frecuentes](https://routeriphub.com/es/howto/access-cable-modem-behind-router/#frequently-asked-questions)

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

- [Qué hacer si 192.168.0.1 abre la página de otro router →](https://routeriphub.com/es/howto/192-168-0-1-opens-wrong-router/)
- [Cómo abrir 192.168.1.1 desde el teléfono →](https://routeriphub.com/es/howto/open-192-168-1-1-on-phone/)
- [Qué hacer si Synology QuickConnect no funciona →](https://routeriphub.com/es/howto/synology-quickconnect-not-working/)
