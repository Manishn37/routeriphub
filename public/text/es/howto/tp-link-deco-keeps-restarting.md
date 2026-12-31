# Qué hacer si tu TP-Link Deco se reinicia solo

Canonical HTML: https://routeriphub.com/es/howto/tp-link-deco-keeps-restarting/

Wi-Fi y redes mesh 7 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Respuesta rápida

Si su TP-Link Deco sigue reiniciando, observe la luz en la misma unidad a través de un corte. Un retorno a una luz de inicio amarillo sólido sugiere un reinicio. Un satélite que permanece encendido y pulsa rojo en los modelos soportados puede haber perdido su enlace. Comprueba el calendario de reinicio y la fuente de alimentación antes de restablecer nada.

[Imagen: Observar el indicador de la misma unidad durante un corte; amarillo sólido es una pista de inicio en modelos Deco soportados.]

Observar el indicador de la misma unidad durante un corte; amarillo sólido es una pista de inicio en modelos Deco soportados.

## ¿Se reinicia, se reconecta o se queda atascado durante el inicio?

Una videollamada que se congela cada pocos minutos puede sentir que toda la malla se está reiniciando. Vea el Deco principal y un satélite durante la siguiente interrupción. Grabe qué luz cambia primero y si la unidad vuelve a su color conectado habitual.

| Lo que hace la luz | Explicación probable | Qué comprobar |
| --- | --- | --- |
| Se vuelve oscuro, vuelve a amarillo constante, luego vuelve a la red | La unidad pasó por el arranque. | Comprueba el tiempo y la fuente de energía. |
| Pulsos rojos en un satélite mientras la unidad principal permanece en línea | En modelos apoyados, el satélite puede haber perdido su enlace. | Comprueba su fuente de señal o cable Ethernet. |
| Se mantiene amarillo sin llegar al estado conectado | El inicio puede haberse estancado. | Comprueba si hay una actualización reciente o interrupción de la alimentación. |
| Pulsos verdes en un modelo como el X55 | El firmware puede estar instalando. | Comprueba el estado de actualización y deja que termine. No interrumpa la energía. |

