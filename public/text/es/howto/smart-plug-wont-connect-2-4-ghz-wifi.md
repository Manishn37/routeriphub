# Cómo conectar un enchufe inteligente al Wi-Fi de 2,4 GHz

Canonical HTML: https://routeriphub.com/es/howto/smart-plug-wont-connect-2-4-ghz-wifi/

Wi-Fi y redes mesh 3 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Iniciar la configuración cerca del router. Ejemplo de estilo fotográfico generado con Google Flow.]

Iniciar la configuración cerca del router. Ejemplo de estilo fotográfico generado con Google Flow.

Respuesta rápida: Comprueba dónde se detuvo la configuración antes de cambiar el router. Si la aplicación no puede encontrar el enchufe, comprueba el modo de configuración y permisos de teléfono. Si encuentra el enchufe pero el emparejamiento falla, verificar la red de 2,4 GHz y contraseña. Si el enchufe sólo funciona cerca del router, pruebe la salida final y la cobertura Wi-Fi.

| Donde se detiene la configuración | Primera comprobación | Lo que te dice que funcionó |
| --- | --- | --- |
| La aplicación nunca encuentra el enchufe | Seleccione el modelo exacto y siga su indicador de configuración Wi-Fi o Bluetooth. | La aplicación identifica el enchufe y pregunta qué red de origen usar. |
| La aplicación encuentra el enchufe, pero la configuración falla después de seleccionar Wi-Fi | Confirme el nombre de la red de 2,4 GHz y sus credenciales. | La aplicación termina la configuración y el plug responde a un comando de encendido/apagado. |
| Se empareja junto al router, luego se desconecta en su salida final | Mover de nuevo a la salida de trabajo sin reparar. | Si se reconecta allí, comprueba la alimentación de salida y la cobertura Wi-Fi en la habitación final. |
| La aplicación del proveedor funciona, pero un centro local no puede ver el enchufe | Comprueba las redes a las que están conectados el enchufe y el hub. | El hub descubre o controla el enchufe en una red que permite la comunicación local. |

## La aplicación no puede encontrar el enchufe

Comience con un enchufe cerca del router y seleccione su modelo exacto en la aplicación del fabricante. Si la aplicación te pide que te unas a una red Wi-Fi temporal transmitida por el plug, verifica el nombre contra la aplicación o el manual, únete a ella y luego vuelve directamente a la aplicación. No hay Internet normal en esa red temporal. Si el teléfono se aleja de él antes de que la aplicación encuentre el enchufe, reuníos e intentad de nuevo el paso de descubrimiento.

