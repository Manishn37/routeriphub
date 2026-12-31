# Cómo reducir la latencia al subir archivos

Canonical HTML: https://routeriphub.com/es/howto/internet-lags-when-uploading/

Wi-Fi y redes mesh 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Cómo reducir la latencia al subir archivos]

Si su Internet se retrasa cuando sube archivos, ejecute una prueba de bufferbloat y compare el ping inactivo con el ping durante una carga. Bufferbloat es un retraso adicional causado por paquetes que se acumulan en una cola. Si ping se dispara en Ethernet y se cae cuando la carga se detiene, intenta limitar la tasa de carga de la aplicación primero.

## Cómo realizar una prueba de bufferbloat y leer los resultados

1. Pausa otras grandes transferencias. Detenga copias de seguridad, actualizaciones de juegos y transferencias de archivos donde pueda. Deja que cualquiera que utilice la conexión sepa: la prueba puede interrumpir brevemente llamadas o juegos. Si está en un plan medido, recuerde que transfiere datos de ambas maneras.
2. Conectar al router principal. Conectar un portátil a un puerto LAN en el router principal en lugar de en un satélite de malla o extensor. Apagar Wi-Fi en el portátil brevemente por lo que utiliza el cable. Si su velocidad por cable se eleva inesperadamente cerca de 95 Mbps en un plan más rápido, comprueba la velocidad de enlace Ethernet antes de utilizar esa ejecución para establecer un límite de velocidad del router. Si sólo tiene Wi-Fi, comience cerca del router principal y tenga en cuenta que el resultado es inalámbrico. [\[1\]](https://routeriphub.com/es/howto/ethernet-stuck-at-100-mbps/)
3. Grabe los tres números de latencia. Ejecute la prueba de Waveform búferbloat. Mantenga su pestaña delante y cierra cualquier pestaña pesada. Nota de latencia descargada, el retraso adicional durante la descarga y carga, y las tasas de descarga y carga medidas. Mantenga los números incluso si la herramienta le da un grado de letra. Un signo más significa retraso añadido, no el total. [\[1\]](https://www.waveform.com/tools/bufferbloat)
4. Vea si el patrón se repite. Ejecute la misma prueba de nuevo. Luego compare con su configuración normal, cambiando una cosa a la vez. Un pico puede ser ruido; busque un salto que se alinea repetidamente con una conexión ocupada.

## Lea los resultados de la carga y descarga por separado

Digamos que su latencia inactiva es de 23 ms y la herramienta muestra +117 ms durante la carga. Eso es aproximadamente 140 ms mientras se carga. Si la descarga añade sólo 5 ms, el retraso adicional es mayormente en la carga. Estos son números de muestra para mostrar cómo leer el informe, no un umbral de paso/fracaso.

| Lo que ves | Qué hacer a continuación |
| --- | --- |
| El tiempo de espera es constante; subir añade retraso sobre Ethernet | Pausa la copia de seguridad que desencadena el problema, o tapa su tasa de carga. Reprueba antes de comprar equipo. |
| Descarga añade retraso, pero la carga no | Comprueba las descargas grandes y las actualizaciones del juego primero. Si intenta configurar el tráfico del router, afinar el lado de descarga. |
| Sólo Wi-Fi muestra el pico | Repita cerca del router principal. Si mejora allí, comprueba la señal, interferencia o la conexión de malla antes de cambiar la configuración de Internet. |
| Latencia inmóvil se mantiene alta o inestable sobre Ethernet con transferencias pausadas | Pruebe otro punto final de prueba cercano. Si persiste en todos los puntos finales y dispositivos, registre el tiempo y pida a tu ISP que investigue. |

Un gran aumento bajo carga es consistente con paquetes esperando en una cola en algún lugar a lo largo de la ruta. La prueba no puede decirle si esa cola está en tu router, el módem o el equipo del proveedor. Una buena velocidad de descarga no lo descarta. Los megabits por segundo miden la cantidad de datos que se mueven; los milisegundos miden el tiempo que tarda una respuesta.

## Una carga te da un experimento más barato

Si una aplicación de respaldo o sincronización activa el desfase de manera fiable, comience allí. Pausa la transferencia y vea si la llamada o el juego se recupera. Reanuda con una tapa de carga si la aplicación lo admite, o programa el trabajo fuera de llamadas.

[Imagen: Una carga te da un experimento más barato]

Una carga te da un experimento más barato

Comprobar las unidades. Una aplicación de respaldo puede pedir megabytes por segundo (MB/s), mientras que la prueba informa megabits por segundo (Mbps). En una conexión que mide repetidamente alrededor de 16 Mbps de carga, un límite de aplicación de **1 MB/s** limita esa aplicación a unos **8 Mbps**. Es un ejemplo conservador, no un entorno que cada hogar debería usar.

La copia de seguridad terminará más tarde, pero otros dispositivos tienen más espacio. Se espera un mejor resultado con la copia de seguridad pausada. Para ver si la tapa ayudó, repita la llamada original o el juego mientras la carga con tapa todavía está en ejecución.

## Pruebe la gestión inteligente de colas si varios dispositivos lo causan

En un router que administra, busque Smart Queue Management (SQM) o una función documentada de configuración de ancho de banda. Si no sabe cómo iniciar sesión, encuentre la página de configuración del router antes de buscar el control. Algunos productos lo ponen bajo QoS, pero un dispositivo-prioridad de alternar por sí solo no le dice si puede controlar las colas. CAKE y FQ-CoDel son nombres que puede ver en el firmware que soporta SQM. [\[1\]](https://routeriphub.com/es/howto/access-my-router-settings-page/)

[Imagen: Pruebe la gestión inteligente de colas si varios dispositivos lo causan]

Pruebe la gestión inteligente de colas si varios dispositivos lo causan

Anote sus configuraciones antiguas. Si tu router pide tarifas de carga y descarga, utilice las velocidades de tu conexión pueden sostener, no los números en el plan. Siguiendo las instrucciones del router, iniciar la dirección afectada un poco por debajo de la tasa de medición repetible. Esto permite que el router gestionar una cola a una velocidad ligeramente inferior a la capacidad del enlace. Para una conexión cuya velocidad varía, medir cuando el problema suele ocurrir en lugar de sintonizar con el resultado más rápido. La guía SQM del Proyecto Bufferbloat explica el cambio de configuración. [\[1\]](https://www.bufferbloat.net/projects/bloat/wiki/What_can_I_do_about_Bufferbloat/)

Ejecute la misma prueba cableada de nuevo. Busque menos retraso añadido sin perder más rendimiento que el que puede vivir. Si la velocidad disminuye bruscamente y la latencia apenas cambia, restaurar los ajustes antiguos. Comprueba si su modelo puede dar forma al tráfico a su velocidad de enlace, y si otros dispositivos se conectan directamente a la pasarela ISP y evitan que el router haga la configuración. Si tu ISP bloquea esos ajustes, apéguese a los límites de la aplicación primero. No hay necesidad de restablecer la puerta de entrada o cambiar su modo de funcionamiento para ejecutar esta prueba.

## ¿Y si la prueba se ve bien, pero la llamada sigue congelada?

Ejecutar en el momento en que el problema suele ocurrir y en el dispositivo que deja caer la llamada. Si el resultado por cable se mantiene estable, pero su portátil lucha arriba, comparar Wi-Fi en dos ubicaciones. Si solo una llamada o servicio de juego se comporta mal, pruebe otro servicio en la misma conexión antes de cambiar toda la red. [\[1\]](https://routeriphub.com/es/howto/wifi-slow-in-one-room/)

Si contactas con tu ISP, dales latencia ociosa y cargada, tasas de carga y descarga, hora del día, y si la prueba se ha realizado sobre Ethernet. “Cada carga añade retraso en dos dispositivos cableados” les da un punto de partida más claro que “mi Internet es lento”.

### ¿Puede cambiar DNS fijar bufferbloat?

No acortará la cola de paquetes que se construye durante una carga. Un servicio DNS diferente puede cambiar la rapidez con que se busca un nombre de sitio, pero no se arreglará un salto repetible entre latencia ociosa y latencia bajo carga.

### ¿Necesito un plan de internet más rápido?

Intenta tapar la carga o configurar la conexión primero. Un plan con más capacidad de carga puede ayudar si el hogar necesita regularmente más ancho de banda al mismo tiempo, pero el tráfico todavía puede hacer cola cuando una conexión está llena.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes Waveform and the Bufferbloat Project

Actualizado 21 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [Cómo realizar una prueba de bufferbloat y leer los resultados](https://routeriphub.com/es/howto/internet-lags-when-uploading/#how-to-run-a-bufferbloat-test-and-read-the-results)
- [Lea los resultados de la carga y descarga por separado](https://routeriphub.com/es/howto/internet-lags-when-uploading/#read-the-upload-and-download-results-separately)
- [Una carga te da un experimento más barato](https://routeriphub.com/es/howto/internet-lags-when-uploading/#one-upload-gives-you-a-cheaper-experiment)
- [Pruebe la gestión inteligente de colas si varios dispositivos lo causan](https://routeriphub.com/es/howto/internet-lags-when-uploading/#try-smart-queue-management-if-several-devices-cause-it)
- [¿Y si la prueba se ve bien, pero la llamada sigue congelada?](https://routeriphub.com/es/howto/internet-lags-when-uploading/#what-if-the-test-looks-fine-but-the-call-still-freezes)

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

- [Deco Ethernet Backhaul →](https://routeriphub.com/es/howto/tp-link-deco-ethernet-backhaul/)
- [Wi-Fi Slow in One Room →](https://routeriphub.com/es/howto/wifi-slow-in-one-room/)
- [Ethernet Link Speed →](https://routeriphub.com/es/howto/ethernet-stuck-at-100-mbps/)
