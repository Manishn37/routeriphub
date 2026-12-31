# Cómo hacer que Windows 11 detecte el punto de acceso del iPhone

Canonical HTML: https://routeriphub.com/es/howto/iphone-hotspot-not-showing-windows-11/

Wi-Fi y dispositivos 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Si falta tu hotspot para iPhone en la lista Wi-Fi de Windows 11, abre Hotspot Personal en el iPhone, activa Permitir que otros se unan y mantén esa pantalla abierta mientras Windows escanea. Si la red aún no aparece, comprueba si tu iPhone tiene la opción Maximizar compatibilidad.

[Imagen: Cómo hacer que Windows 11 detecte el punto de acceso del iPhone]

## Hacer visible el punto de acceso al iPhone

Primero, confirme que los datos móviles funcionan en su iPhone. Desactive brevemente el Wi-Fi y cargue una página web sobre datos celulares, si su plan lo permite. Encienda el Wi-Fi de nuevo antes de configurar el punto de acceso.

Mantenga los dispositivos cerca y asegúrate de que el modo avión está apagado. Encienda Wi-Fi y Bluetooth en ambos dispositivos.

1. En el iPhone, vaya a Configuración → Punto de acceso personal (o Celular → Punto de contacto personal) y active Permitir que otros se unan.
2. Manténgase en esa pantalla y note el nombre del dispositivo y la contraseña Wi-Fi. El nombre de la red es normalmente el nombre del iPhone; puede confirmarlo en Configuración → General → Acerca de → Nombre.
3. En Windows 11, seleccione los iconos de red, sonido o batería en la barra de tareas para abrir Configuración rápida. Abre las redes Wi-Fi disponibles.
4. Seleccione el nombre del iPhone e introduzca la contraseña de punto de acceso que aparece en el teléfono.

Una vez que el nombre aparece, el problema de descubrimiento se resuelve. Windows debe mostrar Conectado después de unirse; abrir una página web nueva para verificar el acceso a Internet por separado.

## ¿Y si el nombre del iPhone sigue faltando?

Busque otras redes en la lista de Windows. Si su portátil no puede ver ninguna red Wi-Fi, enfóquese primero en su adaptador Wi-Fi.

| Qué muestra la lista Wi-Fi | Siguiente comprobación |
| --- | --- |
| Otras redes aparecen, iPhone no | Configuración y compatibilidad de los puntos críticos |
| No aparecen redes | Adaptador Wi-Fi y modo avión de Windows |
| El iPhone aparece pero la conexión es rechazada | Corregir contraseña de punto de acceso y perfil guardado |
| Windows se conecta pero los sitios web fallan | Datos móviles iPhone y soporte de sujeción |

