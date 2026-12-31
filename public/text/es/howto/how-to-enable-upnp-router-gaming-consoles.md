# Cómo activar UPnP en el router para consolas de videojuegos

Canonical HTML: https://routeriphub.com/es/howto/how-to-enable-upnp-router-gaming-consoles/

Seguridad y DNS 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Cuándo activar UPnP]

Cuándo activar UPnP

Si una consola no puede alojar un lobby o unirse a un chat de fiesta, ejecute su prueba NAT antes de cambiar tu router. Pruebe Universal Plug and Play (UPnP) sólo en una red doméstica de confianza que administra. Habilitarlo en el router haciendo NAT, volver a probar la consola y apagarlo si el problema no mejora.

**Respuesta rápida: Cómo activar UPnP para consolas de juegos**

Abre la página de administración de su propio router o aplicación y encuentre su interruptor UPnP, a menudo bajo NAT o configuración avanzada. Guarde el cambio, reinicia el juego afectado y compare el resultado NAT de la consola y la función que estaba fallando. Si ambos trabajaron antes, deja el escenario en paz.

## Lo que hace la UPnP

Cuando un juego o consola compatible necesita una conexión directa entrante, puede pedir un router con UPnP habilitado para una asignación de puertos. El router traduce el tráfico que llega a ese puerto a un dispositivo en particular en tu red doméstica. Sin la asignación, el router normalmente no tiene forma de saber qué dispositivo debe recibir una conexión no solicitada.

Esto importa más cuando estás alojando una sesión o conectas directamente con otro jugador. Algunos juegos utilizan servidores dedicados o tráfico de retransmisión en su lugar, y pueden funcionar bien con UPnP off. Una asignación en el router de tu casa no cambia la señal Wi-Fi, hace que las descargas sean más rápidas o altera la configuración de tu proveedor de Internet.

## Cuándo activar UPnP

Prueba lo que está fallando antes de cambiar nada. Es posible descargar una actualización y todavía tiene problemas de alojamiento. También es posible ver un resultado NAT menos permisivo mientras los juegos y chat que utilizas funcionan normalmente.

| Lo que ves | Qué comprobar primero |
| --- | --- |
| Un juego no puede conectarse, pero otros funcionan | Revisa el estado de servicio del juego y prueba otro vestíbulo. Un cambio en todo el router es un primer paso pobre para un corte único. |
| El matchmaking o el chat de fiesta fallan repetidamente, y la consola marca NAT restrictivo | Tenga en cuenta el resultado NAT actual. Una prueba UPnP corta en su propia red de confianza puede ayudar a separar un problema de asignación de otras causas. |
| Los juegos se desfasan o la consola pierde Wi-Fi | Pruebe Ethernet si está disponible y repita la misma actividad. Si las gotas se detienen en el cable, investigue Wi-Fi antes de cambiar NAT. |
| Xbox informa de Doble NAT, o tienes una pasarela ISP más tu propio router | Identificar qué cajas están en modo router. Una asignación en sólo una puede no llegar a través de la otra. |

Si estás jugando en un dormitorio, hotel o en otra red que no administras, deja su configuración en paz y pregúntale al operador de red qué soporta.

## Cómo activar UPnP en un router estándar

[Imagen: Cómo activar UPnP en un router estándar]

Cómo activar UPnP en un router estándar

### Conéctese a tu red local

Únete a tu principal Wi-Fi o usa Ethernet. Si la consola está en una red de invitados, comprueba a qué red está conectada. No deshabilites el aislamiento de invitados para forzar la prueba. En una red doméstica de confianza, conecta la consola a la red principal para una prueba similar.

### Abre su portal de gestión de routers

Utilice la aplicación oficial de tu **router**, o comprueba la dirección Router o **Default Gateway** en un dispositivo conectado e inscríbala en la barra de direcciones del navegador. Vea cómo encontrar su IP del router si no lo sabe. Antes de introducir una contraseña, confirme que la página de inicio de sesión o la página de estado coincide con tu dispositivo. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/)

### Inicie sesión con credenciales de administrador

