# Cómo conectar dispositivos inteligentes de 2,4 GHz a TP-Link Deco

Canonical HTML: https://routeriphub.com/es/howto/connect-2-4-ghz-smart-devices-tp-link-deco/

Wi-Fi y redes mesh 7 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Respuesta rápida

Intenta emparejar tu enchufe de 2,4 GHz, bombilla o cámara en tu habitual Deco Wi-Fi primero. Si tu aplicación de configuración requiere que tu teléfono use 2,4 GHz y falla el emparejamiento, abre Más → IoT Network cuando esté disponible. Crear una red de 2,4 GHz protegida con contraseña, únete a ella en tu teléfono y reinténtalo de emparejamiento.

[Imagen: Comience con su Wi-Fi habitual; utilice una red IoT de 2,4 GHz compatible si la aplicación de configuración lo necesita.]

Comience con su Wi-Fi habitual; utilice una red IoT de 2,4 GHz compatible si la aplicación de configuración lo necesita.

## ¿Realmente necesitas una red separada?

Un enchufe de 2,4 GHz puede unirse a menudo a una red que también emite 5 GHz bajo el mismo nombre. Pruebe su Wi-Fi habitual primero. Un nombre separado ayuda cuando la aplicación de configuración comprueba la banda de tu teléfono o sigue eligiendo la red incorrecta.

| Qué sucede durante la configuración | El mejor paso siguiente |
| --- | --- |
| Los pares de dispositivos en su Wi-Fi regular | Mantenlo ahí. Terminaste. |
| La aplicación de configuración insiste en que tu teléfono debe usar 2,4 GHz | Únete a una red IoT de 2,4 GHz dedicada en tu teléfono. |
| Su Deco no tiene opción de red IoT | Pruebe el cambio de banda temporal que aparece a continuación, si es compatible. |
| El dispositivo ya aparece en línea en Deco | Saltar emparejamiento por ahora. Comprueba el descubrimiento y el control en la propia aplicación del dispositivo. |

[Imagen: Únete a la red de 2,4 GHz en el teléfono y utilizar las instrucciones de emparejamiento del fabricante del dispositivo.]

Únete a la red de 2,4 GHz en el teléfono y utilizar las instrucciones de emparejamiento del fabricante del dispositivo.

## Crear una red IoT de 2,4 GHz en la aplicación Deco

Por ejemplo, si tu red doméstica se llama *Maple*, utilice los dispositivos de Maple para tus dispositivos inteligentes. Un nombre distinto le permite comprobar de un vistazo a qué Wi-Fi se ha unido tu teléfono.

1. Seleccione tu red doméstica en la aplicación Deco. Abre Más → IoT Network y enciéndalo.
2. Introduzca un nuevo nombre Wi-Fi y una contraseña fuerte y única. Bajo **Seguridad**, elija un modo protegido que el dispositivo admite. WPA2 es una opción común para los equipos antiguos. Evite Ninguno.
3. Abre las bandas, seleccione sólo **2,4 GHz** y guardar. Busque el nuevo nombre en la lista Wi-Fi de tu teléfono.
4. Únete a esa red en el teléfono. Pon el enchufe, la bombilla o la cámara en el modo de emparejamiento de su fabricante y reabre su aplicación de configuración.
5. Cuando se le solicite Wi-Fi en casa, seleccione *Maple-Devices* en este ejemplo. Introduzca la contraseña que creó para esa red.