Para la configuración de Bluetooth, mantenga el teléfono cerca y comprueba el permiso Bluetooth para la aplicación. Para una aplicación de confianza en el iPhone o iPad, comprueba Configuración → Privacidad y seguridad → Red local si el descubrimiento local falla. La configuración Tapo de TP-Link ayuda a distinguir estas rutas de configuración. Busque la luz de configuración exacta de su modelo antes de mantener el botón pulsado: una pulsación larga que reinicia un enchufe no es una instrucción de emparejamiento general. [\[1\]](https://www.tp-link.com/us/support/faq/2875/)

[Imagen: Comprueba su modelo para la ubicación de los botones y el patrón de la luz de configuración.]

Comprueba su modelo para la ubicación de los botones y el patrón de la luz de configuración.

## La aplicación encuentra el enchufe, pero no se unirá a 2,4 GHz

Comprueba el nombre y contraseña Wi-Fi dentro de la aplicación. Un teléfono que ya está en línea puede estar utilizando 5 o 6 GHz, por lo que tu conexión no prueba que el plug puede unirse. Si las bandas tienen nombres separados, elija el nombre de 2,4 GHz. Si comparten un nombre, intenta configurarlo de forma normal antes de cambiar el router. Si es necesario que haya nombres separados, utilice los pasos de división de bandas Wi-Fi. Para los sistemas Deco, consulte cómo conectar dispositivos inteligentes de 2,4 GHz. [\[1\]](https://routeriphub.com/es/howto/separate-2-4-ghz-and-5-ghz-wifi/) [\[2\]](https://routeriphub.com/es/howto/connect-2-4-ghz-smart-devices-tp-link-deco/)

En eero, abre Configuración → Solución de problemas → Mi dispositivo no se conectará → Mi dispositivo es de 2,4 GHz sólo y terminar de emparejar mientras se pausan las bandas superiores. La guía de soporte de eero dice que regresan después de diez minutos, o antes si cancelas. Una vez que hayan vuelto, envía un comando de encendido/apagado desde la aplicación y confirma que el plug aún responde. No deberías dejar las bandas superiores pausadas. [\[1\]](https://eero.zendesk.com/hc/en-us/articles/360049983772-How-do-I-temporarily-hide-the-5-and-6-GHz-bands)

Si el mismo error vuelve, prueba el nombre exacto de Wi-Fi y la contraseña en otro dispositivo que no haya guardado esas credenciales. Una conexión exitosa comprueba las credenciales, pero no prueba que el plug admite el modo de seguridad del router. Compare los requisitos de seguridad documentados del plug con la configuración del router y comprueba si la red seleccionada ha alcanzado un límite de dispositivo. Algunas redes de invitados rechazan nuevos dispositivos mientras que los ya conectados siguen funcionando. Si necesita una red IoT compatible separada, mantenga la contraseña protegida. No elimine la seguridad Wi-Fi para pasar la configuración.

## El enchufe se unió, y luego se desactivó

Mueva el enchufe de nuevo a la salida donde la configuración funcionó y déle tiempo para reconectarse. Toque el control de alimentación en la aplicación y comprueba si hay una respuesta física o un relé haga clic si su modelo lo hace. Si funciona allí, comprueba que la salida final tiene energía antes de culpar a Wi-Fi. Prueba en la ubicación real con la puerta cerrada y cualquier mobiliario de nuevo en su lugar. Mantenga la configuración guardada para ambas pruebas, así que sólo está cambiando la ubicación.

Si la aplicación del proveedor todavía controla el enchufe pero un centro local no puede encontrarlo, no lo emparejar de nuevo. Una aplicación que controla el enchufe a través de la nube del proveedor puede funcionar incluso cuando un centro en tu red doméstica no puede llegar a él. Si están en diferentes redes, comprueba si la red de invitados bloquea el acceso a tu red de casa. Si ambos están en la misma red de invitados, comprueba si bloquea dispositivos en esa red de hablar entre sí. Estos son ajustes separados en algunos routers. Mantenga las protecciones en su lugar y elija una red que soporte el tipo de control que necesita su centro. [\[1\]](https://routeriphub.com/es/howto/guest-wifi-network-setup/)

## FAQs

### ¿Mi teléfono tiene que permanecer en 2,4 GHz?

Normalmente no. Siga las instrucciones de la aplicación durante el emparejamiento. Después, el plug permanece en su banda soportada mientras que el teléfono normalmente puede usar otra banda en la misma red doméstica. Un teléfono en una red de invitados separada puede no ser capaz de controlar un enchufe localmente.

### ¿Necesito restablecer mi router después de cambiar la contraseña Wi-Fi?

No. El plug todavía tiene sus antiguos detalles de Wi-Fi guardados. Actualiza la red en la aplicación aprobada si el modelo ofrece esa opción, o ponga el plug en su modo de configuración documentado de nuevo. Mantenga el router y otros dispositivos funcionando mientras vuelve a conectar el plug.

[Imagen: FAQs]

FAQs

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes TP-Link Tapo and eero support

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

- [La aplicación no puede encontrar el enchufe](https://routeriphub.com/es/howto/smart-plug-wont-connect-2-4-ghz-wifi/#the-app-can-t-find-the-plug)
- [La aplicación encuentra el enchufe, pero no se unirá a 2,4 GHz](https://routeriphub.com/es/howto/smart-plug-wont-connect-2-4-ghz-wifi/#the-app-finds-the-plug-but-it-won-t-join-2-4-ghz)
- [El enchufe se unió, y luego se desactivó](https://routeriphub.com/es/howto/smart-plug-wont-connect-2-4-ghz-wifi/#the-plug-joined-then-went-offline)
- [FAQs](https://routeriphub.com/es/howto/smart-plug-wont-connect-2-4-ghz-wifi/#faqs)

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
- [TP-Link Deco Red Light →](https://routeriphub.com/es/howto/tp-link-deco-red-light/)
- [Windows Wi-Fi: No Internet →](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/)