La guía de resolución de problemas de Hotspot Personal de Apple recomienda permitir maximizar la compatibilidad si está disponible. En el iPhone 12 y posteriormente, ese modo cambia el punto de acceso a 2,4 GHz y WPA2-Seguridad personal, que puede ayudar a un cliente que no puede utilizar la configuración normal del punto de acceso. [\[1\]](https://support.apple.com/en-us/119837)

Inténtalo temporalmente y escanea de nuevo en Windows. Si tu portátil ahora ve el teléfono, mantén la configuración de compatibilidad solo el tiempo que sea necesario; puede afectar la velocidad y la seguridad. Ese resultado sugiere un problema de compatibilidad, pero no te dice si la frecuencia o el modo de seguridad lo causó. Revisa las actualizaciones del controlador Wi-Fi del fabricante de la computadora portátil antes de probar el modo normal de nuevo.

[Imagen: Cómo hacer que Windows 11 detecte el punto de acceso del iPhone]

## Pruebe el punto de acceso en otro dispositivo

Si tienes otro teléfono o tablet, mira si puede descubrir y unirse al hotspot del iPhone. Desactiva temporalmente los datos móviles en ese segundo dispositivo mientras pruebas sitios web para que no pueda usar su propia conexión a Internet. Recuérdalo después.

| Resultado | Lo que sugiere |
| --- | --- |
| Ninguno de los dos dispositivos ve el punto de acceso | Configuración del iPhone o disponibilidad de puntos de acceso |
| Tablet lo ve, Windows no | Descubrimiento o compatibilidad de la computadora portátil |
| Ambos dispositivos se unen pero no pueden navegar | Conexión celular o conexión |

Si el Hotspot Personal no está disponible o falta en Configuración, confirme que los datos celulares están activados y pregunte si su operador permite atar. Algunos teléfonos escolares o comerciales pueden tener restricciones de gestión.

Si Windows no detecta redes, prueba la solución de problemas de red e Internet en la aplicación Windows **Get Help**. Vea también qué hacer si el Windows 11 Wi-Fi se desconecta después de dormir si el adaptador desaparece cuando el portátil sale del modo de suspensión. [\[1\]](https://routeriphub.com/es/howto/windows-11-wifi-disconnects-after-sleep/)

## Windows ve tu iPhone pero no se unirá

Si la red está listada pero Windows dice que la contraseña es incorrecta, comprueba la contraseña actual del punto de acceso para iPhone. Si decide cambiarlo, Apple requiere al menos ocho caracteres ASCII; utilice una contraseña fuerte con letras, números y puntuación inglesas ordinarias. Cualquier cliente conectado necesitará la nueva contraseña.

Abrir Configuración → Red e Internet → Wi-Fi → Administrar redes conocidas en Windows. Si estás seguro de que conoces la contraseña actual, elige Olvidar para la red guardada del iPhone, y luego reconectar a ese hotspot. Esto elimina el perfil de conexión antiguo para esa red.

Si la conexión tiene éxito pero los sitios web todavía no se cargan, comprueba la conexión celular del teléfono de nuevo, a continuación, utilice nuestra guía de Windows 11 conectado-pero-no-internet. [\[1\]](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/)

### Pruebe USB cuando necesite conectarse

Las instrucciones de conexión USB de Apple requieren dispositivos Apple actuales o iTunes para Windows. También necesitará un cable USB con capacidad para datos. [\[1\]](https://support.apple.com/en-us/111785)

Activa Permitir que otros se unan y conecten el iPhone a tu PC con Windows. Si aparece un prompt Trust This Computer, acéptalo sólo en un ordenador en el que confíes. Comprueba si Windows obtiene acceso a Internet; si USB funciona pero Wi-Fi todavía no, continúe resolviendo problemas de descubrimiento inalámbrico.

Desconecta el cable o apaga el punto de acceso cuando hayas terminado para evitar el uso no deseado de datos celulares.

[Imagen: Cómo hacer que Windows 11 detecte el punto de acceso del iPhone]

## Preguntas frecuentes

### ¿Personal Hotspot necesita un router Wi-Fi?

No. El iPhone comparte tu conexión de datos móviles a través de su propia red Wi-Fi. Su portátil se conecta directamente al teléfono, y el operador móvil proporciona acceso a Internet.

### ¿Por qué es visible mi punto de acceso en un Mac pero no en Windows?

Los dispositivos Apple pueden usar Hotspot instantáneo para arreglos de cuenta compatibles. Para una conexión con Windows, configure Permitir que otros se unan y busque el nombre Wi-Fi del iPhone. Compare el resultado con otro dispositivo que no sea Apple si es posible.

### ¿Debería restablecer la configuración de red en el iPhone?

Pruebe primero las comprobaciones de visibilidad y compatibilidad. Reinicia ambos dispositivos y comprueba si hay actualizaciones de software disponibles cuando tenga una conexión de trabajo. La opción de Apple Reiniciar configuración de red puede borrar los detalles de Wi-Fi guardados y restablecer la configuración de celular, VPN y APN. Consulte a su administrador si el teléfono está gestionado. No se reinicia simplemente porque su portátil no puede ver el punto de acceso.

*Comprobado con documentación oficial de soporte. Las fotos son guías visuales generadas para los pasos documentados; no se reclaman pruebas de dispositivos de control o resultados medidos.*

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes Apple and Microsoft support documentation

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

- [Hacer visible el punto de acceso al iPhone](https://routeriphub.com/es/howto/iphone-hotspot-not-showing-windows-11/#make-the-iphone-hotspot-visible)
- [¿Y si el nombre del iPhone sigue faltando?](https://routeriphub.com/es/howto/iphone-hotspot-not-showing-windows-11/#what-if-the-iphones-name-is-still-missing)
- [Pruebe el punto de acceso en otro dispositivo](https://routeriphub.com/es/howto/iphone-hotspot-not-showing-windows-11/#try-the-hotspot-on-another-device)
- [Windows ve tu iPhone pero no se unirá](https://routeriphub.com/es/howto/iphone-hotspot-not-showing-windows-11/#windows-sees-your-iphone-but-wont-join)
- [Preguntas frecuentes](https://routeriphub.com/es/howto/iphone-hotspot-not-showing-windows-11/#frequently-asked-questions)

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

- [Por qué tu cámara Tapo funciona con Wi-Fi pero no con datos móviles →](https://routeriphub.com/es/howto/tapo-camera-wifi-not-mobile-data/)
- [Qué hacer si Android Auto solo funciona por USB →](https://routeriphub.com/es/howto/android-auto-works-usb-not-wireless/)
- [Cómo volver a conectar una impresora HP después de cambiar de router →](https://routeriphub.com/es/howto/hp-printer-offline-after-router-change/)
