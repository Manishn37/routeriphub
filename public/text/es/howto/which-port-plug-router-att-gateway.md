# A qué puerto conectar tu router en una puerta de enlace de AT&T

Canonical HTML: https://routeriphub.com/es/howto/which-port-plug-router-att-gateway/

Restablecimiento y modo puente 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Detalle de los puertos LAN de una puerta de enlace con un cable Ethernet]

Comprueba las etiquetas y el manual de tu modelo AT&T. No todos los equipos tienen los mismos puertos ni la misma velocidad.

Conecta un puerto Ethernet LAN en la puerta de AT&T al WAN o puerto de Internet en su propio router. En un BGW320, utilice el puerto azul 5Gb LAN cuando ambos dispositivos admiten un enlace superior a 1 Gbps. Un puerto amarillo gigabit LAN funciona para una conexión estándar gigabit. Deje la fibra entrante o el cable ONT donde está.

## Conexión correcta

```
AT&T gateway Ethernet LAN → Ethernet cable → your router WAN / Internet
```

El portal de AT&T todavía maneja la conexión a su servicio de Internet. El cable anterior conecta tu router a esa puerta de enlace; no reemplaza la fibra o la puerta de enlace en sí. Si la conexión AT&T ya funciona, deje tu conexión entrante y encienda el cable Ethernet mientras se sienta.

