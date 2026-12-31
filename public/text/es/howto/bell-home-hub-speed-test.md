# Cómo medir la velocidad de conexión en Bell Home Hub

Canonical HTML: https://routeriphub.com/es/howto/bell-home-hub-speed-test/

Solución de problemas 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Abre [192.168.2.1](https://routeriphub.com/es/ip/192-168-2-1/) desde tu red de Bell home, seleccione Prueba de velocidad e introduzca la contraseña de administrador del módem si se le solicita. La prueba integrada mide la conexión que llega al módem. Compáralo con una prueba separada en tu teléfono o computadora para ver dónde baja la velocidad.

[Imagen: Buscar prueba de velocidad en el tablero de módem; la disposición de la pantalla varía según el modelo.]

Buscar prueba de velocidad en el tablero de módem; la disposición de la pantalla varía según el modelo.

Antes de empezar, hágale saber a todos en el hogar. Bell advierte que seleccionar Bloquear toda la actividad de la red local y confirmar la prueba puede interrumpir Internet, teléfono y servicio de televisión, incluyendo los programas que se graban. Espere hasta que las llamadas, grabaciones, subidas y otras sesiones puedan pausarse con seguridad.

## Ejecutar la prueba desde el módem

1. Conecta un teléfono o computadora al principal Wi-Fi del módem Bell o a un puerto LAN. Si un router separado proporciona Wi-Fi, conéctese directamente a la unidad Bell para esta comprobación.
2. En la barra de direcciones del navegador, introduzca `bell.ca/mymodem` o la dirección local documentada del módem, `192.168.2.1`. Confirme el panel de mando de Bell antes de introducir su contraseña.
3. En el panel de mandos Bell, seleccione Prueba de velocidad. Introduzca la contraseña del administrador del módem si se le pregunta.
4. Para realizar una prueba con otro tráfico doméstico pausado, seleccione Bloquear toda la actividad de la red local cuando se ofrezca. Seleccione Iniciar la prueba, leer el aviso de interrupción y seleccione Continuar cuando esté listo.
5. Espere el resultado. Guarde las lecturas de descarga y carga con el tiempo. Confirme que el acceso normal a Internet se reanuda antes de ejecutar una segunda prueba.

### ¿Dónde puedo encontrar la contraseña del administrador de Bell?

Utilice la contraseña de administrador que ha establecido si la ha cambiado. Para un módem sin cambios, la guía de administración de módems actual de Bell lista estos lugares para comprobar. [\[1\]](https://support.bell.ca/internet/connection-help/how_to_use_modem_gui)

| Equipo de campana | Dónde buscar |
| --- | --- |
| Home Hub 3000 | Número de serie en la etiqueta trasera |
| Home Hub 4000, Giga Hub o Giga Hub 2.0 | Utilice las flechas en la pantalla del módem, seleccione Gestión del módem y pulse Aceptar. |

Si aparece otro router en tu navegador, comprueba qué puerta de enlace está utilizando. Abrir el tablero local es posible durante algunos cortes, pero el módem todavía necesita una conexión de trabajo a Bell para completar una prueba de velocidad de Internet. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/)

[Imagen: Los modelos compatibles pueden iniciar la prueba desde la pantalla frontal. Comprueba primero la advertencia de interrupción del servicio.]

Los modelos compatibles pueden iniciar la prueba desde la pantalla frontal. Comprueba primero la advertencia de interrupción del servicio.

### Ejecutar la prueba sin abrir el tablero de instrumentos

En el Home Hub 4000, Giga Hub y Giga Hub 2.0, también puede comenzar desde la pantalla del módem. En un momento en que el servicio puede pausar con seguridad, utilice la flecha hacia abajo para encontrar la velocidad de prueba de Internet, presione Aceptar y espere hasta que aparezcan los resultados. Note las lecturas antes de salir de la pantalla.

[Imagen: La prueba de dispositivo independiente incluye el cable y el ordenador, en lugar de sólo la conexión al módem.]

La prueba de dispositivo independiente incluye el cable y el ordenador, en lugar de sólo la conexión al módem.

## Comparar el resultado del módem con un dispositivo

Ejecute las siguientes pruebas de una en una. Comience cerca del módem, luego lleve el mismo dispositivo a la habitación donde se da cuenta del problema. Utilice el mismo servicio de prueba en ambas ubicaciones y registre las unidades en Mbps.

| Ensayo | Lo que mide |
| --- | --- |
| Prueba de la base de datos | Servicio que llega al módem |
| Computadora conectada por Ethernet | Servicio a través del cable, puerto y ordenador |
| Teléfono junto al módem | Rendimiento de Wi-Fi a corto alcance |
| El mismo teléfono en la sala de problemas | Lo que cambia con distancia, paredes o una conexión de malla diferente |

Un resultado de módem rápido y un resultado de teléfono más lento pueden ser precisos. La prueba de tu teléfono incluye la conexión inalámbrica entre el teléfono y la red. La guía de velocidad del dispositivo de Bell explica cómo comprobar el rendimiento en el dispositivo afectado por separado. [\[1\]](https://support.bell.ca/internet/connection-help/optimize_device_speeds)

## Lo que la comparación te dice

| Patrón | Siguiente paso |
| --- | --- |
| El resultado del módem está cerca de su plan, pero una habitación es lenta | Ejecute el control de Wi-Fi de dos ubicaciones y comprueba qué punto de acceso sirve esa habitación. [\[1\]](https://routeriphub.com/es/howto/wifi-slow-in-one-room/) |
| Los resultados de cableado se detienen repetidamente cerca de 100 Mbps en un plan más rápido | Comprueba la velocidad de enlace Ethernet y pruebe otro cable o puerto. [\[1\]](https://routeriphub.com/es/howto/ethernet-stuck-at-100-mbps/) |
| Los resultados del módem y del dispositivo caen por la noche | Repite la prueba de módem en un momento más tranquilo. Mantén la comparación de desaceleración de la noche para el soporte de Bell. [\[1\]](https://routeriphub.com/es/howto/why-is-my-internet-slow-at-night/) |

### ¿Debo reiniciar el módem antes de probar?

Tome la primera lectura mientras la desaceleración está sucediendo. Un reinicio puede cambiar temporalmente los síntomas. Si Bell le pide que reinicia, mantenga ambos resultados y registre cuando reinicia para que el soporte pueda comparar los dos.

Las rutas del menú fueron verificadas con las instrucciones del módem publicado de Bell. No se reportan resultados de pruebas de velocidad.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes Bell modem and device-speed support documentation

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

- [Ejecutar la prueba desde el módem](https://routeriphub.com/es/howto/bell-home-hub-speed-test/#run-the-test-from-the-modem)
- [Comparar el resultado del módem con un dispositivo](https://routeriphub.com/es/howto/bell-home-hub-speed-test/#compare-the-modem-result-with-one-device)
- [Lo que la comparación te dice](https://routeriphub.com/es/howto/bell-home-hub-speed-test/#what-the-comparison-tells-you)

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

- [TP-Link Powerline Not Pairing →](https://routeriphub.com/es/howto/tp-link-powerline-adapters-not-pairing/)
- [Fix Jio AirFiber Internet →](https://routeriphub.com/es/howto/jio-airfiber-connected-no-internet/)
- [Cómo acceder a la configuración de un router de fibra Huawei →](https://routeriphub.com/es/howto/access-huawei-fiber-router-settings/)
