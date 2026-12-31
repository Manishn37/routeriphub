# Cómo emparejar adaptadores PLC TP-Link que no se detectan

Canonical HTML: https://routeriphub.com/es/howto/tp-link-powerline-adapters-not-pairing/

Solución de problemas 4 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Comience con ambos adaptadores conectados directamente a los enchufes en la misma habitación. Ejemplo de estilo fotográfico generado con Google Flow.]

Comience con ambos adaptadores conectados directamente a los enchufes en la misma habitación. Ejemplo de estilo fotográfico generado con Google Flow.

Respuesta rápida: Conecta ambos adaptadores directamente en los enchufes de la pared en la misma habitación. Mantenga un dispositivo Ethernet despierto y observe la luz Powerline. Si la luz se enciende allí pero se apaga cuando se mueve un adaptador, llévelo de vuelta. Si la luz vuelve, prueba otra salida antes de presionar Par de nuevo.

## Ejecute la misma prueba antes de restablecer cualquier cosa

1. Enchufe ambos adaptadores directamente en las tomas de pared que funcionan. Deje las tiras de energía, los cables de extensión y los protectores de sobretensión fuera de la prueba.
2. Conecta un adaptador a un puerto **LAN** en el router. Conecta el otro a un portátil u otro dispositivo Ethernet que pueda mantener despierto. Confirme que Ethernet está conectado antes de leer las luces de estado.
3. Encuentre la luz **Powerline** en el manual de su adaptador. La luz Power sólo le dice que el adaptador tiene energía; la luz Ethernet le dice si ese puerto tiene una conexión por cable. Tampoco confirma que los dos adaptadores pueden verse entre sí.

| Resultados de la misma sala | Qué hacer a continuación |
| --- | --- |
| Luz de la línea de alimentación se enciende | Los adaptadores pueden verse entre sí. Mueva sólo el segundo adaptador. |
| La luz de la línea de potencia permanece oscura | Comprueba si hay modelos de espera e incompatibles antes de pulsar Par. |
| La luz de la línea de alimentación está encendida, pero un puerto cableado no muestra ningún enlace | Retenga el cable en ese extremo. Pruebe un cable conocido u otro puerto LAN. |

## Funcionó en la primera habitación. ¿Por qué se detuvo cuando lo moviste?

Mantenga el adaptador lateral del router donde está. Mueva el segundo adaptador a la salida que realmente desea utilizar, con el mismo dispositivo de prueba despierto. Si la luz Powerline se apaga, lleve ese adaptador a la salida original sin presionar Par.

| ¿Qué sucede en el viaje de regreso | Lo que te dice |
| --- | --- |
| La luz vuelve | El par todavía puede conectarse. Pruebe otra salida de pared directa cerca del destino. Esta prueba no le dice qué interruptor o parte del cableado está involucrado. |
| La luz se apaga | No ha reproducido la conexión original. Rechequee la salida original, el cable y el dispositivo de prueba antes de culpar al destino. |