Asegúrate de que tu router está en modo router para este diagrama. Si está añadiendo cobertura Wi-Fi y desea que la pasarela AT&T siga gestionando todos los dispositivos, utilice el modo de punto de acceso documentado de tu router. Su puerto de enlace ascendente puede diferir del puerto de modo router. Siga la aplicación o manual en lugar de asumir que cada punto de acceso utiliza el mismo jack. [\[1\]](https://routeriphub.com/es/howto/two-routers-access-point-mode/)

## Qué puerto de AT&T usar

El BGW320 tiene tres puertos LAN de gigabit amarillo y un puerto LAN azul etiquetado **5Gb**. Siga las etiquetas en lugar de semejanza: el gato **ONT** rojo puede aceptar un enchufe Ethernet, pero es el puerto WAN entrante de la puerta de entrada. La guía de productos Nokia BGW320-505 muestra estos jacks por separado. Comprueba la etiqueta de su unidad, especialmente si sus puertos se ven diferentes de una foto del producto. [\[1\]](https://fccid.io/2ADZRBGW320/User-Manual/User-Manual-4471406.pdf#page=38)

| Su conexión | Final de la pasarela de AT&T | Tu router final | Qué comprobar |
| --- | --- | --- | --- |
| BGW320 con servicio de gigabit o un router de gigabits | Un puerto LAN Ethernet amarillo | WAN / Internet | El router informa de un enlace a 1 Gbps, si muestra un valor de la tasa de enlace. |
| BGW320 con servicio más rápido y un router compatible | Puerto LAN Ethernet 5Gb azul | El puerto asignado como WAN multi-gig | Comprueba la tasa negociada real. Un puerto anunciado en un máximo más alto puede no soportar cada velocidad Ethernet intermedia. |
| BGW210 u otra puerta de enlace | Un puerto de las etiquetas de modelo Ethernet LAN | WAN / Internet | Utilice el manual de su modelo para identificar los puertos LAN y su velocidad. No asuma que tiene el puerto azul de la BGW320. |

Un enlace con una calificación de 1 Gbps normalmente proporciona menos de 1 GbPS de tráfico de aplicación medido. Esa cifra describe el cable entre estos dos dispositivos, no la velocidad de cada dispositivo conectado directamente a la puerta de entrada AT&T. Con un enlace WAN de 2.5 Gbps, por ejemplo, una sola conexión detrás de tu router no puede utilizar un completo 5 Gbps de servicio. Comprueba las capacidades WAN y LAN del router si un ordenador con cable necesita velocidades múltiples.

### No conecta tu router en estos calcetines

- El puerto de fibra/SFP o ONT rojo es para la conexión que entra en la puerta de entrada. No desenchufe ni mueva el cable de servicio existente.
- El jack de teléfono es para el servicio de voz. No entrega servicio de Internet a tu router.
- Un conector **USB** y la entrada de energía tampoco son puertos de red. Utilice un conector Ethernet etiquetado LAN.

## Cómo conectar el router (paso a paso)

[Imagen: Cómo conectar el router (paso a paso)]

Cómo conectar el router (paso a paso)

### Comprueba que la pasarela funciona

Antes de cambiar nada, abre un sitio de trabajo conocido desde un dispositivo conectado a la pasarela AT&T. Si esa conexión ya falla, un segundo router no lo restaurará. Resolver el problema de pasarela o servicio primero. Anote en qué modo está tu router personal si es posible que necesite deshacer la configuración.

### Conectar el cable Ethernet a AT&T Gateway LAN

Elija un puerto LAN no utilizado y empuje el conector hasta que haga clic. Utilice un cable Ethernet conocido y bueno, con la calificación de velocidad y distancia en su configuración. Para un plan multi-gig en BGW320, comience con el jack azul, luego mida el enlace en lugar de asumir que comprar un cable diferente lo arreglará.

### Conectar extremo opuesto al router WAN/Puerto de Internet

Busque **WAN**, **Internet** o un icono de globo. En hardware con un conector configurable WAN/LAN, la etiqueta por sí sola no es suficiente: seleccione el puerto previsto en la pantalla de configuración del router. Deje el resto de los puertos LAN del router disponibles para sus propios dispositivos con cable.

### Si es necesario, reinicia la pasarela de AT&T primero

No se requiere un reinicio solo para insertar un cable. Si no se produce un enlace o una concesión DHCP y usted decide reiniciar, espere que el servicio se detenga para todos los que lo usen. Reinicia la puerta de enlace primero y espere a que su indicador de servicio alcance el estado normal documentado para ese modelo. No utilice el botón de fábrica-reestablecimiento.

### Enciende tu router de terceros

Si ya estaba en marcha, comprueba su estado WAN antes de reiniciarlo. En una configuración normal detrás de esta pasarela WAN del router debe obtener dirección automáticamente. En un BGW320, un indicador de enlace Ethernet iluminado muestra un dispositivo conectado; no prueba que tu router tiene una dirección o que el servicio de Internet está arriba.

### Conecta tu dispositivo y pruebe el acceso

Únete al Wi-Fi del router personal por nombre o conecta el ordenador de prueba a uno de sus puertos LAN. Abre dos sitios web y comprueba la página WAN del router personal. Si los sitios web cargan pero la dirección WAN IPv4 está en el rango de LAN privado de la pasarela, que es una conexión de trabajo detrás de otro router. Es una pregunta independiente si desea cambiar ese arreglo de enrutamiento.

## Evite el doble NAT: Cuando ayuda IP Passthrough

Si ambas cajas están enrutando, el tráfico de la LAN de tu router personal puede ser traducido dos veces. Esto se llama doble NAT. La navegación diaria puede funcionar bajo doble NAT, por lo que una configuración de trabajo no necesita cambiar sólo porque dos cajas están conectadas.

[Imagen: Evite el doble NAT: Cuando ayuda IP Passthrough]

Evite el doble NAT: Cuando ayuda IP Passthrough

| Lo que quieres | Configuración que vale la pena considerar |
| --- | --- |
| Más cobertura Wi-Fi con una red doméstica | Mantenga el enrutamiento de pasarela AT&T y utilice el modo de punto de acceso compatible con la otra unidad. |
| Una red separada para su propio router y no necesita acceso entrante | El modo Router puede funcionar detrás de la puerta de enlace sin cambiar el paso. Asegúrate de que las dos subredes LAN difieren. |
| El router personal maneja tu red y necesita la dirección WAN IPv4 asignada a la pasarela | En un modelo soportado, considere IP Passthrough a la interfaz WAN del router. Mantenga encendido el firewall del router personal. |

El doble NAT puede complicar algunas conexiones entrantes o juegos. No rompe automáticamente cada VPN, juego o dispositivo de hogar inteligente. El paso IP tampoco es lo mismo que eliminar la pasarela AT&T o conectar cada dispositivo aguas abajo. Entrega la dirección WAN asignada al dispositivo seleccionado; otros clientes todavía pueden utilizar la red privada del portal.

## Cómo activar el paso IP en una pasarela AT&T

Estos pasos se aplican al firmware BGW210/BGW320 con **Firewall → IP Passthrough**. Si el control no está presente, comprueba su modelo exacto con AT&T en lugar de sustituir el procedimiento de otro modelo. Haga el cambio mientras todavía puede conectarse directamente a la puerta de enlace, y note la configuración actual para que pueda volver a rodar.

### Conectarse a la pasarela AT&T

Utilice un puerto LAN de puerta de enlace o su Wi-Fi. Si el router personal ya está conectado, asegúrate de que está conectado a la puerta de enlace en sí para estos cambios, no sólo el Wi-Fi aguas abajo del router.

### Abre la página de administración de pasarelas

En la red de la pasarela, escriba [192.168.1.254](https://routeriphub.com/es/ip/192-168-1-254/) en la barra de direcciones utilizando la dirección de gestión local para su modelo. Confirme que la pantalla pertenece a su propia puerta de entrada AT&T antes de introducir nada. Si esa dirección no se abre, utilice la etiqueta o ayuda de inicio de sesión del modelo de la puerta de enlace en lugar de forzar una dirección diferente. [\[1\]](https://routeriphub.com/isp/att-fiber-gateway-login-admin-access/)

### Navegar a la configuración de cortafuegos

Abre **Firewall** y luego **IP Passthrough**. No deshabilite los filtros de paquetes o el cortafuegos de tu router para pasar por estos pasos. AT&T documenta una configuración específica para el dispositivo seleccionado.

### Autenticar con código de acceso al dispositivo

Si se le solicita, utilice el código de acceso de dispositivos de la puerta de enlace, o el reemplazo que se establece. No es necesariamente la contraseña Wi-Fi. Manténgala privada y no publique una foto de la etiqueta cuando se solucionen problemas.

### Configurar parámetros de paso

En el modo de asignación, elija **Passthrough**. En el modo Passthrough, elija DHCPS-fijo. Elija la dirección MAC WAN real del router personal para el puerto WAN Ethernet que está utilizando, a continuación, guardar la configuración. Obtener el MAC de su página de estado de Internet o WAN o la documentación para ese puerto. El Wi-Fi o LAN MAC puede ser diferente, y adivinar desde el último carácter puede seleccionar el dispositivo incorrecto.

La conexión a Internet del router personal debe configurarse para obtener su dirección a través de DHCP. La elección fija en el gateway identifica el dispositivo que recibe el alquiler; no significa que usted debe escribir manualmente una dirección WAN estática en su propio router. Véase la guía modelo de AT&T. [\[1\]](https://www.att.com/support/article/internet/KM1322413/)

### Decida si debe mantener la conexión Wi-Fi de AT&T Gateway

IP Passthrough no apaga el Wi-Fi de la pasarela. Mantenlo encendido si los dispositivos todavía dependen de él. Si usted tiene la intención de utilizar sólo la red del router personal, mueva esos dispositivos primero y confirme que puede llegar a la puerta de enlace por Ethernet antes de desactivar su Wi-Fi. Esta es una opción separada, no un requisito de paso.

### Guardar configuración y renovar la concesión DHCP WAN del router

Siga cualquier aviso de reinicio desde la puerta de enlace, deja que se vuelva a conectar, a continuación, renovar la concesión DHCP WAN del router personal o reiniciar ese router. Comprueba su dirección WAN IPv4 en la dirección IPv4 de banda ancha de la pasarela y abrir un sitio web desde la red del router personal. Eso confirma la dirección y la conexión a Internet ordinaria; no garantiza ningún servicio de entrada en particular funciona.

Si la configuración interrumpe el servicio, vuelva a conectarse directamente a la pasarela de AT&T y restablezca el modo de asignación que registró. Guarde y renueve la concesión DHCP del router. No es necesario un restablecimiento de fábrica para revertir este cambio.

## Errores comunes que hay que evitar

Subredes de LAN superpuestas. Si la LAN del router personal y la LAN de pasarela AT&T están usando la misma subred privada, el router puede no saber a qué lado llegar. En modo router, ponga la LAN personal en una subred privada gratuita utilizando su propia guía de configuración. Cambiar esa dirección desconectará brevemente a los clientes actuales. Si sólo desea una red, utilice el modo de punto de acceso en su lugar.

Tratar la velocidad de enlace WAN como una prueba de velocidad. El estado del puerto puede mostrar un enlace de 2,5 Gbps mientras que el Wi-Fi o un puerto Ethernet aguas abajo es más lento. Comprueba cada enlace en la ruta. Si el estado de WAN muestra de forma inesperada 100 Mbps, vuelva a colocar el enchufe y pruebe un cable y puerto conocidos antes de cambiar la configuración de firewall o IP.

Mezclar redes separadas de forma involuntaria. Los dispositivos de AT&T Wi-Fi y los dispositivos detrás del router personal todavía pueden llegar a Internet. Es posible que no se descubran localmente. Para dispositivos como un teléfono y tu impresora, intenta unirse a la misma LAN antes de solucionar problemas con el hardware.

## Solución de problemas de conexión

| Lo que ves | Primera comprobación | Qué hacer a continuación |
| --- | --- | --- |
| Sin enlace Ethernet | Comprueba que ambos dispositivos tienen energía, ambos enchufes hacen clic en, y el conector router se asigna a WAN. | Pruebe un cable conocido; pruebe un puerto LAN alternativo. No mueva el cable de servicio. |
| Enlace está arriba pero tu router no tiene dirección WAN | Confirme que su tipo de Internet es DHCP y que la puerta de enlace ya funciona directamente. | Renovar la concesión DHCP WAN del router y comprobar que las dos subredes LAN no se superponen. |
| El router personal tiene un WAN IPv4 privado y Internet funciona | Comprueba si IP Passthrough fue configurado y si era necesario. | Deje una configuración de trabajo solo si sólo necesita Internet todos los días. Si ha configurado passthrough, confirme el WAN MAC seleccionado y renovar la concesión DHCP. |
| Velocidad se detiene cerca de gigabit | Lea tanto la tasa de WAN negociada como la tasa de enlace cableada del equipo de prueba. | Busca un puerto de puerta de enlace de gigabit amarillo, un puerto de router solo para gigabit o un interruptor intermedio. |
| Gateway funciona, pero una impresora o aplicación local no puede ver un dispositivo | Comprueba qué Wi-Fi o LAN utiliza cada dispositivo. | Póngalos en la misma red prevista antes de intentar cambios de configuración. |

Si la conexión de pasarela funciona por sí misma pero falla a través de tu router, mantenga la prueba en Ethernet hasta que sepa qué paso falla. Un dispositivo Wi-Fi puede permanecer conectado a la red guardada incorrecta incluso después de mover el cable. Comprueba el nombre de la red antes de atribuir un resultado de velocidad al nuevo router. Para la primera comprobación de velocidad, detenga las descargas grandes y compare una prueba con cable detrás del router personal con una prueba con cable en la puerta de enlace. Si cualquiera de los adaptadores Ethernet solo informa de 1 Gbps, esa prueba no puede establecer si el servicio mismo está entregando 2 o 5 Gbps.

## FAQs

### ¿En qué puerto conecto en una pasarela de AT&T BGW320?

Conecta un puerto Ethernet LAN a su propio puerto WAN. Utilice el puerto 5Gb LAN azul cuando necesite y pueda negociar más que gigabit. Un puerto LAN amarillo funciona para el servicio gigabit o para un router con un puerto WAN gigabit.

### ¿Puedo conectar mi router al puerto verde o de fibra en una pasarela AT&T?

No. El conector del teléfono y la conexión óptica no son salidas Ethernet LAN. En un modelo con un puerto Ethernet ONT rojo separado, ese conector es una conexión entrante, no un puerto para tu router personal.

### ¿Cuál es el puerto Ethernet azul del AT&T BGW320?

Es el puerto Ethernet LAN multi-gig, etiquetado 5Gb en hardware BGW320. Puede dar un router compatible más que un gigabit de capacidad de enlace cableado. Rendimiento real depende de la velocidad de negociación de los puertos y en el resto de la red.

### ¿Por qué mi internet está limitado a 1 Gbps en un plan AT&T 2 Gig o 5 Gig?

Comprueba la tasa de enlace por cable en el estado WAN de tu router. Un puerto de puerta de enlace de gigabit amarillo o puerto de router solo gigabit explica un enlace de 1 Gbps. Si el enlace de WAN es más rápido, mire el puerto LAN del router, el dispositivo de prueba y cualquier cambio entre ellos.

### ¿Por qué necesito habilitar el paso IP en mi pasarela AT&T?

Normalmente no lo necesitas solo para conectarte o extender Wi-Fi. Úsalo cuando tu pasarela soportada necesite suministrar su dirección WAN IPv4 a tu propio router. Si sólo desea más cobertura Wi-Fi en la misma red, el modo de punto de acceso es generalmente el ajuste más simple.

### ¿Deshará IP Passthrough Wi-Fi en mi pasarela AT&T?

No. La configuración Wi-Fi de la puerta de enlace está separada. Déjelos activados si los dispositivos todavía los utilizan. Si decide desactivarlos, mueva a esos clientes y organice una forma cableada para administrar la puerta de enlace primero.

## En resumen

Conecta LAN en la puerta de AT&T a WAN en tu router. Confirme el enlace primero, luego la dirección WAN del router, luego que un cliente puede navegar. Un puerto azul de 5Gb de BGW320 es útil cuando ambos extremos soportan Ethernet multi-gig. Cambie el paso IP sólo cuando necesite el router personal para recibir la dirección WAN IPv4.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes Nokia and Humax BGW320 product guides and AT&T support documentation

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

- [Conexión correcta](https://routeriphub.com/es/howto/which-port-plug-router-att-gateway/#correct-connection)
- [Qué puerto de AT&T usar](https://routeriphub.com/es/howto/which-port-plug-router-att-gateway/#which-att-port-to-use)
- [Cómo conectar el router (paso a paso)](https://routeriphub.com/es/howto/which-port-plug-router-att-gateway/#how-to-connect-your-router)
- [Evite el doble NAT: Cuando ayuda IP Passthrough](https://routeriphub.com/es/howto/which-port-plug-router-att-gateway/#avoid-double-nat)
- [Cómo activar el paso IP en una pasarela AT&T](https://routeriphub.com/es/howto/which-port-plug-router-att-gateway/#enable-ip-passthrough)
- [Errores comunes que hay que evitar](https://routeriphub.com/es/howto/which-port-plug-router-att-gateway/#common-mistakes)
- [Solución de problemas de conexión](https://routeriphub.com/es/howto/which-port-plug-router-att-gateway/#troubleshooting)
- [FAQs](https://routeriphub.com/es/howto/which-port-plug-router-att-gateway/#faqs)
- [En resumen](https://routeriphub.com/es/howto/which-port-plug-router-att-gateway/#bottom-line)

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

- [Router Factory Reset →](https://routeriphub.com/es/howto/30-second-hard-factory-reset/)
- [Fiber ONT Bridging →](https://routeriphub.com/es/howto/fiber-ont-bridge-mode-setup/)
- [IPv6 Gateway Discovery →](https://routeriphub.com/es/howto/ipv6-default-gateway-discovery/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Ingeniero de soporte de redes • Más de 12 años

Port labels and setup steps checked against product guides and AT&T support.
