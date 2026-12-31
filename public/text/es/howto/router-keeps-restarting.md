# Qué hacer si el router se reinicia constantemente

Canonical HTML: https://routeriphub.com/es/howto/router-keeps-restarting/

Wi-Fi y redes mesh 6 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Un corto tiempo de funcionamiento del sistema le indica cuándo se inició el router, no por qué se reinicia.]

Un corto tiempo de funcionamiento del sistema le indica cuándo se inició el router, no por qué se reinicia.

La próxima vez que el Internet vuelve, comprobar el tiempo de funcionamiento del sistema de tu router antes de desconectar cualquier cosa. Un temporizador que se reinicia alrededor de la interrupción sugiere que el router se reinicia. Si se mantiene la cuenta, el router puede haber permanecido encendido mientras Wi-Fi, el módem, o la conexión a Internet se cayó. La distinción le indica qué comprobar a continuación.

## Atrapa al próximo abandono

Observe la hora en tu teléfono cuando la conexión disminuye. Comprueba un segundo dispositivo si puede. ¿Ha perdido Wi-Fi, o todavía está conectado pero no puede cargar un sitio web? Una computadora con cable es una comparación especialmente útil si uno ya está conectado. No reinicia el router sólo para obtener una lectura. Su propio reinicio restablecerá el temporizador. Para los sistemas de malla TP-Link, comprueba si un Deco está realmente reiniciando. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-keeps-restarting/)

