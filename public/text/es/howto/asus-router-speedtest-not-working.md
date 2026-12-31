# Cómo solucionar problemas con la prueba de velocidad del router ASUS

Canonical HTML: https://routeriphub.com/es/howto/asus-router-speedtest-not-working/

Wi-Fi y redes mesh 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Cuando la prueba de router incorporada falle, comprueba si una prueba de velocidad independiente sigue funcionando.]

Cuando la prueba de router incorporada falle, comprueba si una prueba de velocidad independiente sigue funcionando.

Si el Speedtest de tu router ASUS no se iniciará, pero los sitios web se cargan normalmente, comprueba el estado de soporte de tu modelo antes de restablecer el router. El 1 de octubre de 2026, ASUS suspendió la prueba incorporada en routers al final de su vida útil y comenzó a requerir firmware compatible en modelos compatibles. El cambio no afecta a la conexión Wi-Fi o a Internet.

## Comprobar qué prueba está fallando

Conecta tu teléfono a la Wi-Fi de tu router ASUS y apague los datos móviles para esta comprobación. Abre un nuevo sitio web. Si varios sitios no se cargan en dos dispositivos, comprueba la conexión a Internet del router y los avisos de interrupción de su proveedor primero.

Si la navegación funciona, ejecutar el Speedtest de Ookla en el navegador de tu teléfono. A continuación, intenta **Internet Speed** en la aplicación de router ASUS. La primera prueba incluye la conexión Wi-Fi a tu teléfono. La segunda se ejecuta en el router en sí.

| Donde se inicia el examen | Lo que mide |
| --- | --- |
| ASUS Router appSettings → QoS → Velocidad de Internet → Ir | Desde el router hasta el servidor de prueba |
| Configuración del router en un navegadorCuadro de control adaptado → Velocidad de Internet → Ir | Desde el router hasta el servidor de prueba |
| Un sitio web de prueba de velocidad en el navegador de tu teléfono | Desde tu teléfono hasta el servidor, incluido el enlace Wi-Fi |

