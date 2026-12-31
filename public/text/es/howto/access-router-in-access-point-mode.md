# Cómo acceder a un router en modo de punto de acceso

Canonical HTML: https://routeriphub.com/es/howto/access-router-in-access-point-mode/

Wi-Fi y redes mesh 6 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Inicia sesión en el router principal y encuentra el punto de acceso en su lista de dispositivos conectados. Abre la IP junto a su nombre, o usa su dirección fija conocida si configuras una manualmente. La puerta de enlace que se muestra en tu teléfono es generalmente la dirección del router principal, no el punto de acceso.

[Imagen: Cómo acceder a un router en modo de punto de acceso]

## Por qué la dirección original abre una caja diferente

Supongamos que el router de arriba se abriera a [192.168.1.1](https://routeriphub.com/es/ip/192-168-1-1/). Lo cambiaste al modo punto de acceso para que el router de abajo pudiera manejar toda la red. Arriba Wi-Fi todavía funciona, pero escribiendo el número antiguo trae el router de abajo. Esta es una razón común una dirección de acceso abre el router equivocado. [\[1\]](https://routeriphub.com/es/howto/192-168-0-1-opens-wrong-router/)

Un punto de acceso de trabajo puede proporcionar Wi-Fi y tener su propia dirección de gestión, mientras que los clientes normalmente conectados utilizan el router de abajo como su puerta de enlace.

| Dispositivo en este ejemplo | Dirección actual | Lo que puedes hacer allí |
| --- | --- | --- |
| router principal | `192.168.1.1` | Vea qué dispositivos han recibido direcciones |
| Punto de acceso de arriba | `192.168.1.27` | Abre los controles de la unidad de arriba si es compatible con la gestión local |
| Computadora portátil arriba | `192.168.1.83` | Utilice el navegador para llegar a cualquiera de los dispositivos |

[Imagen: Cómo acceder a un router en modo de punto de acceso]

## Busca el punto de acceso desde el router principal

1. Tenga en cuenta el modelo y la ubicación del punto de acceso. Si la etiqueta lista varias direcciones MAC, busque la asociada con la conexión activa.
2. Únete a la red principal, no a una red de invitados, y abre la configuración del router principal. Revisa la aplicación del proveedor si es ahí donde gestionas los dispositivos conectados. [\[1\]](https://routeriphub.com/es/howto/access-my-router-settings-page/)
3. Abre Clientes, Mapa de red o Dispositivos adjuntos. Incluya conexiones por cable. Un punto de acceso vinculado por Ethernet puede aparecer aquí incluso cuando todos sus usuarios están en Wi-Fi.
4. Abre la entrada correspondiente y copiar su dirección IPv4. Escriba en una pestaña del navegador nuevo utilizando el método de conexión en el manual del punto de acceso.
5. Confirme que la página identifica el dispositivo esperado antes de introducir sus credenciales de administrador. Si el panel muestra un modo de funcionamiento, comprueba el punto de acceso o **AP**. Pare en una página desconocida o advertencia de seguridad inesperada del navegador; verifica el método de conexión documentado del modelo.

Si el número cambia más tarde, reserve la entrada verificada en el router principal cuando sea compatible con reservas DHCP. Una reserva es útil para un punto de acceso que solicita una dirección automáticamente.

## Falta el punto de acceso de los clientes DHCP

Una lista DHCP muestra los dispositivos que solicitaron concesión DHCPs. Algunos routers antiguos convertidos a puntos de acceso mantienen la dirección que usted introdujo manualmente durante la configuración de dos routers. [\[1\]](https://routeriphub.com/es/howto/two-routers-access-point-mode/)

| ¿Cómo lo preparaste? | Dónde buscar |
| --- | --- |
| Modo AP seleccionado y dirección automática aceptada | Arrendamientos actuales del router principal y lista completa de clientes |
| Cambiada manualmente la IP LAN del segundo router | Notas de instalación, marcadores guardados o su registro de configuración |
| Se añadió un satélite a un sistema de malla controlada | La aplicación o controlador del sistema principal, bajo nodos o dispositivos |

### ¿Qué pasa si cambié mi router principal?

Un punto de acceso fijo en `192.168.1.2` puede seguir enviando tráfico Wi-Fi después de que el nuevo router comience a usar [192.168.0.1](https://routeriphub.com/es/ip/192-168-0-1/). Con una máscara típica de `255.255.255.0`, un portátil en la nueva red puede no poder abrir esa antigua dirección de gestión.

[Imagen: Cómo acceder a un router en modo de punto de acceso]

Comprueba las notas de configuración antiguas. Si conoce la dirección fija anterior del punto de acceso, las instrucciones de recuperación de acceso AP de TP-Link describen por qué un ordenador en una subred diferente puede necesitar una dirección temporal en la subred del punto de acceso. Esto no se aplica a todas las configuraciones de dirección automática o malla. [\[1\]](https://www.tp-link.com/us/support/faq/3622/)

Para una AP configurada manualmente que su modelo le permite llegar directamente, utilice su método de recuperación documentado. Cuando se admite Ethernet directo y una dirección IPv4 temporal, primero registre la configuración IP automática o manual actual del portátil. Trabajar en el AP aislado durante una ventana de mantenimiento: desconectar su enlace ascendente al router principal, conectar su portátil al puerto LAN compatible con el AP y apagar temporalmente el Wi-Fi portátil. Para la antigua dirección AP conocida de `192.168.1.2/24`, una dirección diferente como `192.168.1.10` con máscara `255.255.255.0` en el portátil puede poner ambos en la subred vieja sin cambiar el router principal. No necesita una puerta de enlace predeterminada para esta prueba local aislada.

Comprueba el modelo y la dirección de gestión confirmada antes de cambiar nada. Si desea mover la AP a la nueva subred, utilice una dirección no utilizada fuera del rango DHCP del nuevo router, siguiendo el manual de AP, o adopte la dirección automática y utilice una reserva en el router principal si ambos dispositivos admiten ese método. Restaurar la configuración IP original del portátil y Wi-Fi, volver a conectar el enlace ascendente y verificar que el AP se abre en su nueva dirección o asignado. Si no conoce la dirección antigua, no adivine una IP estática ni restablezca un AP que funcione; use el método de descubrimiento del modelo o pregunte a su fabricante.

## Cuando el fabricante tiene una manera diferente en

| Equipo | Otra opción útil |
| --- | --- |
| Puntos de acceso ASUS soportados | [ASUS Device Discovery](https://www.asus.com/us/support/faq/1037094/) puede identificar la unidad y su IP actual. ASUS también documenta un nombre de host específico de AP en lugar del nombre de host ordinario del router para los modelos aplicables. |
| Punto de acceso TP-Link con direccionamiento automático | Busque su alquiler actual en la aplicación principal del router o interfaz web. |
| TP-Link Deco en modo AP | Comprueba la aplicación Deco para la unidad y el router principal para la asignación de direcciones. Modo Deco AP deja la asignación IP al router raíz. [\[1\]](https://www.tp-link.com/us/support/faq/1842/?app=deco) |

## Preguntas frecuentes

### ¿Por qué faltan los menús de Internet y DHCP?

Esas tareas normalmente pertenecen al router principal en este arreglo. Si está tratando de reservar una dirección de impresora o cambiar la conexión a Internet, abre el router principal. Deje el punto de acceso en su modo actual para preservar la configuración Wi-Fi en funcionamiento. Para un AP ASUS que aún no se abrirá, ASUS documenta sus opciones de acceso web específicas para AP. [\[1\]](https://www.asus.com/us/support/faq/1051175/)

### ¿La dirección de punto de acceso es la misma que mi puerta de enlace predeterminada?

Normalmente no en una red con un router principal separado. La puerta de enlace predeterminada identifica el tráfico de enrutamiento del dispositivo, mientras que un punto de acceso gestionado por el navegador puede tener su propia dirección de gestión separada. Encuentre la AP en la lista de dispositivos del router principal o utilice la dirección de gestión fija que asignó previamente.

### ¿Puedo mantener la misma dirección de gestión de AP?

Si AP utiliza DHCP, haga una reserva para su entrada verificada en el router principal cuando esté soportado. Si AP tiene una dirección configurada manualmente, manténgala en la subred correcta sin entrar en conflicto con asignaciones automáticas. Comprueba la página de gestión después de reconectarse, y luego actualiza su marcador.

Referencia independiente RouterIPHub. Comprobada con la documentación de soporte ASUS y TP-Link el 27 de diciembre de 2026. Las direcciones son ejemplos trabajados; no se reclaman pruebas de dispositivos manuales.

*Las fotos son guías visuales generadas para los pasos documentados.*

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes ASUS and TP-Link support documentation

Actualizado 28 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [Por qué la dirección original abre una caja diferente](https://routeriphub.com/es/howto/access-router-in-access-point-mode/#why-the-original-address-opens-a-different-box)
- [Busca el punto de acceso desde el router principal](https://routeriphub.com/es/howto/access-router-in-access-point-mode/#look-up-the-access-point-from-the-main-router)
- [Falta el punto de acceso de los clientes DHCP](https://routeriphub.com/es/howto/access-router-in-access-point-mode/#the-access-point-is-missing-from-dhcp-clients)
- [Cuando el fabricante tiene una manera diferente en](https://routeriphub.com/es/howto/access-router-in-access-point-mode/#when-the-manufacturer-has-a-different-way-in)
- [Preguntas frecuentes](https://routeriphub.com/es/howto/access-router-in-access-point-mode/#frequently-asked-questions)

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

- [Cómo comprobar los niveles de señal del módem →](https://routeriphub.com/es/howto/check-modem-signal-levels/)
- [Qué hacer si Roku no se conecta al Wi-Fi del hotel →](https://routeriphub.com/es/howto/roku-wont-connect-hotel-wifi/)
- [Cómo recuperar el acceso a Internet con una eSIM de viaje conectada →](https://routeriphub.com/es/howto/travel-esim-connected-no-internet/)
