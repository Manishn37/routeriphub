# Cómo volver a conectar una impresora HP después de cambiar de router

Canonical HTML: https://routeriphub.com/es/howto/hp-printer-offline-after-router-change/

Wi-Fi y redes mesh 6 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Comprueba la red antes de reinstalar la impresora.]

Comprueba la red antes de reinstalar la impresora.

Si la impresora HP muestra **Offline** después de un cambio de router, imprima un informe de red y compare su nombre Wi-Fi con el que usa tu computadora. Si la impresora todavía lista la red antigua, vuelva a conectarla. Si ambos nombres coinciden, comprueba si otro dispositivo puede imprimir antes de reinstalar algo.

Una luz Wi-Fi azul constante puede ser engañosa. La impresora puede haberse unido a la red de invitados, o su portátil puede estar enviando trabajos a una dirección del antiguo router asignado.

## Imprima el informe que muestra dónde se conecta la impresora HP

Cargar papel plano y buscar Página de configuración de red o informe de prueba de red inalámbrica en el menú Informes o Wireless de la impresora. En una HP DeskJet 2800, 4200 o 4900 series, presione los botones Wireless e **Información** juntos. Ambos informes deben imprimirse. [\[1\]](https://support.hp.com/in-en/document/ish_8725901-8725948-16)

Otros modelos utilizan diferentes botones. Busque las instrucciones de informe de su modelo antes de mantener pulsadas las teclas. Algunos botones más largos cambian la configuración de red de la impresora.

### Tres líneas para leer en el informe

Supongamos que su portátil está en **MapleHome**. Aquí está cómo leer un informe de ejemplo de la impresora. Los nombres de la red son ficticios.

[Imagen: Compare la dirección SSID e IPv4 con la red actual de tu ordenador. Los valores mostrados coinciden con el ejemplo ficticio anterior.]

Compare la dirección SSID e IPv4 con la red actual de tu ordenador. Las lecturas de tu equipo pueden ser diferentes.

| Campo del informe | Lo que el ejemplo te dice |
| --- | --- |
| Estado de conexión — Conectado | La impresora se unió a una red Wi-Fi. Todavía tiene que comprobar cuál. |
| Nombre de la red (SSID) — MapleHome-Guest | La impresora se unió a la red de invitados. Un ajuste de aislamiento de invitados podría evitar que el portátil llegue a ella. |
| Dirección IPv4 — [192.168.1.2](https://routeriphub.com/es/ip/192-168-1-2/) | La impresora tiene una dirección local. Puede cambiar cuando se mueve la impresora a la red principal. |

Aquí, la primera solución es mover la impresora a **MapleHome**. Deje la configuración de aislamiento de la red de invitados en su lugar. Imprima un nuevo informe después para que esté trabajando con la dirección actual. [\[1\]](https://routeriphub.com/es/howto/guest-wifi-network-setup/)

Si el informe dice Desconectado, mire el primer elemento fallido en los resultados de prueba inalámbricos. Una impresora que no puede encontrar la red necesita una comprobación diferente de la que lo encuentra pero rechaza la contraseña. [\[1\]](https://support.hp.com/us-en/document/ish_1997043-2952612-16)

## Reconectar la impresora al nuevo router

Utilice el nombre y contraseña Wi-Fi que funcionan en tu teléfono o portátil hoy. Si ha cambiado los detalles de Wi-Fi durante la instalación, la contraseña en la etiqueta adhesiva del nuevo router puede estar ya fuera de fecha. [\[1\]](https://routeriphub.com/es/howto/change-wifi-password/)

[Imagen: En impresoras equipadas con Ethernet, conecta el cable a un puerto LAN, no al puerto WAN.]

En impresoras equipadas con Ethernet, conecta el cable a un puerto LAN, no al puerto WAN.

| Su impresora tiene | Cómo reconectar |
| --- | --- |
| Una pantalla táctil con asistente de configuración inalámbrico | Si la impresora todavía conserva la red antigua, siga los pasos específicos del modelo de HP para restaurar la **configuración** de red primero. A continuación, abre Configuración, Red o Wireless y seleccione Asistente de configuración inalámbrica, seleccione el nombre principal de Wi-Fi e introduzca su contraseña. |
| Botones y una pequeña pantalla, o sin pantalla | Siga las instrucciones de configuración de HP para el modelo exacto. Abre la aplicación HP y utilice la opción para agregar o configurar una impresora dentro de las dos horas siguientes a la restauración del modo de configuración Wi-Fi. |
| Un cable Ethernet al viejo router | Mueva el cable a un puerto LAN en el nuevo router. Comprueba la sección de red cableada del informe nuevo. |

Las instrucciones de cambio de router de HP cubren los diferentes paneles de control. Si la impresora no puede ver su nuevo Wi-Fi, comprueba qué bandas soporta el modelo. Una impresora de 2,4 GHz necesita esa banda disponible, incluso si su portátil está utilizando 5 GHz. [\[1\]](https://support.hp.com/hk-en/document/ish_1736500-1626554-16)

Una red que comienza con DIRECT- y que contiene HP es generalmente la conexión Wi-Fi Direct de la impresora. Puede imprimir de esa manera sin utilizar el router. Para esta prueba, vuelva a poner el portátil en su Wi-Fi casero para que pueda saber si la impresión de red ordinaria funciona.

## El nombre Wi-Fi coincide, pero el ordenador todavía dice Offline

Intenta imprimir un documento corto desde otro dispositivo en la misma red doméstica. Si tu impresora admite AirPrint, un iPhone en ese Wi-Fi puede hacer la prueba. Comprueba que el documento realmente sale.

| Resultado | Siguiente comprobación |
| --- | --- |
| El teléfono imprime, pero el portátil no puede | Inspeccione la impresora seleccionada del portátil y la cola de impresión. Deje la impresora conectada. |
| Ninguno de los dos dispositivos encuentra la impresora | Comprueba el aislamiento de invitados o dispositivos. Compare la dirección actual de la impresora con la lista de dispositivos en la configuración del router. [\[1\]](https://routeriphub.com/es/howto/access-my-router-settings-page/) |
| La impresora aparece dos veces | Envía una sola página a la entrada recién descubierta. Mantén la anterior hasta que sepas qué entrada funciona. |

### En Windows 11

[Imagen: Seleccione tu impresora y luego seleccione Abrir cola de impresión. Los detalles del menú varían según la versión de Windows.]

Seleccione tu impresora y luego seleccione Abrir cola de impresión. Los detalles del menú varían según la versión de Windows.

1. Abre Configuración → Bluetooth y dispositivos → Impresoras y escáneres. Seleccione la impresora HP y abre su cola de impresión.
2. Busque un documento estancado. Cancele sólo su propio trabajo atascado si ya no lo necesita. Comprueba si hay copias anteriores antes de enviar otro.
3. Si la cola permanece sin conexión, ejecute el solucionador de problemas de la impresora en Obtener ayuda. En Impresoras y escáneres, utilice Agregar dispositivo para buscar la impresora en su dirección actual.

Una impresora añadida manualmente por IP puede mantener su antigua dirección en Windows después de un intercambio de router. Si Windows encuentra una entrada de trabajo para el mismo modelo, imprima de ella antes de decidir si eliminar la entrada de la impresora antigua. Una vez que la impresión funcione, considere reservar la IP actual de la impresora en el router. [\[1\]](https://support.microsoft.com/en-us/windows/hardware/printer/troubleshooting-offline-printer-problems-in-windows) [\[2\]](https://routeriphub.com/es/howto/reserve-ip-address-on-router/)

### En una Mac

Abre el centro de impresión y seleccione la impresora. Si la cola se detiene, seleccione Reanudar. Si la impresora no está disponible, abre Configuración del sistema → Impresoras y escáneres y busque la impresora actual en Añadir impresora, escáner o fax.

## Confirme la corrección desde el ordenador que falló

Abre un documento de una página en el portátil original, seleccione la impresora HP por su nombre e imprima una copia. Una vez que salga, comprueba que el trabajo desaparece de la cola. El informe impreso desde los propios botones de la impresora nunca probó esta última parte de la conexión.

## Preguntas frecuentes

### ¿Puedo usar mi antiguo nombre de Wi-Fi y contraseña en el nuevo router?

Sí, si controla la red y la contraseña anterior sigue siendo segura. Los dispositivos pueden reconectarse cuando el nombre, la contraseña y el modo de seguridad son compatibles. Si la impresora es el único dispositivo que queda sin conexión, reconectar sólo la impresora es generalmente menos perturbador.

### ¿Mi portátil necesita utilizar 2,4 GHz también?

Por lo general no. Un portátil en 5 GHz puede llegar a una impresora en 2,4 GHz cuando el router conecta ambas bandas a la misma red local. Comprueba el aislamiento de los huéspedes si los dispositivos pueden ponerse en línea, pero no se pueden encontrar entre sí.

### ¿Debo restablecer la impresora HP de fábrica?

Comience con el modo de configuración Wi-Fi de la impresora si necesita nuevos detalles de red. Un restablecimiento completo puede borrar preferencias no relacionadas. Si otro dispositivo puede imprimir a través de su nuevo router, trabaje en la entrada de la impresora del equipo afectado y cola primero.

*Comprobado contra la documentación de HP, Microsoft y Apple el 23 de diciembre de 2026. El informe de red es un ejemplo trabajado. No se probó ninguna impresora.*

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes HP, Microsoft and Apple support documentation

Actualizado 23 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [Imprima el informe que muestra dónde se conecta la impresora HP](https://routeriphub.com/es/howto/hp-printer-offline-after-router-change/#print-the-report-that-shows-where-your-hp-printer-connected)
- [Reconectar la impresora al nuevo router](https://routeriphub.com/es/howto/hp-printer-offline-after-router-change/#reconnect-the-printer-to-the-new-router)
- [El nombre Wi-Fi coincide, pero el ordenador todavía dice Offline](https://routeriphub.com/es/howto/hp-printer-offline-after-router-change/#the-wi-fi-name-matches-but-the-computer-still-says-offline)
- [Confirme la corrección desde el ordenador que falló](https://routeriphub.com/es/howto/hp-printer-offline-after-router-change/#confirm-the-fix-from-the-computer-that-failed)
- [Preguntas frecuentes](https://routeriphub.com/es/howto/hp-printer-offline-after-router-change/#frequently-asked-questions)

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

- [Por qué tu cámara Tapo funciona con Wi-Fi pero no con datos móviles →](https://routeriphub.com/es/howto/tapo-camera-wifi-not-mobile-data/)
- [Qué hacer si Android Auto solo funciona por USB →](https://routeriphub.com/es/howto/android-auto-works-usb-not-wireless/)
- [Cómo evitar las pausas de carga en IPTV →](https://routeriphub.com/es/howto/iptv-keeps-buffering/)
