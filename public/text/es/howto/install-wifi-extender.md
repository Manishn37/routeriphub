# Cómo instalar un repetidor Wi-Fi

Canonical HTML: https://routeriphub.com/es/howto/install-wifi-extender/

Wi-Fi y redes mesh 6 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Resumen rápido: Configure el extensor cerca de tu router y confirme que un dispositivo puede navegar a través de él. Luego muévalo hacia la habitación débil y comprueba el indicador de enlace del router en la nueva salida. Si el extensor admite el modo Access Point y puede ejecutar Ethernet de vuelta al router, puede saltarse el relé inalámbrico.

[Imagen: Iniciar la configuración cerca del router. Después de emparejar, mueva el extensor a una salida donde todavía recibe una señal utilizable.]

Iniciar la configuración cerca del router. Después de emparejar, mueva el extensor a una salida donde todavía recibe una señal utilizable.

## No lo conectes a la zona muerta primero

Un teléfono puede mostrar barras Wi-Fi completas junto a un extensor incluso cuando el enlace del extensor de vuelta al router es débil. Esas barras describen la conexión del teléfono con el extensor. No le dicen si el extensor puede llegar al router de forma fiable.

Configurelo cerca del router primero. Antes de moverlo, únase a la red extendida en un dispositivo y abre una página que no esté caché. Si eso falla en la misma habitación, primero arregle el emparejamiento o la conexión a Internet. Mover el extensor añade otra variable.

## Paso 1: Elija su método de configuración (WPS, aplicación o navegador)

Utilice el método de configuración de su extensor soporta. Si tu router tiene WPS apagado, utilice la aplicación del modelo o asistente del navegador en su lugar.

| Método de configuración | Mejor cuando | Comprobar primero |
| --- | --- | --- |
| **Botón WPS** | Ambos dispositivos soportan pulsador WPS | ¿Qué dispositivo va primero en su manual |
| **Aplicación móvil del vendedor** | Compraste un extensor TP-Link (**Tether**), Netgear (**Nighthawk**) o ASUS | ¿Qué aplicación es compatible con tu modelo exacto |
| **Navegador web** | WPS no está disponible, o su configuración web de documentos de modelo | La correcta configuración de Wi-Fi, dirección local y revisión de modelos |

### Método A: Par con WPS

Enchufa el extensor cerca del router y espera a que el modelo esté listo. Sigue el manual exacto para el orden de los botones, pulsa la longitud y la ventana de emparejamiento, especialmente si WPS y Reset comparten un botón.