Cuando la red vuelva, abre la configuración del router desde tu red doméstica. Si no conoce la dirección, busque la página de configuración del router. Busque el tiempo de funcionamiento del sistema, tiempo de funcionamiento o una etiqueta similar en Estado, administración o registro del sistema. Utilice el router principal para un corte de casa completo. Si sólo se ha caído un nodo de malla, comprueba ese nodo por separado si su sistema muestra su estado. [\[1\]](https://routeriphub.com/es/howto/access-my-router-settings-page/)

## ¿Qué tiempo de actividad deberías leer?

Dos temporizadores pueden sentarse en la misma pantalla. El tiempo de funcionamiento del sistema cuenta desde el último inicio del router. El temporizador WAN rastrea la conexión a Internet o el enlace al módem, dependiendo del modelo. Puede empezar de nuevo mientras el router sigue funcionando.

| router | Dónde buscar |
| --- | --- |
| **ASUS con ASUSWRT** | Abre el registro del sistema → Registro general y leer **Uptime**. Si [192.168.50.1](https://routeriphub.com/es/ip/192-168-50-1/) es la dirección actual de tu router, úselo para llegar a la interfaz web. |
| **NETGEAR RAX50 y RAX50v2** | Abrir avanzado → Puerto de Internet → Mostrar estadísticas. Leer el tiempo de actualización del sistema por encima de la tabla. La columna Tiempo de actualización pertenece a puertos individuales. |

Los nombres de menú varían según el modelo. En estos modelos Nighthawk, el temporizador de puerto WAN comienza de nuevo cuando el puerto recupera su enlace. En ASUS, **System Time** es el reloj, que puede estar mal antes de sincronizarse; use **Uptime** y el tiempo que usted anotó en tu teléfono. [\[1\]](https://www.downloads.netgear.com/files/GDC/RAX50/RAX50_UM_EN.pdf#page=99)

## ¿El reinicio se alineó con el corte?

Supongamos que tu conexión se desplomó a las 8:14 p.m. y volvió a las 8:17 p.m. Usted abre la configuración a las 8:20 p.m., y ve cinco minutos de tiempo de funcionamiento del sistema. Cinco minutos antes de las 8:20 es 8:15 p.m., justo en el medio del corte.

Ahora supongamos que la misma pantalla muestra cinco días de tiempo de funcionamiento del sistema y cinco minutos en el puerto WAN. El router se mantuvo en el apagón. El enlace WAN volvió alrededor de las 8:15 p.m. Eso ayuda a reducir los controles, pero no te dice por qué el enlace se cayó.

## ¿Qué siguió funcionando cuando cayó Internet?

| Lo que notaste | Qué comprobar a continuación |
| --- | --- |
| **El tiempo de funcionamiento del sistema comenzó de nuevo durante el corte** | Comprueba si hay un programa de reinicio o actualización de firmware. Si ninguno de los dos encaja, comprueba la energía y la ventilación. |
| **Sólo el temporizador WAN comenzó de nuevo** | Comprueba que el cable del módem está sentado en ambos extremos. Busque una desconexión al mismo tiempo en el registro de cualquiera de los dispositivos. |
| **Ethernet siguió funcionando mientras el Wi-Fi desapareció** | Comprueba el horario de Wi-Fi. Si sólo ocurre en una parte de la casa, compare Wi-Fi en dos ubicaciones. [\[1\]](https://routeriphub.com/es/howto/wifi-slow-in-one-room/) |
| **Un teléfono se cayó mientras otro dispositivo junto a él se mantuvo en línea** | Intenta reconectar ese teléfono. Si vuelve a ocurrir, comprueba si el mismo teléfono cae en una red diferente. |
| **Sólo un nodo de malla se desactivó** | Comprueba la potencia de esa unidad y la conexión al router principal. En un sistema Deco, comprueba que unidad Deco tiene una luz roja. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-red-light/) |

[Imagen: ¿Qué siguió funcionando cuando cayó Internet?]

¿Qué siguió funcionando cuando cayó Internet?

[Imagen: Si el temporizador de puerto WAN se reinicia, comprueba el cable entre el puerto WAN del router y el módem o caja de fibra.]

Si el temporizador de puerto WAN se reinicia, comprueba el cable entre el puerto WAN del router y el módem o caja de fibra.

Ambos temporizadores pueden seguir contando a través de un corte de Internet. Si los dispositivos cableados e inalámbricos pierden internet juntos, intenta abrir la página local del router durante el corte. Vea cómo llegar a la configuración del router sin servicio de Internet. Grabe el estado de Internet que se muestra allí y las luces en el módem o caja de fibra. Para un módem de cable independiente, vea cómo llegar a su página de estado detrás de un router. [\[1\]](https://routeriphub.com/es/howto/access-router-settings-without-internet/) [\[2\]](https://routeriphub.com/es/howto/access-cable-modem-behind-router/)

## ¿Por qué mi router se reinicia a la misma hora cada noche?

Comprueba el reloj y la zona horaria del router, a continuación, comparar el día y la hora de la interrupción con su horario de reinicio. Un horario Wi-Fi puede apagar la señal inalámbrica mientras el router se mantiene en marcha. Ethernet puede seguir trabajando a través de ese tipo de interrupción.

| Modelo de ejemplo | Reiniciar el horario |
| --- | --- |
| **ASUS ZenWiFi XT9** | Aplicación ASUS Router → Configuración → Configuración del sistema → Reinicio de la programación |
| **TP-Link Archer AX20 V1** | Interfaz web → Avanzado → Sistema → Reinicio → Reiniciar Programa |
| **TP-Link Deco M5 (firmware soportado)** | Deco app → Más → Sistema → Reiniciar Programa |

Si un horario coincide, guarde una captura de pantalla y apague ese horario para un ciclo. Comprueba si el tiempo de actividad pasa la interrupción habitual. Si lo hace, puede dejar el horario apagado o moverlo a una hora más silenciosa.

Para un solo reinicio nocturno, comprueba el historial del firmware. El router puede haber reiniciado para terminar de instalar una actualización. Deje las actualizaciones de seguridad automáticas habilitadas.

## Qué intentar si los reinicios son aleatorios

Guarde la lectura de tiempo de actividad y cualquier entrada de registro alrededor del corte. Luego cambie una cosa a la vez.

1. Comprueba la fuente de alimentación. Utilice el adaptador original o un reemplazo aprobado para su modelo. Deje de usar un adaptador o cable dañado. Si ambos se ven intactos, comprueba el enchufe y pruebe una salida de pared diferente. Tenga en cuenta el tiempo que lo movió para que pueda tener en cuenta ese reinicio.
2. Dele al router espacio para enfriar. Despeja los respiraderos y sácalo del módem o de un armario cerrado. Si por lo general se reinicia durante una noche de transmisión, comprueba si pasa una noche similar en el nuevo lugar.
3. Comprueba el firmware. Si la energía es estable, busque una actualización de firmware para su modelo exacto y revisión de hardware. Si el router sigue en bicicleta a través de sus luces de inicio y no se mantendrá encendido, omita la actualización y el soporte de contacto. La pérdida de energía durante la instalación puede dañar el firmware. [\[1\]](https://routeriphub.com/es/howto/check-router-security-updates/)

Si esto comenzó el día que cambiaste un ajuste, deshacer ese cambio si es seguro hacerlo.

## Antes de presionar Reset

Un restablecimiento de fábrica borra la configuración. Si su proveedor de Internet administra la puerta de enlace, pregunte si sus registros muestran un reinicio o una caída de línea en el momento de grabar. Para un router que se administra, guardar lo que tendrá que configurar de nuevo antes de considerar un restablecimiento.

Aquí hay un mensaje de ejemplo que puede adaptar.

Internet cayó en Ethernet y Wi-Fi de 8:14 a 8:17 p.m. A las 8:20 p.m., el router mostró cinco minutos de tiempo de funcionamiento del sistema. No lo desconecté. No se programó ningún reinicio.

Añadir la fecha, zona horaria, modelo de router y versión de firmware. Si el tiempo de funcionamiento del sistema se mantuvo contando, incluir esa lectura en su lugar.

## Preguntas frecuentes

### ¿Puedo decir qué pasó si ya desenchufé el router?

Una vez que haya desconectado el router, el temporizador actual no puede decirle si también se reinicia antes. Comprueba si hay eventos anteriores en cualquier registro guardado o el historial de interrupción de su proveedor. Si no hay registro, captura el temporizador antes de desconectar cualquier cosa la próxima vez que suceda.

### ¿Qué pasa si no puedo encontrar tiempo de funcionamiento del sistema?

Busque una entrada de inicio en el registro del sistema. Si no puede encontrar uno, tenga en cuenta si las luces del router repiten su secuencia normal de inicio y si un dispositivo con cable cae al mismo tiempo. Esos detalles dan al equipo de apoyo una manera de comprobar su informe en sus registros.

### ¿Un corto tiempo de actividad significa que necesito un nuevo router?

No. Un corto tiempo de actividad le dice que el router comenzó recientemente. No puede distinguir un corte de energía breve de un accidente de software. Si se reinicia repetidamente con una fuente de alimentación confiable, respiraderos claros y sin calendario de coincidencia, envíe las notas de corte al fabricante o su proveedor y pregunte sobre reparación o reemplazo.

*Las rutas de menú se basan en la documentación ASUS, NETGEAR y TP-Link. Los tiempos de interrupción son un ejemplo trabajado, no resultados de pruebas.*

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes ASUS Support, the NETGEAR RAX50/RAX50v2 manual, and TP-Link model documentation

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

- [Atrapa al próximo abandono](https://routeriphub.com/es/howto/router-keeps-restarting/#catch-the-next-dropout)
- [¿Qué tiempo de actividad deberías leer?](https://routeriphub.com/es/howto/router-keeps-restarting/#which-uptime-should-you-read)
- [¿El reinicio se alineó con el corte?](https://routeriphub.com/es/howto/router-keeps-restarting/#did-the-restart-line-up-with-the-outage)
- [¿Qué siguió funcionando cuando cayó Internet?](https://routeriphub.com/es/howto/router-keeps-restarting/#what-kept-working-when-the-internet-dropped)
- [¿Por qué mi router se reinicia a la misma hora cada noche?](https://routeriphub.com/es/howto/router-keeps-restarting/#why-does-my-router-restart-at-the-same-time-every-night)
- [Qué intentar si los reinicios son aleatorios](https://routeriphub.com/es/howto/router-keeps-restarting/#what-to-try-if-the-restarts-are-random)
- [Antes de presionar Reset](https://routeriphub.com/es/howto/router-keeps-restarting/#before-you-press-reset)
- [Preguntas frecuentes](https://routeriphub.com/es/howto/router-keeps-restarting/#frequently-asked-questions)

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

- [ASUS Router App Not Working →](https://routeriphub.com/es/howto/asus-router-app-not-working/)
- [ASUS Router Speedtest →](https://routeriphub.com/es/howto/asus-router-speedtest-not-working/)
- [Windows 11 Wi-Fi After Sleep →](https://routeriphub.com/es/howto/windows-11-wifi-disconnects-after-sleep/)
