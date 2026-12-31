# Cómo recuperar el Wi-Fi al salir del modo de suspensión en Windows 11

Canonical HTML: https://routeriphub.com/es/howto/windows-11-wifi-disconnects-after-sleep/

Wi-Fi y redes mesh 4 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Cómo recuperar el Wi-Fi al salir del modo de suspensión en Windows 11]

Cuando el Wi-Fi se desplome después de que su portátil Windows 11 despierte, presione **Windows + A** antes de reiniciar. Si los controles Wi-Fi están allí y tu red está listada, intenta reconectarse. Si el Wi-Fi ha desaparecido, comprueba si Windows todavía puede ver el adaptador inalámbrico en Device Manager. Estos dos síntomas necesitan correcciones diferentes.

## Dejarlo roto el tiempo suficiente para leer una pantalla

Compare su portátil y teléfono en el mismo Wi-Fi. Si el teléfono carga una página y el portátil no, deje el router solo por ahora. Si ambos pierden Internet, comprueba la conexión compartida primero. Y si Windows ya dice Conectado pero un sitio no se carga, utilice la guía de Windows 11 conectado con-sin-internet en lugar de tratarlo como un adaptador faltante. [\[1\]](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/)

[Imagen: Dejarlo roto el tiempo suficiente para leer una pantalla]

Dejarlo roto el tiempo suficiente para leer una pantalla

### El nombre de la red está allí, pero Windows no se reunirá

Presione **Windows + A**, abre la lista de redes junto al botón Wi-Fi y seleccione tu red de origen. Si la red ofrece Conectar automáticamente, selecciónela antes de conectarse. Asegúrate de que un sitio web se carga, luego poner el portátil para dormir de nuevo y ver si se vuelve a conectar por sí mismo.

Si la red aparece en la lista pero no se conecta repetidamente, tenga lista la contraseña Wi-Fi. Abre Configuración → Red e Internet → Wi-Fi → Administrar redes conocidas, olvide sólo la red afectada, y luego vuelva a reunirse con ella. No olvide una red de trabajo o escuela administrada sin comprobar cómo configurarlo de nuevo. Si sólo sucede más lejos del router, prueba Wi-Fi en dos ubicaciones antes de cambiar de controlador. [\[1\]](https://routeriphub.com/es/howto/wifi-slow-in-one-room/)

### El Wi-Fi se ha ido

Busque Inicio para Administrador de dispositivos y expanda los adaptadores de red. Busque el adaptador inalámbrico en sí mismo, a menudo identificado por Wi-Fi o Wireless en el nombre. No cambie una entrada Ethernet, Bluetooth o VPN. Si está desactivada, habilitela. Si hay una advertencia, abre Propiedades → General y tenga en cuenta el mensaje bajo el estado del dispositivo. Si falta por completo, reinicia una vez y ver si vuelve. Una entrada visible después de reiniciar no prueba que va a sobrevivir el siguiente velatorio.

Comprueba Windows Update para un controlador relevante. Si Windows Update no tiene uno, utilice la página de soporte del fabricante de la computadora portátil para su modelo exacto y versión de Windows. Si esto comenzó justo después de una actualización del controlador, los pasos de reversión del controlador de Microsoft son dignos de probar si el controlador de rollo está disponible. [\[1\]](https://support.microsoft.com/en-us/windows/hardware/drivers/update-drivers-through-device-manager-in-windows)

## Pruebe una configuración de alimentación solo si su adaptador la expone

En el Administrador de dispositivos, abre las propiedades del adaptador inalámbrico. Si hay una pestaña de administración de energía con Permitir que el equipo apague este dispositivo para ahorrar energía, Microsoft lista la limpieza de esa caja como un paso de resolución de problemas. Note la configuración antigua, cámbiela, y luego repita la misma prueba de sueño y despertar. Si nada mejora, reestablezca. Deshabilitar el ahorro de energía puede afectar la vida de la batería.

¿No hay pestaña de administración de energía? Omita este paso. La configuración no está expuesta en cada portátil o controlador. No es necesario editar el registro o desactivar Modern Standby para continuar diagnosticando un problema de reconexión.

## Prueba el velorio que normalmente falla

Si sucede después de cerrar la tapa de la batería, prueba con la tapa y la batería de nuevo, no sólo mientras está enchufada. Repite una vez más con la misma configuración. La solución es útil sólo si Wi-Fi vuelve por sí solo y una página web se abre después de la vela. Si ambas ejecuciones fallan, guarde el modelo de adaptador, la versión del controlador, el mensaje de estado del dispositivo si es que existe, y si el problema también ocurre en otra red Wi-Fi. Eso le da soporte para laptop más para trabajar que “las gotas de Internet.”

[Imagen: Prueba el velorio que normalmente falla]

Prueba el velorio que normalmente falla

### ¿Es normal perder Internet mientras un portátil está dormido?

Algunos ordenadores portátiles permiten que Windows limite la actividad de la red durante el sueño, especialmente en la batería. La distinción es lo que sucede después del velatorio: si el portátil no se conecta de nuevo o los controles Wi-Fi desaparecen, solucionar problemas que el comportamiento en lugar de esperar que el portátil para permanecer en línea todo el tiempo que duerme.

### ¿Debería restablecer la red?

Utilice las instrucciones de restablecimiento de red de Microsoft sólo después de comprobaciones más estrechas. restablecimiento de red elimina los adaptadores de red y sus ajustes, luego reinstala los adaptadores con valores predeterminados después de un reinicio. Es posible que necesite volver a conectarse a Wi-Fi y configurar el software VPN o los interruptores virtuales de nuevo. No le dirá por qué un adaptador desapareció después de despertar. [\[1\]](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows)

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes Microsoft Support and Microsoft Learn

Actualizado 21 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [Dejarlo roto el tiempo suficiente para leer una pantalla](https://routeriphub.com/es/howto/windows-11-wifi-disconnects-after-sleep/#leave-it-broken-long-enough-to-read-one-screen)
- [Pruebe una configuración de alimentación solo si su adaptador la expone](https://routeriphub.com/es/howto/windows-11-wifi-disconnects-after-sleep/#try-one-power-setting-only-if-your-adapter-exposes-it)
- [Prueba el velorio que normalmente falla](https://routeriphub.com/es/howto/windows-11-wifi-disconnects-after-sleep/#test-the-wake-that-usually-fails)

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

- [Internet Slow at Night →](https://routeriphub.com/es/howto/why-is-my-internet-slow-at-night/)
- [TP-Link Extender Not Working →](https://routeriphub.com/es/howto/tp-link-extender-not-working/)
- [Internet Lags When Uploading →](https://routeriphub.com/es/howto/internet-lags-when-uploading/)
