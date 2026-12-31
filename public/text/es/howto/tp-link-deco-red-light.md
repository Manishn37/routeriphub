# Qué significa la luz roja de TP-Link Deco y cómo solucionarlo

Canonical HTML: https://routeriphub.com/es/howto/tp-link-deco-red-light/

Wi-Fi y redes mesh 4 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Comprueba qué unidad es roja antes de cambiar nada. Ejemplo generado; la posición del LED varía según el modelo.]

Comprueba qué unidad es roja antes de cambiar nada. Ejemplo generado; la posición del LED varía según el modelo.

Respuesta rápida: Comprueba que Deco es rojo y tratar de conectarse al lado de la unidad principal. Si dos dispositivos fallan allí, comprueba el módem o puerta de enlace y tu conexión Ethernet a Deco. Si la unidad principal funciona pero un satélite es rojo, comprueba ese enlace. Una unidad que sigue reiniciando necesita primero una comprobación de potencia. Vea Deco power y arranque-loop solución de problemas. Para las interrupciones intermitentes, encuentre que Deco está soltando la conexión. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-keeps-restarting/) [\[2\]](https://routeriphub.com/es/howto/tp-link-deco-keeps-disconnecting/)

| Lo que ves | Qué comprobar primero |
| --- | --- |
| Deco principal es rojo y dos dispositivos no pueden conectarse | Comprueba el estado del ISP y el cable Ethernet alimentando el Deco principal. |
| Principal Deco trabaja y sólo un satélite es rojo | Comprueba cómo se conecta ese satélite a la malla: de forma inalámbrica o por Ethernet. |
| Las luces vuelven a la normalidad, y la misma unidad se enciende de nuevo. | Comprueba el adaptador de alimentación original y registre el patrón de inicio. |
| Luces deco parecen normales, pero sólo un dispositivo cae | Pruebe un segundo dispositivo en el mismo lugar antes de cambiar la malla. |

## Leer la luz en el Deco derecho

Encuentra la unidad principal en la aplicación Deco. En una configuración típica es la que está conectada al módem, caja de fibra o puerta de enlace ISP. Prueba dos dispositivos cerca de él. Si uno es un teléfono, desconecta brevemente los datos móviles para que no pueda ocultar una interrupción Wi-Fi cambiando a celular. Enciende los datos móviles cuando termines.

Lea la etiqueta en la unidad antes de interpretar su luz. En un Deco M5, el rojo constante indica un problema pero no le dice su causa. En un M4, rojo pulsante significa que la unidad ha perdido tu conexión con el Deco principal. El M3W tiene indicadores de potencia y señal separados, así que toma nota de que está iluminado. Usa la guía LED Deco de TP-Link para tu modelo. [\[1\]](https://www.tp-link.com/us/support/faq/1464/)

## Deco principal es rojo y la casa está desconectada

1. Comprueba la página de interrupción del proveedor y busque cualquier luz de falla en el módem o caja de fibra. Si la caja de fibra muestra una falla óptica, dígale al proveedor lo que dice la luz. Deje el cable de fibra conectado.
2. Recubre el cable Ethernet entre la caja de arriba y el Deco principal. Si nada cambia, prueba un cable conocido en los mismos puertos. Después de cada cambio, recarga el mismo sitio en el dispositivo conectado a Deco para que puedas saber qué ayuda.
3. Si tu portal de acceso ISP todavía ejecuta su propio Wi-Fi, conecta un dispositivo a esa red y prueba el mismo sitio con datos móviles apagados. Si funciona en la pasarela pero falla en Deco, has reducido la falla al lado Deco o el cable entre ellos. Si ambos fallan, dígale al ISP lo que ha comprobado. Evite la comparación Wi-Fi de puerta de enlace para un módem plano o una puerta de enlace en modo puente.

[Imagen: Comprueba el cable Ethernet tanto en el Deco principal como en el módem o pasarela. Ejemplo generado; el hardware varía según el modelo.]

Comprueba el cable Ethernet tanto en el Deco principal como en el módem o pasarela. Ejemplo generado; el hardware varía según el modelo.

## Sólo un satélite es rojo

Para un satélite inalámbrico, muévelo a la misma habitación que un Deco que funciona. Espera a que la aplicación lo muestre en línea de nuevo. Si la aplicación muestra a qué dispositivo de prueba Deco está conectado, asegúrate de que está usando el satélite antes de probar un sitio web. Una prueba exitosa mientras esté conectado a la unidad principal no prueba que el satélite haya vuelto.

Si el satélite se recupera en la misma habitación, pruebe un lugar entre ese nodo de trabajo y la habitación original. Comprueba que se mantiene en línea antes de poner todo de nuevo. La malla de colocación y guía backhaul explica cómo elegir un mejor lugar. [\[1\]](https://routeriphub.com/es/howto/mesh-wifi-backhaul-optimization/)

Para un satélite cableado, pruebe un cable conocido antes de culpar a la unidad. En modo Deco Router, cable un satélite en el lado LAN del Deco principal, ya sea directamente o a través de un interruptor conectado a esa LAN. No lo conecta a la puerta de enlace antes del Deco principal. En **modo Punto de acceso**, un satélite puede conectarse al router de aguas arriba u otro Deco. Comprueba la aplicación para el modo de funcionamiento del sistema y siga esa disposición si se pasa temporalmente por alto un gato de pared o interruptor.

Si dos satélites compatibles pueden intercambiar lugares sin cambiar el diseño del cableado, vea si la falla sigue la misma unidad o se queda en la habitación. Anote el modelo y la versión de hardware si la misma unidad cae en ambos puntos.

[Imagen: Prueba temporalmente el satélite inalámbrico en la misma habitación que un Deco en funcionamiento. Ejemplo generado; hardware varía según el modelo.]

Prueba temporalmente el satélite inalámbrico en la misma habitación que un Deco en funcionamiento. Ejemplo generado; hardware varía según el modelo.

## Rojo aparece durante un ciclo de inicio repetido

Vea un ciclo completo antes de cambiar nada. La guía de resolución de problemas de TP-Link muestra un patrón de reinicio que va de amarillo a rojo, luego blanco o verde, dependiendo del modelo. Una única puesta en marcha después de restaurar la potencia es diferente de la misma secuencia que se repite mientras la unidad debe estar en funcionamiento. [\[1\]](https://www.tp-link.com/us/support/faq/2428/)

Comprueba que el adaptador de alimentación original está firmemente conectado. Si los ciclos de luz de nuevo, tenga en cuenta la secuencia y si la unidad se desconecta en la aplicación al mismo tiempo. Si la aplicación muestra una actualización de firmware en curso, deje la unidad alimentada hasta que finalice la actualización.

## FAQs

### ¿Un Deco rojo significa que mi ISP está caído?

No por sí mismo. Si la unidad principal está funcionando y un satélite es rojo, concéntrese en la conexión de ese satélite. Si dos dispositivos cerca de la unidad principal ambos fallan, marque la casilla de arriba y el estado de ISP antes de asumir que el hardware Deco es defectuoso.

### ¿Debería reestablecer un Deco rojo?

Deje el botón de reinicio solo mientras ejecuta las comprobaciones anteriores. Un reinicio puede borrar la configuración o hacer que agregue el satélite de nuevo. No reparará un corte. Tenga en cuenta el patrón LED, la unidad afectada y la comprobación que hizo una diferencia antes de llamar al soporte. Un Deco configurado con una interfaz de navegador compatible puede permitirle guardar un registro del sistema sin la aplicación. [\[1\]](https://routeriphub.com/es/howto/access-tp-link-deco-without-app/)

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes TP-Link Deco LED and troubleshooting documentation

Actualizado 16 dic 2026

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

- [Leer la luz en el Deco derecho](https://routeriphub.com/es/howto/tp-link-deco-red-light/#read-the-light-on-the-right-deco)
- [Deco principal es rojo y la casa está desconectada](https://routeriphub.com/es/howto/tp-link-deco-red-light/#main-deco-is-red-and-the-house-is-offline)
- [Sólo un satélite es rojo](https://routeriphub.com/es/howto/tp-link-deco-red-light/#only-one-satellite-is-red)
- [Rojo aparece durante un ciclo de inicio repetido](https://routeriphub.com/es/howto/tp-link-deco-red-light/#red-appears-during-a-repeated-startup-cycle)
- [FAQs](https://routeriphub.com/es/howto/tp-link-deco-red-light/#faqs)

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

- [Beryl AX Hotel Wi-Fi Login →](https://routeriphub.com/es/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/)
- [Smart Plug 2.4 GHz Wi-Fi →](https://routeriphub.com/es/howto/smart-plug-wont-connect-2-4-ghz-wifi/)
- [Windows Wi-Fi: No Internet →](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/)
