# Cómo solucionar las desconexiones frecuentes de TP-Link Deco

Canonical HTML: https://routeriphub.com/es/howto/tp-link-deco-keeps-disconnecting/

Wi-Fi y redes mesh 12 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Respuesta rápida

Si su TP-Link Deco sigue desconectándose, deje un dispositivo conectado al Deco principal y comprueba un segundo dispositivo en la habitación donde cae el Wi-Fi. Cuando vuelva a ocurrir, intenta cargar una nueva página en ambos. ¿Qué dispositivo se mantiene en línea le dice dónde buscar primero.

[Imagen: Una luz de estado roja es una pista; comprueba el modelo exacto y si otros dispositivos todavía funcionan.]

Una luz de estado roja es una pista; comprueba el modelo exacto y si otros dispositivos todavía funcionan.

## ¿Qué se desactivó?

| Durante la deserción escolar | Por dónde empezar |
| --- | --- |
| El portátil cableado y el teléfono ambos pierden internet | Comprueba la conexión alimentando el Deco principal. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-keeps-disconnecting/#the-whole-house-loses-internet) |
| El portátil se mantiene en línea, pero varios dispositivos caen en una habitación | Prueba el satélite en esa habitación. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-keeps-disconnecting/#only-one-room-keeps-disconnecting) |
| La unidad se oscurece o se vuelve amarilla | Vigila si se reinicia. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-keeps-disconnecting/#the-lights-change-just-before-the-drop) |
| Sólo un teléfono cae mientras se mueve | Comprueba el interruptor entre las unidades. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-keeps-disconnecting/#one-phone-drops-while-other-devices-work) |
| La navegación funciona pero la aplicación reporta un corte | Actualizar el mapa de red. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-keeps-disconnecting/#why-does-the-deco-app-say-offline-when-the-internet-works) |