Para la interfaz web, inicia sesión en la dirección de enlace actual de tu router. En muchas redes ASUS es [192.168.50.1](https://routeriphub.com/es/ip/192-168-50-1/). Si esa página no se abre, encuentra la dirección que tu dispositivo está usando. [\[1\]](https://routeriphub.com/es/howto/access-my-router-settings-page/)

Si sólo falla la aplicación, deje la configuración del router en paz. Actualiza la aplicación ASUS Router, reabrala y asegúrate de que ha seleccionado el mismo router. Encienda los datos móviles de nuevo después de la comparación.

## ¿Su modelo ASUS aún soporta Speedtest?

Copie el modelo completo y la revisión de hardware de la etiqueta. Abre el aviso de servicio ASUS Speedtest y siga el enlace Lista de **pro**ductos de fin de vida. Coincida con el nombre completo, incluyendo Pro o **V2**, y comprueba las restricciones regionales. [\[1\]](https://www.asus.com/us/support/faq/1057454/)

| Lo que encuentres | Qué hacer |
| --- | --- |
| La entrada de fin de vida cubre tu router | Ejecute una prueba de velocidad en un ordenador conectado por Ethernet. Comprueba si tu router todavía recibe actualizaciones de seguridad. [\[1\]](https://routeriphub.com/es/howto/check-router-security-updates/) |
| Su modelo es compatible y las notas mencionan Speedtest | Compare su versión instalada con las notas de la versión. |
| Falta velocidad de Internet en ambos menús | Si nunca estuvo allí, comprueba el manual para el soporte de características. Si desapareció, comprueba las notas de firmware. |

### RT-AX86U y RT-AX86U Pro tienen diferentes listas

Las notas del firmware de EE. UU. para los modelos RT-AX86U y RT-AX86S mencionan un cambio en Speedtest en la versión `3.0.0.4.388_24648` del 16 de diciembre de 2026. ASUS condiciona la nota Speedtest: una descarga de firmware que aparece en la página de soporte no es prueba de que la prueba incorporada siga funcionando en un router al final de su vida útil. [\[1\]](https://www.asus.com/us/supportonly/rtax86u/helpdesk_bios/)

ASUS lista ambos modelos como fin de vida. El **RT-AX86U Pro** tiene una entrada separada marcada únicamente con la UE. Si usted posee un Pro fuera de la UE, revise su página de soporte regional antes de asumir que la prueba ha desaparecido.

## Cómo actualizar el router y comprobar el resultado

1. En la interfaz web del router, abre Administración → Actualización de firmware. Copiar el número de versión completo.
2. En la página de productos ASUS para su modelo exacto, abre Soporte → Controlador y Utilidad → BIOS y Firmware. Busque las notas de la versión para **Speedtest**. No baje a una versión anterior sólo porque menciona la prueba.
3. Haga una copia de seguridad de la configuración antes de actualizar. Si el router muestra Actualizar ahora, selecciónelo y siga las indicaciones. En la aplicación de router ASUS, la comprobación equivalente es Configuración → Actualización de firmware → Comprobar versión de firmware. Deje el router encendido hasta que termine de reiniciar.
4. Aparece la nueva versión y vuelve a conectarla. Seleccione **Internet Speed → Go**. Busque resultados de descarga y carga nuevos.

Si la prueba se detiene después de elegir un servidor, seleccione otro servidor cercano si puede. Si la lista permanece vacía tanto en la aplicación como en la interfaz web, intenta de nuevo más tarde antes de cambiar cualquier configuración.

## ¿Qué pasa si Speedtest termina pero la velocidad se ve mal?

Enchufa un portátil en un puerto LAN en el router principal. Apagar el Wi-Fi del portátil y pausar grandes transferencias. Ejecutar la prueba del navegador del portátil y la prueba del router uno a la vez, utilizando el mismo servidor si ambas pruebas le permiten elegirlo. Enciende el Wi-Fi del portátil cuando termines.

[Imagen: ¿Qué pasa si Speedtest termina pero la velocidad se ve mal?]

¿Qué pasa si Speedtest termina pero la velocidad se ve mal?

| Lo que ves | ¿Dónde buscar a continuación |
| --- | --- |
| El router y el portátil con cable son rápidos, pero el teléfono es lento | Prueba Wi-Fi en dos ubicaciones con el mismo teléfono. [\[1\]](https://routeriphub.com/es/howto/wifi-slow-in-one-room/) |
| Sólo la prueba del router es lenta | Repita ambas pruebas en otro servidor cercano antes de informar de una falla de línea. |
| Sólo el portátil cableado es lento | Comprueba el adaptador del portátil, el cable y la velocidad de enlace Ethernet. [\[1\]](https://routeriphub.com/es/howto/ethernet-stuck-at-100-mbps/) |
| Tanto los resultados cableados como los de router son bajos | En modelos que lo muestran, abre Mapa de red → Estado. En puertos Ethernet, marque el enlace WAN a tu módem o caja de fibra. |

[Imagen: El cable WAN va hacia el módem o caja de fibra. El dispositivo de prueba con cable se conecta a un puerto LAN.]

El cable WAN va hacia el módem o caja de fibra. El dispositivo de prueba con cable se conecta a un puerto LAN.

Supongamos que usted paga por 500 Mbps y ver **100 Mbps** junto a un puerto. Un enlace de 100 Mbps en el puerto LAN del portátil puede limitar el portátil solo. La misma lectura en el puerto WAN puede limitar ambas pruebas. Si ambos extremos admiten gigabit Ethernet, cambie el cable en ese enlace y comprueba la velocidad del puerto de nuevo.

## Preguntas frecuentes

### ¿Necesito activar la CV adaptativa para una prueba de velocidad del navegador?

No. Puede ejecutar una prueba en tu navegador sin cambiar ninguna configuración de QoS. En el firmware ASUS soportado, la herramienta integrada se encuentra en Adaptive QoS, pero esa ubicación del menú no cambia cómo funciona la prueba de tu navegador.

### ¿Por qué ASUS dice que mi firmware está actualizado si Speedtest sigue fallando?

El actualizador comprueba si hay una versión de firmware más reciente. Un router más antiguo puede tener su versión final instalada y aún así perder el soporte Speedtest. Comprueba la lista de final de vida por separado. Si el estado de soporte no está claro, pídele a ASUS que lo confirme para su región y revisión de hardware.

### ¿Un reinicio de fábrica traerá de vuelta Speedtest?

Un restablecimiento no puede restaurar un servicio que ASUS ha retirado. También puede borrar la configuración de Internet y Wi-Fi. Si su modelo sigue siendo compatible y ambos menús del router fallan, guarde el mensaje de error y comprueba con ASUS antes de borrar la configuración.

### ¿A quién debo contactar si la lista de servidores permanece vacía?

Si una prueba de navegador con cable funciona y sólo falla la prueba del router, póngase en contacto con ASUS con el modelo, región, versión de firmware y error exacto. Si varios dispositivos también pierden internet o tienen velocidades cableadas deficientes, dele a su proveedor los resultados y las veces que ha probado.

*Esta guía se basa en la documentación ASUS. No incluye resultados de pruebas de routers prácticos.*

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes ASUS Support, the ASUS end-of-life list and model firmware release notes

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

- [Comprobar qué prueba está fallando](https://routeriphub.com/es/howto/asus-router-speedtest-not-working/#check-which-test-is-failing)
- [¿Su modelo ASUS aún soporta Speedtest?](https://routeriphub.com/es/howto/asus-router-speedtest-not-working/#does-your-asus-model-still-support-speedtest)
- [Cómo actualizar el router y comprobar el resultado](https://routeriphub.com/es/howto/asus-router-speedtest-not-working/#how-to-update-the-router-and-check-the-result)
- [¿Qué pasa si Speedtest termina pero la velocidad se ve mal?](https://routeriphub.com/es/howto/asus-router-speedtest-not-working/#what-if-speedtest-finishes-but-the-speed-looks-wrong)
- [Preguntas frecuentes](https://routeriphub.com/es/howto/asus-router-speedtest-not-working/#frequently-asked-questions)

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

- [Windows 11 Wi-Fi After Sleep →](https://routeriphub.com/es/howto/windows-11-wifi-disconnects-after-sleep/)
- [Internet Slow at Night →](https://routeriphub.com/es/howto/why-is-my-internet-slow-at-night/)
- [TP-Link Extender Not Working →](https://routeriphub.com/es/howto/tp-link-extender-not-working/)