La luz normal conectada es blanca en un M4 y verde en un M5. Comprueba el modelo de gráfico LED específico de TP-Link para su unidad. Una luz oscura por sí misma no es concluyente si utiliza un horario LED. Para síntomas de pérdida de enlace, vea nuestra guía de resolución de problemas Deco rojo. [\[1\]](https://www.tp-link.com/us/support/faq/1464/) [\[2\]](https://routeriphub.com/es/howto/tp-link-deco-red-light/)

Un bucle de arranque significa que la unidad se inicia repetidamente sin mantenerse utilizable. Si se conecta cada mañana y se ejecuta hasta exactamente la misma hora al día siguiente, comprueba el reloj primero.

## ¿El reinicio ocurre a la misma hora todos los días?

En la aplicación Deco, abre Más → Sistema → Reiniciar el horario si está disponible. TP-Link documenta la configuración de los modelos soportados, incluyendo el M5. Compare los días seleccionados, así como la hora con sus notas de corte. [\[1\]](https://www.tp-link.com/us/support/faq/3478/)

Si un reinicio programado explica el tiempo, apague el horario temporalmente o muévalo a una hora tranquila. Comprueba de nuevo cuándo ocurriría la siguiente interrupción. Si continúa en el pasado, busque otro temporizador, como un enchufe inteligente que controle la salida.

Si puede ver el tiempo de funcionamiento del sistema, compruebelo tan pronto como el servicio regrese. Una lectura de tiempo de funcionamiento que abarque el corte hace que un reinicio completo de esa unidad en particular sea menos probable. Comprueba qué caja proporcionó la lectura. La puerta de enlace del proveedor y el Deco tienen relojes separados. Vea nuestra guía de resolución de problemas de tiempo de funcionamiento del router para saber cómo comparar el sistema y el tiempo de funcionamiento WAN. [\[1\]](https://routeriphub.com/es/howto/router-keeps-restarting/)

[Imagen: Mantenga cada Deco con su propio adaptador compatible. Pruebe una condición de potencia a la vez, después de descartar una actualización en progreso.]

Mantenga cada Deco con su propio adaptador compatible. Pruebe una condición de potencia a la vez, después de descartar una actualización en progreso.

## Un satélite sigue reiniciando

Mantenga el Deco principal en funcionamiento. Una red de trabajo en otro lugar le da un punto de referencia para cada prueba, y otras personas pueden permanecer en línea.

1. Confirme que la unidad afectada está usando su adaptador de alimentación original. Los kits mixtos de Deco pueden tener adaptadores de aspecto similar con diferentes calificaciones. Evite cambiarlos basados en el ajuste de enchufe.
2. Si la unidad está en un temporizador o una tira de alimentación, pruebe un enchufe de pared conocido con el adaptador original, una vez que haya descartado una actualización en progreso. Deje de usar cables dañados o adaptadores.
3. Mantenga la unidad en la nueva ubicación el tiempo suficiente para cubrir su intervalo de reinicio habitual. Si la mueve a otra habitación, recuerde que las condiciones inalámbricas también han cambiado.
4. Si tiene un segundo satélite, cambie las dos ubicaciones mientras mantiene cada unidad con su propio adaptador. Grabe las luces de arranque de nuevo.

| ¿Qué cambió? | Cómo interpretarlo |
| --- | --- |
| El mismo Deco se reinicia en ambas habitaciones | La unidad o su adaptador es sospechoso. Pregunte a TP-Link sobre un suministro de reemplazo compatible o servicio de garantía. |
| Cualquiera de las dos unidades se reinicia en una salida | Deje de usar esa salida para la prueba. |
| El satélite se mantiene encendido pero parpadea rojo en una habitación | Comprueba el enlace del satélite en lugar de continuar la prueba de potencia. |

[Imagen: Comparar el satélite afectado con una unidad de trabajo sin cambiar el resto de la red.]

Comparar el satélite afectado con una unidad de trabajo sin cambiar el resto de la red.

## Cuando el Deco principal se reinicia, varias habitaciones pueden desconectarse

Si la unidad principal se reinicia, sus satélites pueden perder tu conexión y mostrar rojo. Eso no significa que cada satélite perdió la energía. Compare con qué unidad pasó por el arranque con las unidades que simplemente esperaron para volver a conectarse. Para satélites conectados por cable, siga nuestras comprobaciones de backhaul Deco Ethernet. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-ethernet-backhaul/)

Si el Deco principal vuelve a ser accesible, tenga en cuenta el modelo, la versión de hardware, el firmware y el tiempo del incidente. Guarde un registro del sistema antes de reiniciar otro manual si la interfaz lo admite. Incluya si el módem o el portal del proveedor también se reiniciaron. La lista de verificación de inestabilidad de TP-Link explica qué evidencia reunir. [\[1\]](https://www.tp-link.com/us/support/faq/2428/)

## Una actualización de firmware se detuvo a mitad de camino

Se espera un reinicio durante una actualización exitosa. Una unidad que permanece inalcanzable después necesita una decisión diferente. Comprueba si la aplicación aún reporta una actualización en curso. Una vez que sepa que la instalación ha parado, revise la etiqueta del producto antes de considerar la recuperación.

| Modelo o situación | ¿Qué instrucciones se aplican? |
| --- | --- |
| Deco M5 o P7 | TP-Link describe un procedimiento de recuperación TFTP para estos modelos. |
| Otros modelos Deco soportados | TP-Link describe un procedimiento de recuperación basado en el navegador. Verifica su revisión exacta del hardware primero. |
| Versión de hardware deco o poco clara suministrada por el proveedor | Pida al proveedor o a TP-Link que identifique el firmware correcto antes de intentar la recuperación. |

Utilice la guía oficial de recuperación Deco sólo para una unidad que necesita recuperación. Una luz roja por sí sola es una mala razón para instalar un archivo de firmware. Algunas revisiones requieren una versión de recuperación específica antes de actualizar más; no sustituya un archivo de otro modelo o región. Si la unidad no puede mantener la energía, resolver ese problema primero. [\[1\]](https://www.tp-link.com/us/support/faq/2958/)

## Preguntas frecuentes

### ¿Reanudará el Deco pulsando Reset?

El botón de reinicio puede borrar la configuración de la unidad. Utilice el control de reinicio de la aplicación para un reinicio normal cuando la unidad es sensible. TP-Link explica ambas acciones. Guarde la configuración actual y la evidencia antes de dar cualquier paso que pueda borrarlas. Lea primero nuestras precauciones de reseteo de fábrica. [\[1\]](https://www.tp-link.com/us/support/faq/1457/) [\[2\]](https://routeriphub.com/es/howto/30-second-hard-factory-reset/)

### ¿Qué debo enviar apoyo si la culpa viene y va?

Comparta la hora exacta, si se recuperó por sí solo y un breve clip de la secuencia de inicio. Añada los detalles del adaptador original y el resultado de la segunda salida. Suministrar el número de serie y la prueba de compra privada si TP-Link soporte pide. No publiques etiquetas de dispositivos o detalles de cuentas públicamente.

## Cómo comprobamos esta guía

Revisamos los indicadores de inicio de TP-Link, los controles de reinicio programados y las instrucciones de recuperación específicas del modelo. No realizamos pruebas de hardware prácticas.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes TP-Link support documentation

Actualizado 30 dic 2026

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

- [¿Se reinicia, se reconecta o se queda atascado durante el inicio?](https://routeriphub.com/es/howto/tp-link-deco-keeps-restarting/#is-it-restarting-reconnecting-or-stuck-during-startup)
- [¿El reinicio ocurre a la misma hora todos los días?](https://routeriphub.com/es/howto/tp-link-deco-keeps-restarting/#does-the-restart-happen-at-the-same-time-every-day)
- [Un satélite sigue reiniciando](https://routeriphub.com/es/howto/tp-link-deco-keeps-restarting/#one-satellite-keeps-rebooting)
- [Cuando el Deco principal se reinicia, varias habitaciones pueden desconectarse](https://routeriphub.com/es/howto/tp-link-deco-keeps-restarting/#when-the-main-deco-restarts-several-rooms-can-go-offline)
- [Una actualización de firmware se detuvo a mitad de camino](https://routeriphub.com/es/howto/tp-link-deco-keeps-restarting/#a-firmware-update-stopped-halfway-through)
- [Preguntas frecuentes](https://routeriphub.com/es/howto/tp-link-deco-keeps-restarting/#frequently-asked-questions)
- [Cómo comprobamos esta guía](https://routeriphub.com/es/howto/tp-link-deco-keeps-restarting/#how-we-checked-this-guide)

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

- [Cómo conectar dispositivos inteligentes de 2,4 GHz a TP-Link Deco →](https://routeriphub.com/es/howto/connect-2-4-ghz-smart-devices-tp-link-deco/)
- [Cómo mejorar la velocidad de tu TP-Link Deco →](https://routeriphub.com/es/howto/tp-link-deco-slow-speed/)
- [Qué hacer si la aplicación TP-Link Deco no funciona →](https://routeriphub.com/es/howto/tp-link-deco-app-not-working/)