La guía de configuración inteligente de TP-Link muestra el menú y las opciones de banda. Las pantallas de aplicación varían según el modelo y el firmware. [\[1\]](https://www.tp-link.com/us/support/faq/4420/)

Mantenga la nueva red activada después del emparejamiento. Su teléfono puede volver a la red principal una vez que la configuración tenga éxito si el dispositivo y los permisos de control local lo permiten. Pruebe el control desde la red principal antes de confiar en ella. El dispositivo inteligente continuará buscando el nombre Wi-Fi que le diste.

## ¿Qué pasa si falta la red IoT?

Ver más → Sistema → Actualizar Deco cuando la red es estable; la disponibilidad de funciones depende del modelo y el firmware. Actualizar sólo con energía estable e Internet. Si su sistema todavía no ofrece una red de IoT, TP-Link documenta un interruptor temporal de 5 GHz para dispositivos que tienen problemas para unirse. [\[1\]](https://www.tp-link.com/us/support/faq/1599/) [\[2\]](https://www.tp-link.com/us/support/faq/2718/)

Espere hasta que nadie necesite una conexión Wi-Fi ininterrumpida. Tenga en cuenta las bandas actuales en Más → Configuración Wi-Fi. Si la aplicación le permite seleccionar solo 2,4 GHz en la red principal, hágalo brevemente. Deje el nombre Wi-Fi, contraseña y modo de seguridad sin cambios.

Reconecta tu teléfono a esa red y termina de emparejar. Restaura las bandas originales tan pronto como termine la configuración, incluso si falla. El enchufe todavía debe ver tu red original de 2,4 GHz después de que 5 GHz regrese.

| Si el teléfono sigue desconectando | Prueba esto. |
| --- | --- |
| Salta a la conexión Wi-Fi principal durante la configuración de IoT | Desactiva temporalmente la conexión automática para esa red guardada. |
| Utiliza celular durante la configuración | Desactive los datos móviles para el paso de emparejamiento local, y luego restaurarlo. |
| El dispositivo le pide que se una a su Wi-Fi temporal | Siga las instrucciones del fabricante del dispositivo. Cambie de nuevo a la red doméstica prevista cuando la aplicación le indique. |

[Imagen: Pruebe una lámpara compatible después de mover el enchufe inteligente a su salida final.]

Pruebe una lámpara compatible después de mover el enchufe inteligente a su salida final.

## Comprueba que el dispositivo funciona donde lo va a utilizar

Un enchufe puede emparejarse en el mostrador de la cocina y fallar más lejos de la unidad más cercana. Muévelo a una salida final adecuada, espere a que se vuelva a conectar y trate de encender y apagar una lámpara compatible. Busque una respuesta real de la lámpara.

| Lo que ves | Qué significa |
| --- | --- |
| El plug nunca aparece en los dispositivos en línea de Deco | Comprueba la banda, contraseña e indicadores de emparejamiento de enchufe inteligente. [\[1\]](https://routeriphub.com/es/howto/smart-plug-wont-connect-2-4-ghz-wifi/) |
| Deco lo lista en línea, pero Apple Home o Google Home no lo puede encontrar | Comprueba los permisos locales y si el aislamiento del dispositivo bloquea el acceso desde tu teléfono o centro. |
| Una cámara funciona en casa pero falla sobre el celular | El emparejamiento Wi-Fi funcionó. Comprueba el acceso remoto de la cámara y los permisos de aplicación. [\[1\]](https://routeriphub.com/es/howto/tapo-camera-wifi-not-mobile-data/) |

## Preguntas frecuentes

### ¿Aísla automáticamente los dispositivos de la red IoT de Deco?

Un nombre Wi-Fi separado por sí solo no garantiza el aislamiento. TP-Link describe el aislamiento del dispositivo como un control separado. Los dispositivos aislados pueden llegar a Internet mientras la comunicación con la red principal está restringida. Decida si el dispositivo necesita control local antes de cambiar esa protección. En modelos compatibles, comprueba Seguridad → Aislamiento del dispositivo y solo cambie la configuración del dispositivo afectado si es apropiado para la política de seguridad de tu red. [\[1\]](https://www.tp-link.com/us/support/faq/3968/)

### ¿Qué pasa si sólo un dispositivo sigue cayendo después de la configuración?

Comprueba qué dispositivos están conectados actualmente. Pruebe el dispositivo afectado cerca de un Deco en funcionamiento, luego devuélvelo a su ubicación habitual. Si falla sólo en el lugar original, trabaje en la cobertura allí antes de reparar cada dispositivo en la casa. Si aún falla cerca de Deco, revisa Fast Roaming and Beamforming en Más → Avanzado donde se admite. Observa los valores actuales, prueba una configuración a la vez y restaura si no hace ninguna diferencia. Los cambios pueden afectar a otros clientes. [\[1\]](https://routeriphub.com/es/howto/see-who-is-connected-to-wifi/)

**Cómo comprobamos esta guía**

Comprobamos las opciones de red IoT, selección de bandas, actualización de firmware y aislamiento de dispositivos en las guías de soporte de TP-Link. No realizamos pruebas de hardware prácticas.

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

- [¿Realmente necesitas una red separada?](https://routeriphub.com/es/howto/connect-2-4-ghz-smart-devices-tp-link-deco/#do-you-actually-need-a-separate-network)
- [Crear una red IoT de 2,4 GHz en la aplicación Deco](https://routeriphub.com/es/howto/connect-2-4-ghz-smart-devices-tp-link-deco/#create-a-24-ghz-iot-network-in-the-deco-app)
- [¿Qué pasa si falta la red IoT?](https://routeriphub.com/es/howto/connect-2-4-ghz-smart-devices-tp-link-deco/#what-if-iot-network-is-missing)
- [Comprueba que el dispositivo funciona donde lo va a utilizar](https://routeriphub.com/es/howto/connect-2-4-ghz-smart-devices-tp-link-deco/#check-that-the-device-works-where-youll-use-it)
- [Preguntas frecuentes](https://routeriphub.com/es/howto/connect-2-4-ghz-smart-devices-tp-link-deco/#frequently-asked-questions)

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

- [Cómo mejorar la velocidad de tu TP-Link Deco →](https://routeriphub.com/es/howto/tp-link-deco-slow-speed/)
- [Qué hacer si la aplicación TP-Link Deco no funciona →](https://routeriphub.com/es/howto/tp-link-deco-app-not-working/)
- [Cómo solucionar las desconexiones frecuentes de TP-Link Deco →](https://routeriphub.com/es/howto/tp-link-deco-keeps-disconnecting/)