Utilice las credenciales de administrador del router que ha establecido o la cuenta del proveedor para la aplicación oficial. Su contraseña Wi-Fi puede ser diferente. Si la página local esperada no se abre, utilice la guía de resolución de problemas del inicio de sesión del router en lugar de adivinar una dirección diferente o saltarse una advertencia de certificado inesperada. [\[1\]](https://routeriphub.com/es/howto/why-is-192-168-1-1-not-working/)

### Navegar al menú UPnP

Utilice el router NAT, que puede ser la puerta de enlace ISP incluso cuando su malla proporciona el Wi-Fi. Una malla en modo puente o punto de acceso normalmente no es el dispositivo haciendo NAT. Consulte el manual para el modelo exacto si la configuración no es donde usted espera.

### Enciende y ahorra

Note su estado de inicio, encienda el interruptor y guarde. Reabra la pantalla para comprobar que se mantuvo encendida. Mantenga la configuración de firewall y administración remota como estaban. Si UPnP ya está activado, no añada reglas manuales encima para ver qué palos; muévase a las comprobaciones de resolución de problemas que se encuentran a continuación.

### Reiniciar la consola de router y juegos

Cierra completamente el juego y reinicia la consola si la primera reprueba no cambia. Reinicia el router sólo si sus instrucciones lo requieren o necesita descartar un estado rancio; hacerlo desconecta brevemente a todos. Esperar a que el acceso a Internet regrese, luego volver a ejecutar la prueba NAT y volver a probar el mismo vestíbulo o chat.

## Activar UPN en las marcas populares de routers

| router o aplicación | Dónde buscar modelos soportados | Qué confirmar |
| --- | --- | --- |
| TP-Link Archer | **Avanzado → Reenvío NAT → UPnP** | Coincide con tu modelo de Archer y revisión de hardware. Si hay una lista de servicios, muestra lo que el router ha mapeado, no si un amigo puede unirse. |
| TP-Link Deco | Más → Avanzado → Reenvío NAT → UPnP en la aplicación Deco | Si tu Deco es un punto de acceso, revisa el router de origen en su lugar. |
| NETGEAR Nighthawk u Orbi | Avanzado → Configuración avanzada → UPnP en modelos que lo exponen | Deje la configuración de publicidad en sus valores existentes mientras se prueba. Cambie sólo el interruptor UPnP. |
| ASUS RT-Series o ROG Rapture | WAN → Conexión a Internet → Activar UPnP en interfaces web ASUS compatibles | Busque en la configuración de conexión a Internet WAN, no en la página de Servidor Virtual separada. |
| Linksys Velop o Hydra | Conectividad → Administración en interfaces web Smart Wi-Fi compatibles | La disponibilidad del menú varía. No active opciones no relacionadas como permitir que los dispositivos locales deshabiliten el acceso a Internet. |
| Spectrum Wi-Fi 6 routers | Configuración avanzada para el router asignado en Mi Spectrum, cuando esté disponible | Si falta el interruptor, comprueba la documentación de Spectrum para su equipo. No asuma que todas las puertas de Spectrum lo ofrecen. |

[Imagen: Activar UPN en las marcas populares de routers]

Activar UPN en las marcas populares de routers

## Cómo verificar el tipo NAT en consolas de juegos

| Consola | Dónde realizar el ensayo | Cómo interpretarlo |
| --- | --- | --- |
| PlayStation 5 (PS5) | **Configuración → Red → Estado de conexión → Prueba de conexión a Internet** | El tipo 3 puede interferir con algunas funciones de conexión. El tipo 2 puede funcionar detrás de un router casero y no prueba que UPnP esté encendido. No persigas el tipo 1 llevando la consola fuera del cortafuegos. |
| Xbox Series X ⁇ S y Xbox One | **Configuración → General → Configuración de red → Tipo de prueba NAT** | Grabar abierto, moderado o estricto, y anotar cualquier mensaje separado de doble NAT o UPnP no exitoso. Probar multijugador o chat de partido por separado. |
| Conmutador Nintendo | **Configuración del sistema → Internet → Prueba de conexión** | Grabe el resultado NAT de grado de letra. Los resultados no se traducen directamente a las etiquetas de Xbox o PlayStation; compare antes y después en el mismo Switch. |

Prueba justa antes y después: Mantenga la consola en la misma red Wi-Fi o conexión Ethernet para ambas ejecuciones. Escriba el resultado NAT y el mensaje de error, luego utilice la misma cuenta de juego y pruebe la misma actividad con el mismo amigo si es posible. Si cambias la conexión Wi-Fi, cambias de servidor de juegos y cambias de configuración UPnP a la vez, no sabrás qué cambio importa.

La prueba de red de una consola puede indicar si se puso en línea y qué tipo de resultado NAT vio. No puede confirmar el comportamiento de cada juego de lobby o chat. Por ejemplo, el fracaso de la conexión a PlayStation Network es una observación diferente de la de iniciar sesión con éxito y no poder unirse al lobby de un solo amigo.

Si la etiqueta NAT mejora pero el síntoma original sigue ahí, comprueba el estado del juego o plataforma y el mensaje de error exacto. Por el contrario, si la característica funciona aunque la etiqueta no haya cambiado, una etiqueta diferente no es una razón por sí misma para hacer más cambios.

## UPnP vs. Reenvío manual de puerto: ¿Cuál debe usar?

| Pregunta | UPnP | Reenvío manual de puertos |
| --- | --- | --- |
| ¿Quién elige lo que se mapea? | Una aplicación o dispositivo compatible le pide al router una asignación. | Usted especifica el servicio y el dispositivo usted mismo. |
| ¿Qué sucede después de la sesión? | La vida y la limpieza dependen del cliente y del router; no asuma que la entrada desaparece inmediatamente. | La regla generalmente permanece configurada hasta que la elimine o deshabilite. |
| ¿Qué pasa si dos consolas necesitan el mismo puerto externo? | Un router no puede enviar un puerto externo y protocolo a dos dispositivos a la vez. Un juego que utiliza alternativas puede seguir funcionando. | Una regla fija apunta a un destino. No la duplique para otra consola. |
| ¿Arregla NAT fuera de tu router de casa? | No. | No. |

Deje ambos apagados cuando sus juegos ya funcionan. Si la prueba de la consola y sus síntomas apuntan a NAT, intenta un cambio a la vez. El [reenvío manual de puertos](https://routeriphub.com/es/howto/port-forwarding-gaming-servers/) es una opción separada para un servicio documentado, no un sustituto automático cuando el interruptor UPnP falta.

## Solución de problemas UPnP & NAT

Dos routers en una fila: Una pasarela ISP puede estar enrutando incluso cuando se utiliza una malla separada para Wi-Fi. Comprueba el modo de funcionamiento de ambos dispositivos y si la dirección de Internet del router descendente viene de la pasarela ISP. No hay necesidad de restablecer ninguna de las dos casillas para identificar ese arreglo. Si solo necesita el segundo dispositivo para la cobertura, comprueba si admite el modo de punto de acceso y qué características pierde en ese modo. Pregúntele a su proveedor antes de cambiar su equipo. [\[1\]](https://routeriphub.com/es/howto/two-routers-access-point-mode/)

Una consola funciona, un segundo no: Prueba cada consola por sí sola, luego prueba ambas al mismo tiempo. Si el fallo aparece sólo cuando ambos están jugando, busca una opción de juego o consola documentada para esa situación. Tenga en cuenta que el dispositivo falla y evite apilar reglas manuales en la parte superior de UPnP; eso hace que sea más difícil saber qué asignación está usando el router.

NAT del lado del proveedor: Si no hay un segundo router de inicio y tu puerta de enlace muestra una dirección WAN compartida, pregunta al proveedor si tu servicio utiliza NAT de grado de operador (CGNAT). Dale al proveedor el resultado de tu consola y el mensaje de error en lugar de asumir que necesitas pagar una dirección estática.

UPnP ya está encendido, pero no ayuda: Confirmar que la consola está en la red de ese router, comprobar si hay una actualización de firmware del fabricante y volver a probar después de reiniciar la consola. Si tu router muestra una lista de asignación, una entrada relevante te dice que el router aceptó una solicitud, no que los pares externos puedan llegar a ella. Una lista vacía mientras el juego está cerrado dice muy poco.

Ya has terminado de probar: Restaura la configuración original si no hubo una mejora clara. Mantén a administración remota y DMZ fuera de esta prueba, y no deshabilites el firewall del router. En routers con una red de invitados adecuadamente aislada, mantenga a los visitantes y dispositivos en los que no confías separados de la red principal. [\[1\]](https://routeriphub.com/es/howto/guest-wifi-network-setup/)

### Referencias del fabricante

- [TP-Link: UPnP en Archer y Deco](https://www.tp-link.com/us/blog/2531/)
- [NETGEAR: Configuración UPnP](https://kb.netgear.com/24306/What-is-UPnP-and-how-do-I-enable-it-on-my-NETGEAR-router)
- [ASUS: Ajustes de WAN](https://www.asus.com/us/support/faq/1011715/)
- [Linksys: Configuración de conectividad Wi-Fi inteligente](https://support.linksys.com/kb/article/292-en/)
- [Spectrum: Configuración avanzada en mi espectro](https://www.spectrum.net/support/internet/managing-advanced-settings-my-spectrum-app)
- [PlayStation: prueba de conexión PS5](https://www.playstation.com/en-au/support/error-codes/ps5/np-104627-0/)
- [Nintendo: prueba de conexión](https://en-americas-support.nintendo.com/app/answers/detail/a_id/22462/~/how-to-use-the-internet-connection-test-on-nintendo-switch)

## FAQs

### ¿Qué es UPNP en un router y por qué es importante para los juegos?

En routers compatibles, UPnP permite que una consola solicite automáticamente una asignación de puertos entrantes. Puede importar ciertas características de pares, como alojar o unirse a un vestíbulo en particular. Un juego que utiliza un relé o un servidor dedicado puede funcionar bien con la función apagada.

### ¿Habilitar UPnP da a mi consola un tipo de NAT abierto?

Puede cambiar el resultado, pero no hay garantía. El juego, el router y cualquier NAT de aguas arriba importan todos. Compare el informe de la misma consola antes y después, y comprueba si la función de multijugador o chat específica ahora funciona.

### ¿Es seguro activar UPnP en un router casero?

Hay una compensación: las aplicaciones locales que pueden llegar al servicio UPnP del router pueden solicitar asignaciones también. Déjela fuera cuando no la necesite. Si lo usas, mantén el router actualizado, usa una red doméstica de confianza y revisa lo que el router ha mapeado si muestra una lista.

### ¿Debo usar UPnP o reenvío manual de puerto para juegos de consola?

Para un problema NAT específico, comience con la guía de diagnóstico del fabricante de consolas. En un router casero que administra, una prueba UPnP reversible es más fácil de comparar que añadir un paquete de reglas. Prueba solo un método a la vez.

### ¿Qué debo hacer si mi router no tiene una configuración UPnP?

Busque su modelo exacto y modo de operación, luego comprueba la página oficial de soporte de la aplicación o del proveedor. Un punto de acceso puede no mostrar el interruptor porque una caja diferente maneja el enrutamiento. Si el proveedor no ofrece la configuración, pregunte qué soporta en lugar de buscar un menú oculto.

### ¿Por qué mi tipo NAT sigue siendo estricto incluso con UPnP activado?

El router podría haber aceptado una asignación local mientras que otro router o el ISP todavía controla la conexión de origen. Comprueba si hay dos dispositivos de enrutamiento primero, y pregunte al proveedor sobre la dirección compartida si hay sólo uno. No deshabilite el firewall para ver si la etiqueta cambia.

## En resumen

Ejecute la prueba de red de la consola antes y después de cambiar UPnP, luego vuelva a probar la tarea exacta que falló. Mantenga el cambio sólo si ayuda en una red doméstica de confianza. Si no lo hace, restaura la configuración original y usa el mensaje de error para decidir qué comprobar a continuación.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

FuentesRouter manufacturer and console support documentation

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

- [Lo que hace la UPnP](https://routeriphub.com/es/howto/how-to-enable-upnp-router-gaming-consoles/#what-upnp-does)
- [Cuándo activar UPnP](https://routeriphub.com/es/howto/how-to-enable-upnp-router-gaming-consoles/#when-to-enable-upnp)
- [Cómo activar UPnP en un router estándar](https://routeriphub.com/es/howto/how-to-enable-upnp-router-gaming-consoles/#how-to-enable-upnp)
- [Activar UPN en las marcas populares de routers](https://routeriphub.com/es/howto/how-to-enable-upnp-router-gaming-consoles/#popular-routers)
- [Cómo verificar el tipo NAT en consolas de juegos](https://routeriphub.com/es/howto/how-to-enable-upnp-router-gaming-consoles/#console-setup)
- [UPnP vs. Reenvío manual de puerto: ¿Cuál debe usar?](https://routeriphub.com/es/howto/how-to-enable-upnp-router-gaming-consoles/#upnp-vs-port-forwarding)
- [Solución de problemas UPnP & NAT](https://routeriphub.com/es/howto/how-to-enable-upnp-router-gaming-consoles/#troubleshooting)
- [FAQs](https://routeriphub.com/es/howto/how-to-enable-upnp-router-gaming-consoles/#faqs)
- [En resumen](https://routeriphub.com/es/howto/how-to-enable-upnp-router-gaming-consoles/#bottom-line)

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

- [Port Forwarding Guide →](https://routeriphub.com/es/howto/port-forwarding-gaming-servers/)
- [Change Router DNS →](https://routeriphub.com/es/howto/change-router-dns/)
- [Guest Wi-Fi Setup →](https://routeriphub.com/es/howto/guest-wifi-network-setup/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Ingeniero de soporte de redes • Más de 12 años

Basado en la documentación de fabricantes y proveedores.