Antes de reiniciar el Deco principal, tenga en cuenta la hora y su color claro. Para un Deco principal inestable, TP-Link pide un registro del sistema dentro de una hora de la interrupción, antes de reiniciar la unidad. Guarde el registro ahora si está recolectando pruebas para el soporte. [\[1\]](https://www.tp-link.com/us/support/faq/2428/) [\[2\]](https://routeriphub.com/es/howto/tp-link-deco-keeps-disconnecting/#save-a-log-before-the-next-restart)

## Asegúrate de que está probando dos Decos diferentes

De pie junto al dormitorio Deco no significa que tu teléfono se ha cambiado a él. El teléfono puede seguir utilizando la unidad de abajo. Si ambos dispositivos de prueba están conectados al mismo Deco, puede perderse la falla en la otra habitación.

1. Encuentra el Deco principal. En una casa típica, es la que está conectada por cable a tu módem, terminal de fibra o puerta de enlace del proveedor de Internet. Las otras unidades son satélites.
2. Deje un portátil conectado a un puerto LAN de repuesto en el Deco principal y apague la conexión Wi-Fi del portátil. Si está utilizando Wi-Fi en ambos dispositivos, comprueba qué unidad se ha unido cada uno.
3. En la aplicación Deco, toque Cliente en línea, seleccione el dispositivo y busque Deco en Vinculado o Conectado. También puede abrir el mapa de red y comprobar la lista de clientes de cada unidad. TP-Link muestra ambos métodos en modelos compatibles. [\[1\]](https://www.tp-link.com/us/support/faq/3036/)
4. Apaga los datos móviles en tu teléfono de prueba para que no pueda cambiar a celular. Cuando la conexión se desplome, abre dos sitios web no relacionados en ambos dispositivos. Enciende los datos móviles y el Wi-Fi del portátil después.

Si tu aplicación no muestra la unidad vinculada, graba la prueba por habitación. Todavía puedes reducir el problema, pero no culpes a un Deco en particular. Ver Acceso a la aplicación Deco y resolución de problemas de descubrimiento. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-app-not-working/)

[Imagen: Utilice un dispositivo con cable como referencia mientras que un segundo dispositivo prueba la habitación donde cae el Wi-Fi.]

Utilice un dispositivo con cable como referencia mientras que un segundo dispositivo prueba la habitación donde cae el Wi-Fi.

## Toda la casa pierde internet

Si el portátil con cable y el teléfono dejan de cargar páginas, comprueba la conexión que alimenta el Deco principal. Un teléfono puede mantener su icono de Wi-Fi incluso cuando la conexión del proveedor se ha caído.

| Lo que puede probar durante el corte | Lo que el resultado te dice |
| --- | --- |
| La puerta de enlace de su proveedor tiene su propio Wi-Fi. Únase a ella y pruebe los mismos sitios con datos móviles apagados. | Si se cargan allí, el problema puede estar en la ruta Deco; comprueba el cable primero. Si también fallan, la conexión de puerta de enlace o proveedor puede estar en la falla. Comprueba si hay un corte del proveedor. |
| El portátil con cable todavía funciona, pero los dispositivos Wi-Fi en varias habitaciones fallan. | La conexión cableada principal de Deco funcionó en esta prueba. Comprueba si los dispositivos afectados comparten un satélite o pierden Wi-Fi mientras se mueven. |
| El módem o terminal de fibra tiene una nueva luz de falla. | Grabe su etiqueta y el tiempo de interrupción para su proveedor. Deje el cable de fibra conectado. |

Omitir la prueba Wi-Fi separada si tiene un módem plano o una puerta de enlace en modo puente. Después de guardar el registro, pruebe un cable Ethernet conocido entre los dos mismos puertos. Espere a lo largo del período en que la conexión suele caer antes de decidir el cable lo fijo.

## Sólo una habitación se mantiene desconectada

Abre el mapa de red y toque el satélite en esa habitación. Comprueba cómo se conecta con el resto de la malla. Ese enlace se llama *backhaul*. Las barras Wi-Fi de tu teléfono le dicen muy poco sobre ello.

### Si el satélite utiliza Wi-Fi

Mueva el satélite hacia un Deco que funciona. Un aterrizaje abierto a menudo le da una mejor prueba que la esquina de un dormitorio. TP-Link recomienda dos barras para la señal que el satélite recibe de su fuente Deco. Comprueba que la lectura en la aplicación. [\[1\]](https://www.tp-link.com/us/support/faq/1446/)

Vuelve al punto de problemas original con el teléfono. Confirma que el teléfono todavía está usando el satélite, luego repite la actividad que normalmente falla. Si solo pruebas junto a la unidad reubicada, no sabrás si el dormitorio todavía tiene cobertura.

[Imagen: Mueva un satélite inalámbrico a una ubicación abierta más cerca de un Deco que funciona, luego pruebe el punto de problema original.]

Mueva un satélite inalámbrico a una ubicación abierta más cerca de un Deco que funciona, luego pruebe el punto de problema original.

### ¿El problema sigue a la unidad o se queda en la habitación?

Si tienes dos satélites inalámbricos, etiquetarlos A y B. Intercambia sus ubicaciones, manteniendo cada uno con su propio adaptador de energía. Deja el Deco principal en su lugar. Recuerda que los nombres de la habitación en la aplicación todavía pueden describir las ubicaciones antiguas.

| Después del intercambio | Qué comprobar a continuación |
| --- | --- |
| Una gota de nuevo en su nueva habitación. B trabaja en el viejo lugar de problemas. | El problema siguió a A y su adaptador. Comprueba la potencia y comparta el resultado con TP-Link antes de reemplazar el hardware. |
| B ahora cae en la habitación original. A se queda en línea. | La ubicación es el factor común. Pruebe otra salida allí y comprueba la señal del satélite de vuelta a la malla. |
| Ambos permanecen en línea por ahora. | Repetir la prueba en el momento habitual de problemas. Mover las unidades también las reinicia, por lo que una pequeña mejora puede ser engañosa. |

Si sólo tienes un satélite, pruébalo en la misma habitación que el Deco principal primero. Una conexión estable allí te da una razón para experimentar con la colocación antes de gastar dinero en un reemplazo.

### Si el satélite utiliza Ethernet

Si la aplicación muestra Wi-Fi a pesar de un cable conectado, pase temporalmente por alto el conector de pared y cambie con un cable conocido entre los dos Decos. Desconecta el cable antiguo del satélite primero. Deje el cable de Internet principal de Deco en su lugar.

En modo router, mantenga satélites cableados en el lado LAN del Deco principal. El modo punto de acceso también permite conexiones a través de la LAN del router aguas arriba. La guía de cableado de TP-Link muestra ambos diseños. [\[1\]](https://www.tp-link.com/us/support/faq/1794/)

Si la conexión directa permanece en línea, ponga el cable original, ejecute la pared y vuelva a cambiar a la ruta uno a la vez. Comprueba el mapa después de cada cambio. Si todavía muestra Wi-Fi, siga la revisión de puerto de Deco Ethernet y cambie problemas. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-ethernet-backhaul/)

## Las luces cambian justo antes de la caída

Observe un ciclo completo. Una luz que se apaga y luego se vuelve amarilla sólida durante los puntos de arranque hacia la energía o un reinicio; un período programado de apagado de LED por sí solo no lo hace. Un satélite que permanece encendido y pulsa rojo requiere una prueba diferente.

| Modelo deco | Luz para ver | Primera comprobación |
| --- | --- | --- |
| M4 | Pulsante rojo | Comprueba el enlace al Deco principal. El blanco estable es el estado normal conectado. |
| M5 | Rojo sólido | Esta es una indicación de falla general. Pruebe un segundo dispositivo y comprueba el Deco principal antes de mover nada. |
| X20, X55, XE75 y BE85 | Pulsando rojo en un satélite | Comprueba su ruta de origen inalámbrico o Ethernet. Solo el rojo sólido da menos información. |

Utilice la guía Deco de luz roja si la luz permanece roja. El comportamiento de la luz M5 puede diferir entre revisiones de hardware, por lo que consulte el manual de la unidad exacta antes de sacar conclusiones. Comprueba la gráfica LED para su revisión de modelo y hardware antes de interpretar un patrón diferente. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-red-light/) [\[2\]](https://www.tp-link.com/us/support/faq/1464/)

Para reiniciar de nuevo, comprueba el adaptador de alimentación original y pruebe una toma de corriente de pared de trabajo conocido. Si la unidad está instalando firmware, deja que termine antes de desconectar nada.

## Un teléfono cae mientras otros dispositivos funcionan

Si una llamada se corta en las escaleras, intenta la misma llamada mientras se queda quieto en cada extremo de la ruta. Luego camine de nuevo con un segundo teléfono. Comprueba qué Deco cada teléfono utiliza antes y después de la caída.

Un teléfono que funciona en ambas habitaciones pero cae durante la caminata puede estar luchando para cambiar entre las unidades. Si sólo un teléfono lo hace, comience con el software de ese teléfono y la configuración de Wi-Fi. Deje el resto de la malla sin cambios mientras se compara.

Para una cámara estacionaria que se conecta a un distante Deco, busque Clientes en línea → cámara → Preferencia de conexión. En los sistemas compatibles, pruebe una unidad más cercana. Confirme que la cámara realmente cambia y permanece en línea. Volver a Auto si el cambio no ayuda. [\[1\]](https://www.tp-link.com/us/support/faq/3480/)

## Guardar un registro antes de reiniciar el siguiente

En un Deco que soporta la gestión web, conecta localmente y abre `tplinkdeco.net` o [192.168.68.1](https://routeriphub.com/es/ip/192-168-68-1/) si esa es todavía su dirección. En modo de punto de acceso, comprueba la lista de clientes del router de origen para la dirección asignada del Deco.

1. Confirme que está en la página de inicio de sesión de su propio Deco. Detenga la sesión antes de introducir una contraseña si encuentra una advertencia inesperada de privacidad o certificado, y verifica la dirección y las instrucciones del modelo. Inicie sesión con la contraseña del propietario TP-Link ID.
2. Abrir avanzado → Sistema → Registro del sistema. Establecer tipo de registro a TODOS y elegir Guardar en local.
3. Busca Descargas para el registro exportado. Compártelo en privado a través de tu caso de soporte. Si la página no se abre, sigue la guía de acceso web Deco. [\[1\]](https://www.tp-link.com/us/support/faq/4825/) [\[2\]](https://routeriphub.com/es/howto/access-tp-link-deco-without-app/)

Si el panel de control local y la aplicación no están disponibles, recoja el tiempo, el patrón de luz, las salas afectadas y lo que siguió funcionando en su lugar. No reinicia sólo para obtener un registro.

Una nota de soporte útil describe lo que seguía funcionando. Por ejemplo, “A las 8:10 p.m. Este, ambos dispositivos de dormitorio perdieron Internet durante 45 segundos. El portátil conectado a las páginas principales de Deco mantuvo carga. El dormitorio X55 pulsaba rojo y se reconectaba por sí solo.”

## Preguntas comunes sobre deserción escolar Deco

### ¿Por qué la aplicación Deco dice fuera de línea cuando el Internet funciona?

El mapa puede estar desactualizado. Comprueba que un dispositivo de trabajo está conectado a través de la unidad marcada sin conexión. A continuación, pulse esa unidad en la aplicación y seleccione Comprobar de nuevo si está disponible. TP-Link también sugiere tirar hacia abajo para actualizar el mapa o reabrir la aplicación. [\[1\]](https://www.tp-link.com/us/support/faq/1898/)

### ¿Debo actualizar el firmware de Deco o restablecerlo en fábrica?

Guarde el registro primero. Una vez que la red y la potencia estén estables, comprueba Más → Sistema → Actualizar Deco en la aplicación y siga las indicaciones para cualquier actualización de firmware disponible. Un reset de fábrica borra la configuración y puede hacer que un problema intermitente sea más difícil de reproducir. Déjelo para un paso de recuperación específico. No interrumpa la energía o la red mientras se instala el firmware. [\[1\]](https://www.tp-link.com/us/support/faq/1599/)

**Cómo comprobamos esta guía**

Comprobamos las luces de estado, listas de clientes e instrucciones de registro con las guías de soporte Deco de TP-Link. No realizamos pruebas de hardware prácticas.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes TP-Link Deco support documentation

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

- [¿Qué se desactivó?](https://routeriphub.com/es/howto/tp-link-deco-keeps-disconnecting/#what-went-offline)
- [Asegúrate de que está probando dos Decos diferentes](https://routeriphub.com/es/howto/tp-link-deco-keeps-disconnecting/#make-sure-youre-testing-two-different-decos)
- [Toda la casa pierde internet](https://routeriphub.com/es/howto/tp-link-deco-keeps-disconnecting/#the-whole-house-loses-internet)
- [Sólo una habitación se mantiene desconectada](https://routeriphub.com/es/howto/tp-link-deco-keeps-disconnecting/#only-one-room-keeps-disconnecting)
- [Las luces cambian justo antes de la caída](https://routeriphub.com/es/howto/tp-link-deco-keeps-disconnecting/#the-lights-change-just-before-the-drop)
- [Un teléfono cae mientras otros dispositivos funcionan](https://routeriphub.com/es/howto/tp-link-deco-keeps-disconnecting/#one-phone-drops-while-other-devices-work)
- [Guardar un registro antes de reiniciar el siguiente](https://routeriphub.com/es/howto/tp-link-deco-keeps-disconnecting/#save-a-log-before-the-next-restart)
- [Preguntas comunes sobre deserción escolar Deco](https://routeriphub.com/es/howto/tp-link-deco-keeps-disconnecting/#common-questions-about-deco-dropouts)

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

- [Qué hacer si faltan opciones de configuración en PLDT Home WiFi →](https://routeriphub.com/es/howto/pldt-home-wifi-settings-missing/)
- [Qué hacer si las opciones de Wi-Fi de Xfinity aparecen deshabilitadas →](https://routeriphub.com/es/howto/xfinity-wifi-settings-grayed-out/)
- [Cómo ver quién está conectado a tu Wi-Fi →](https://routeriphub.com/es/howto/see-who-is-connected-to-wifi/)