- **TP-Link RE200 V5 / RE220 V3**: Presiona WPS en el router primero, luego el extensor dentro de la ventana del manual.
- [NETGEAR EXS25](https://www.downloads.netgear.com/files/GDC/EXS25/EXS25_QSG_EN.pdf#page=2): Presiona WPS en el extensor primero, luego WPS o Sync en el router en dos minutos.

Comprueba el indicador de emparejamiento documentado antes de mover el extensor. Si WPS falla, utilice la aplicación o configuración del navegador compatible con su modelo en su lugar.

### Método B: Utilice la aplicación del extensor

1. Abre la aplicación documentada para su modelo, como el tether TP-Link o el Nighthawk NETGEAR en modelos compatibles.
2. Únete a la configuración del extensor Wi-Fi sólo si la aplicación pregunta. Asegúrate de estar conectado al dispositivo que posees.
3. Seleccione su Wi-Fi personal, introduzca su contraseña actual y siga los avisos hasta que termine la configuración. Únase a la red extendida y confirme que un sitio se carga antes de mover el extensor.

[Imagen: Durante la configuración de la aplicación o navegador, seleccione el Wi-Fi del router principal cuando se le solicite. Bandas compatibles y nombres de red extendida dependen del extensor y el modo de configuración.]

Durante la configuración de la aplicación o navegador, seleccione el Wi-Fi del router principal cuando se le solicite. Bandas compatibles y nombres de red extendida dependen del extensor y el modo de configuración.

### Método C: Utilice la configuración del navegador del modelo

1. Únete a la configuración documentada Wi-Fi del extensor o usa Ethernet si el manual admite la configuración a través de su puerto.
2. Escriba la dirección de configuración documentada en la barra de direcciones del navegador. Consulte la guía de direcciones de configuración de TP-Link o la guía de direcciones para la configuración de NETTGEAR si su modelo lista uno de esos nombres. [\[1\]](https://routeriphub.com/extenders/tplinkrepeater-net/) [\[2\]](https://routeriphub.com/extenders/mywifiext-net/)
3. Utilice el asistente de configuración para seleccionar su Wi-Fi de casa y unirse a él. La contraseña de gestión del extensor, si se solicita, está separada de la contraseña para unirse a su Wi-Fi hogar.

Después de emparejar, el nombre de host de configuración puede funcionar en la red correcta. Si no funciona, busque la dirección IP actual del extensor en la lista de dispositivos conectados de tu router. Vea cómo distinguir las entradas de extensor similares. Si ve una página de inicio de sesión o advertencia de seguridad inesperada, verifica la dirección antes de introducir una contraseña. [\[1\]](https://routeriphub.com/es/howto/find-extender-ip-after-setup/)

## Paso 2: Coincide con tu nombre Wi-Fi o añade `_EXT`?

Un nombre separado como `HomeWiFi_EXT` facilita la primera prueba: puedes ver qué red se unió tu teléfono sin leer una lista de dispositivos. Si la velocidad disminuye después de salir de la habitación, cambia a la red principal y compárala desde el mismo lugar.

Mantener un nombre de red es más conveniente después de la configuración. Comprueba si tu router, extensor y firmware exactos soportan el mismo sistema de malla si desea roaming coordinado. El hecho de coincidir el nombre y la contraseña no hace que dos dispositivos sean una malla, y un teléfono puede permanecer conectado al punto de acceso que ya estaba utilizando.

Si mantiene los nombres idénticos, comprueba la lista de dispositivos conectados del extensor, si está disponible, para ver si tu teléfono de prueba realmente se unió a él. De lo contrario, una prueba exitosa puede estar todavía midiendo el router principal.

## Paso 3: Coloque el extensor usando la regla de mitad de camino

Comience con una salida a medio camino hacia la habitación débil. Si la señal del extensor del router ya está pobre allí, muévelo más cerca del router. Comprueba la luz de señal o enlace del router en el gráfico LED de su modelo; las luces Power y WPS responden a diferentes preguntas. Por ejemplo, ámbar sólido en la luz de router del EXS25 Enlace significa un buen enlace. No significa que cada extensor con una luz ámbar necesita moverse.

Dele tiempo al extensor para que vuelva a conectarse después de moverlo. Comprueba la luz del router-link primero. Después, una la red extendida y pruebe desde la sala de problemas usando el mismo dispositivo y la misma tarea, como una videollamada o una página que se actualiza. Compare con y sin el extensor si no está claro si la habitación mejoró.

| Lo que ves | Qué intentar |
| --- | --- |
| Extender tiene potencia, pero su luz de enlace del router muestra una conexión débil | Muévelo una salida más cerca del router y vuelva a comprobar la luz antes de probar la habitación. |
| El enlace Router se ve bien, pero el teléfono pierde Wi-Fi en la habitación | Pruebe otra salida con menos paredes entre el extensor y la habitación. Comprueba el enlace del router de nuevo después de moverlo. |
| Ambos enlaces parecen buenos, pero el mismo problema ocurre en el Wi-Fi principal | Arreglar el router o corte de Internet antes de cambiar la configuración del extensor. |

Un punto de acceso con cable es una opción si ninguna salida le da un buen enlace a ambos lugares. [\[1\]](https://routeriphub.com/es/howto/two-routers-access-point-mode/)

## Paso 4: Modo repetidor vs. Modo punto de acceso (AP)

En modo repetidor el extensor alcanza el router a través de Wi-Fi. En modo Punto de acceso en modelos compatibles, un cable Ethernet lleva esa conexión. Un cable desde la consola hasta el extensor puede dar a la consola una conexión cableada al extensor mientras que el extensor todavía utiliza una conexión inalámbrica de vuelta al router.

| El cable corre entre... | Qué comprobar |
| --- | --- |
| Puerto Router LAN (o su interruptor) y el extensor | Utilice el modo AP documentado del extensor cuando sea compatible con un enlace ascendente con cable. Comprueba el manual para saber cuándo conectar el cable y cómo cambiar de modo. |
| Extensor y un portátil o consola | En modo repetidor, se trata de una conexión de cliente cableada en modelos que lo soportan. El enlace de vuelta al router sigue siendo inalámbrico. |
| router y extensor, pero el modelo no tiene modo AP | No asuma que un enchufe Ethernet lo convierte en un punto de acceso cableado. Comprueba el manual antes de añadir el cable. |

Después de cambiar al modo AP, une el Wi-Fi desde un dispositivo separado y confirma que se conecta. Utilice un modo de seguridad soportado por el extensor y tus dispositivos; no cambie a una red abierta para completar la configuración.

[Imagen: Utilice una conexión Ethernet de vuelta a tu router sólo si su extensor es compatible con el modo Punto de acceso.]

Utilice una conexión Ethernet de vuelta a tu router sólo si su extensor es compatible con el modo Punto de acceso.

Antes de elegir el modo AP cableado, comprueba la velocidad del puerto para su revisión de hardware. Las especificaciones de TP-Link RE315 de EE.UU. listan un puerto Ethernet de 10/100 Mbps. En el modo AP, el cruce de tráfico que enlace cableado no puede superar su velocidad de enlace, y el rendimiento utilizable es menor. Un número mayor en la caja Wi-Fi no cambia ese puerto. [\[1\]](https://www.tp-link.com/us/home-networking/range-extender/re315/)

## Fijaciones rápidas cuando falla la configuración (y cómo mantenerla rápida)

- Tiempos de espera de WPS: vuelva a comprobar el orden en su manual y confirme que ambos dispositivos admiten pulsador WPS. Si WPS no está disponible o está desactivada, utilice la aplicación o el método del navegador soportado.
- El extensor se conecta pero no hay Internet: probar un dispositivo en el router principal primero. Si eso funciona, volver a comprobar que el extensor seleccionado la red correcta y está en el rango. Volver a ejecutar su asistente de configuración antes de considerar un restablecimiento de fábrica. Si se necesita un restablecimiento, utilice las instrucciones exactas del modelo.
- Las velocidades son malas en la sala de lejos: Mueve el extensor hacia el router y prueba de nuevo. Compare desde el mismo lugar en el mismo dispositivo. Si la mejora todavía no está clara, utilice un nombre de extensor separado temporalmente para saber qué conexión está midiendo.

## FAQs

### ¿Qué es un extensor Wi-Fi y cómo funciona?

Un extensor Wi-Fi recibe la señal inalámbrica existente de tu router principal y la retransmite a habitaciones con una cobertura débil. Colocarlo aproximadamente a medio camino entre tu router y la zona muerta extiende la gama de Wi-Fi utilizable sin tirar de nuevos cables Ethernet a través de las paredes.

### ¿Puede un extensor Wi-Fi aumentar mi velocidad de Internet?

Un extensor puede mejorar la velocidad que realmente obtiene en una habitación débil, pero no puede aumentar la velocidad de la conexión que lo alimenta. Un relé inalámbrico puede costar tiempo de aire, especialmente cuando ambos lúpulo comparten un canal. Un punto de acceso con cable omite el relé; su puerto Ethernet y el enlace Wi-Fi siguen siendo importantes.

### ¿Configuro un extensor Wi-Fi cerca del router o en la zona muerta?

Par en la misma habitación que el router. Después de emparejar, mueva el extensor hacia la habitación débil, pero mantenerlo dentro de un buen rango del router. Confirme el indicador de enlace del router utilizando el gráfico LED de su modelo y prueba desde la habitación que desea cubrir.

### ¿Por qué no carga tplinkrepeater.net o mywifiext.net?

Durante la configuración, unirse a la red de configuración documentada del extensor e introducir su dirección local. Después de emparejar, algunos modelos todavía aceptan el nombre de host. Si falla, encontrar la IP actual del extensor en la lista de dispositivos conectados de tu router.

### ¿Debería un extensor Wi-Fi tener el mismo nombre que mi router?

Utilice un nombre separado durante la configuración si desea indicar las dos conexiones aparte. Un nombre compartido es conveniente más tarde, pero no garantiza roaming. Para itinerancia coordinada, confirme que ambos dispositivos soportan el mismo sistema de malla en su firmware actual.

## En resumen

Comience cerca de tu router, a continuación, elija una salida que todavía recibe una buena señal. Comprueba el significado LED en el manual de su modelo. Si usted tiene Ethernet de nuevo al router y su extensor admite el modo Punto de acceso, modo con cable evita el salto de relé inalámbrico.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes TP-Link and NETGEAR extender manuals and product specifications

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

- [No lo conectes a la zona muerta primero](https://routeriphub.com/es/howto/install-wifi-extender/#dont-plug-it-into-the-dead-zone-first)
- [Paso 1: Elija su método de configuración (WPS, aplicación o navegador)](https://routeriphub.com/es/howto/install-wifi-extender/#step-1-pick-your-setup-method-wps-app-or-browser)
- [Paso 2: Coincide con tu nombre Wi-Fi o añade _EXT?](https://routeriphub.com/es/howto/install-wifi-extender/#step-2-match-your-wi-fi-name-or-add-ext)
- [Paso 3: Coloque el extensor usando la regla de mitad de camino](https://routeriphub.com/es/howto/install-wifi-extender/#step-3-place-the-extender-using-the-halfway-rule)
- [Paso 4: Modo repetidor vs. Modo punto de acceso (AP)](https://routeriphub.com/es/howto/install-wifi-extender/#step-4-repeater-mode-vs-access-point-ap-mode)
- [Fijaciones rápidas cuando falla la configuración (y cómo mantenerla rápida)](https://routeriphub.com/es/howto/install-wifi-extender/#quick-fixes-when-setup-fails-and-how-to-keep-it-fast)
- [FAQs](https://routeriphub.com/es/howto/install-wifi-extender/#faqs)
- [En resumen](https://routeriphub.com/es/howto/install-wifi-extender/#bottom-line)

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

- [Windows Wi-Fi: No Internet →](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/)
- [Change Tenda WiFi Password →](https://routeriphub.com/es/howto/change-tenda-wifi-password-without-previous-password/)
- [Change Wi-Fi Password →](https://routeriphub.com/es/howto/change-wifi-password/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Ingeniero de soporte de redes • Más de 12 años

Setup methods checked against TP-Link and NETGEAR extender documentation.
