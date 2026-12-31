# Qué hacer si Synology QuickConnect no funciona

Canonical HTML: https://routeriphub.com/es/howto/synology-quickconnect-not-working/

Acceso a la red 6 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Si su NAS Synology se abre usando su dirección IP local pero QuickConnect falla lejos de casa, comprueba el estado de servicio de Synology. A continuación, verifica que QuickConnect y la aplicación que desea utilizar están habilitadas en DSM. Puede ejecutar estos cheques sin abrir puertos adicionales en tu router.

[Imagen: Qué hacer si Synology QuickConnect no funciona]

## Prueba desde dentro y fuera de tu casa

Comience con su Wi-Fi habitual. Abre DSM usando la dirección del NAS que ya conoce. Si es necesario, busque la página de configuración del router y busque el NAS en tus dispositivos conectados. [\[1\]](https://routeriphub.com/es/howto/access-my-router-settings-page/)

[Imagen: Prueba desde dentro y fuera de tu casa]

Prueba desde dentro y fuera de tu casa

A continuación, utilice tu teléfono para abrir la dirección QuickConnect que normalmente utiliza. Apague Wi-Fi en el teléfono y repita la prueba utilizando datos móviles. Comprueba que el teléfono puede cargar otro sitio web primero, y recuerde restaurar Wi-Fi después de la prueba.

| ¿Qué pasó? | Dónde investigar |
| --- | --- |
| El DSM también falla en la IP local | Energía del NAS, cable o red local |
| DSM local funciona pero QuickConnect falla en ambas conexiones | Estado de QuickConnect, cuenta o acceso a Internet del NAS |
| QuickConnect funciona en casa, pero falla en los datos móviles | Ruta de acceso remoto o dispositivo de visualización |
| DSM se abre remotamente pero Synology Drive falla | Configuración del servicio específico |

Use el mismo QuickConnect ID en ambos intentos. Un marcador IP local no puede establecer si QuickConnect está funcionando, y una conexión a través de QuickConnect en casa puede utilizar una ruta local.

## Comprueba la configuración de servicio y DSM

Visite el estado del servicio de Synology antes de cambiar cualquier cosa. Si QuickConnect informa de un problema de servicio, mantenga tu conexión local de trabajo y vuelva a intentarlo cuando se recupere. [\[1\]](https://status.synology.com/)

Comprueba también el estado de registro de QuickConnect en su cuenta de Synology. La cuenta de Synologice es distinta de la cuenta de usuario que utiliza para iniciar sesión en DSM.

| Versión DSM | Configuración de QuickConnect |
| --- | --- |
| DSM 7 | Panel de control → Acceso externo → QuickConnect |
| DSM 6.2 | Panel de control → QuickConnect |

Inicia sesión localmente con tu cuenta DSM habitual y abre el panel QuickConnect. Verifica que QuickConnect esté habilitado y que el ID coincida con el de tu aplicación móvil o la dirección del navegador.

Para DSM 7, abre Configuración avanzada desde ese panel. DSM 6.2 utiliza la pestaña Avanzado. Busque en la lista de aplicaciones/servicios el servicio específico que necesita. Si un navegador puede llegar a DSM pero Synology Drive no puede conectarse, confirme que Synology Drive está permitido; no active todos los servicios sólo para ver qué sucede.

La documentación de configuración de QuickConnect de Synology describe estas opciones. Aplique sólo los cambios previstos y repita la prueba de datos móviles. [\[1\]](https://kb.synology.com/en-global/DSM/help/DSM/AdminCenter/connection_quickconnect?version=7)

### Comprueba el acceso a Internet en el NAS

Un NAS puede responder a dispositivos de su casa incluso si no puede contactar con un servicio en línea. Esto puede suceder después de cambiar los routers, cuando una dirección NAS configurada manualmente todavía es accesible localmente, pero su puerta de enlace o la configuración DNS ya no funcionan.

Abrir el panel de control → Red en DSM:

- En la interfaz de red, comprueba que la interfaz conectada a tu router está activa.
- En **General**, comprueba la configuración predeterminada de la pasarela y DNS en la red actual. Nuestra guía de búsqueda de pasarela muestra dónde leer la pasarela activa en un ordenador. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/)
- Comprueba si un dispositivo diferente puede llegar a Internet desde la misma conexión de red, cuando sea práctico. Esto ayuda a distinguir un problema de puerto de cable o router de la configuración del NAS.

Si el NAS tiene una IP estática, registre su configuración antes de cambiarla y comprueba si hay conflicto de direcciones IP. No cambie su dirección mientras esté conectado de forma remota; puede perder la sesión. Si tu router proporciona una reserva DHCP o utiliza la configuración de red administrada, comprueba los ajustes antes de cambiar a dirección automática.

Si los detalles de la red parecen correctos pero QuickConnect sigue fallando, comprueba que la fecha y hora del NAS son correctas y que la sincronización de tiempo está funcionando. No deshabilite el firewall del NAS como un paso general de resolución de problemas. Pregunte al administrador de red si una regla de salida o política DNS existente está impidiendo que el servicio se conecta.

[Imagen: Qué hacer si Synology QuickConnect no funciona]

## Cuando una conexión remota necesita un relé

QuickConnect puede utilizar un relé Synology cuando una conexión directa no está disponible. Si el acceso local funciona pero falla una conexión remota, comprueba si el servicio de relés Habilitar QuickConnect está disponible y habilitado en Configuración avanzada. Habilitarla sólo si cumple con sus requisitos de acceso remoto.

| Resultado | Siguiente comprobación |
| --- | --- |
| La página remota nunca carga | Registro, estado del servicio, aplicación permitida y acceso a Internet NAS |
| Cargas de páginas remotas pero grandes transferencias son lentas | Velocidad de carga en casa y si la conexión se transmite |
| Otro teléfono funciona remotamente | Configuración de la aplicación o red en el teléfono original |

Una conexión retransmitida puede ser más lenta. Eso no significa que su NAS o router esté defectuoso. Si las transferencias se ralentizan cuando alguien carga un archivo grande en casa, pruebe la prueba de retardo de carga. [\[1\]](https://routeriphub.com/es/howto/internet-lags-when-uploading/)

Evite exponer DSM directamente a Internet como una solución rápida, y revise las opciones automáticas de transferencia de puertos antes de habilitarlas. Mantenga DSM y sus paquetes actualizados, utilice autenticación fuerte y conserve sus reglas de firewall.

## Preguntas frecuentes

### ¿Requiere QuickConnect reenvío de puertos?

QuickConnect está diseñado para funcionar sin reglas manuales de avance de puertos. Puede establecer diferentes rutas de conexión, incluyendo un relé cuando está activado. Una conexión QuickConnect fallida por sí sola no justifica abrir puertos de gestión DSM.

### ¿Puedo usar mi IP privada del NAS fuera de casa?

Normalmente no se puede acceder directamente desde otra red a una dirección privada que se utilice dentro de la red doméstica. Utilice el método de acceso remoto aprobado, como QuickConnect o una VPN correctamente configurada.

### ¿Por qué falla Synology Drive cuando DSM funciona remotamente?

Comprueba el permiso QuickConnect para Synology Drive en DSM. Asegúrate de que se introduce el ID correcto de QuickConnect y que su cuenta DSM tiene el acceso necesario al servicio. Comprueba el paquete Drive también antes de cambiar la configuración del router.

### ¿Qué debo decirle a Synology Support?

Incluye las versiones DSM y app, error exacto, si DSM local funciona, y tus resultados de datos móviles y otra red de confianza. No incluyas contraseñas ni códigos de recuperación. Si ha reemplazado recientemente un router o cambiado la configuración de red del NAS, también se lo mencionará.

*Comprobado con documentación oficial de soporte. Las fotos son guías visuales generadas para los pasos documentados; no se reclaman pruebas de dispositivos de control o resultados medidos.*

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes Synology knowledge center documentation

Actualizado 25 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [Prueba desde dentro y fuera de tu casa](https://routeriphub.com/es/howto/synology-quickconnect-not-working/#test-from-inside-and-outside-your-home)
- [Comprueba la configuración de servicio y DSM](https://routeriphub.com/es/howto/synology-quickconnect-not-working/#check-the-service-and-dsm-settings)
- [Cuando una conexión remota necesita un relé](https://routeriphub.com/es/howto/synology-quickconnect-not-working/#when-a-remote-connection-needs-a-relay)
- [Preguntas frecuentes](https://routeriphub.com/es/howto/synology-quickconnect-not-working/#frequently-asked-questions)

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

- [Qué hacer si el router no tiene una contraseña de administrador predeterminada →](https://routeriphub.com/es/howto/no-default-router-admin-password/)
- [Fix fritz.repeater →](https://routeriphub.com/es/howto/fritz-repeater-not-working/)
- [Fix the TP-Link Modem Login →](https://routeriphub.com/es/howto/tplinkmodem-net-not-working/)