Si no hay salida útil que contenga el enlace, mire Ethernet con cable o un extensor Wi-Fi colocado donde todavía puede recibir una señal fuerte de tu router. [\[1\]](https://routeriphub.com/es/howto/install-wifi-extender/)

## ¿No hay luz Powerline, ni siquiera en la misma habitación?

Despierta el dispositivo conectado al segundo adaptador y confirma que tu conexión Ethernet está activa. En el **TL-PA8010P V1**, la luz Powerline puede apagarse en espera, mientras que la luz Power parpadea aproximadamente una vez cada 15 segundos. Ese patrón es específico para esta revisión de hardware. Guía de configuración TL-PA8010P V1 TP-Link [\[1\]](https://static.tp-link.com/resources/document/TL-PA8010P_KIT_V1_QIG.pdf)

[Imagen: Identificar los indicadores Powerline y Ethernet en el manual de su modelo antes de interpretar una luz. Ejemplo de estilo fotográfico generado con Google Flow.]

Identificar los indicadores Powerline y Ethernet en el manual de su modelo antes de interpretar una luz. Ejemplo de estilo fotográfico generado con Google Flow.

Si está mezclando adaptadores, lea ambas etiquetas de modelos antes de volver a intentar:

| Los dos adaptadores | Qué comprobar |
| --- | --- |
| TP-Link PG2400P (G.hn) y una unidad HomePlug AV o AV2 | No se emparejarán. Utilizan diferentes estándares de línea de energía. |
| Dos adaptadores documentados como compatibles | Utilice la secuencia de pares para los modelos exactos y versiones de hardware. No adivine cuánto tiempo se debe mantener pulsado el botón; una pulsación más larga puede eliminar o restablecer el adaptador en algunos modelos. |

[Especificaciones de compatibilidad TP-Link PG2400P](https://www.tp-link.com/uk/home-networking/powerline/pg2400p-kit/)

## La luz Powerline está encendida, pero no hay internet

Apagar Wi-Fi en su portátil de prueba para que no pueda ocultar una conexión Ethernet fallida. Comprueba que el enlace Ethernet del adaptador lateral del router está arriba. A continuación, utilice un cable conocido para conectar el portátil directamente a un puerto LAN router y abrir un sitio web.

[Imagen: Adaptador PLC conectado a una regleta y portátil sin acceso a Internet]

Una regleta puede interferir con la comunicación PLC. Para diagnosticar este fallo, conecta el adaptador directamente a una toma eléctrica de pared.

Si el sitio web no se abre directamente, solucionar los problemas del router o tu conexión a Internet primero. Si se abre directamente pero falla a través de Powerline, repetir la prueba de la misma sala y comprobar el enlace Ethernet en ambos extremos. Si el portátil puede llegar a la página de configuración de tu router a través de los adaptadores, pero los sitios web no se abren, la conexión local está pasando tráfico. [\[1\]](https://routeriphub.com/es/howto/access-my-router-settings-page/)

Si Internet con cable funciona a través del adaptador remoto pero su Wi-Fi no, comprueba el nombre de la red del extensor y la configuración inalámbrica. La prueba con cable ya ha demostrado que los adaptadores pueden transportar tráfico.

## FAQs

### ¿Una luz de Powerline roja significa que el emparejamiento falló?

En el TL-PA8010P V1, rojo significa que los adaptadores pueden verse, pero la conexión es pobre. Pruebe otra salida de pared directa y ver si la señal mejora antes de re-pair. Si tienes una versión de hardware diferente, usa su gráfico LED en lugar de asumir que rojo significa lo mismo.

### ¿Necesito emparejarlos de nuevo cada vez que muevo uno?

Normalmente, no. Si el adaptador se reconecta cuando lo devuelves a la salida original, el par todavía funciona. Prueba otra salida de pared cerca del destino antes de presionar Par. Reparar no arreglará un enlace que falla sólo cuando mueves el adaptador.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes TP-Link PG2400P documentation and TL-PA8010P V1 setup guide

Actualizado 16 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [Ejecute la misma prueba antes de restablecer cualquier cosa](https://routeriphub.com/es/howto/tp-link-powerline-adapters-not-pairing/#run-the-same-room-test)
- [Funcionó en la primera habitación. ¿Por qué se detuvo cuando lo moviste?](https://routeriphub.com/es/howto/tp-link-powerline-adapters-not-pairing/#move-only-the-second-adapter)
- [¿No hay luz Powerline, ni siquiera en la misma habitación?](https://routeriphub.com/es/howto/tp-link-powerline-adapters-not-pairing/#before-pairing-check-the-labels-and-wake-the-test-device)
- [La luz Powerline está encendida, pero no hay internet](https://routeriphub.com/es/howto/tp-link-powerline-adapters-not-pairing/#the-lights-are-on-but-the-laptop-is-offline)
- [FAQs](https://routeriphub.com/es/howto/tp-link-powerline-adapters-not-pairing/#faqs)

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

- [Fix Jio AirFiber Internet →](https://routeriphub.com/es/howto/jio-airfiber-connected-no-internet/)
- [Beryl AX Hotel Wi-Fi Login →](https://routeriphub.com/es/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/)
- [TP-Link Deco Red Light →](https://routeriphub.com/es/howto/tp-link-deco-red-light/)
