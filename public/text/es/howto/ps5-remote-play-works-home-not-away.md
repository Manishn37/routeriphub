# Por qué el Uso a distancia de PS5 solo funciona en casa

Canonical HTML: https://routeriphub.com/es/howto/ps5-remote-play-works-home-not-away/

Gaming & Network 6 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Si PS Remote Play se conecta a tu PS5 en el Wi-Fi doméstico pero falla desde casa, prueba una segunda conexión a Internet con la consola que aún está activada. Consulta la configuración de datos móviles de la aplicación Remote Play y el tipo NAT. Prueba el despertar remoto por separado antes de hacer cualquier cambio en el router.

[Imagen: Por qué el Uso a distancia de PS5 solo funciona en casa]

## Realizar tres pruebas de conexión

Utilice el mismo teléfono o tableta, cuenta y consola emparejados para cada prueba. Comience con el PS5 encendido y conectado a Internet para que un despertar fallido no interfiera.

| Conexión | Qué grabar |
| --- | --- |
| Teléfono en el hogar de PS5 Wi-Fi | Si Remote Play se lanza normalmente |
| Teléfono con datos móviles, con Wi-Fi apagado | Si la aplicación se conecta o muestra un error |
| Teléfono en otro Wi-Fi de confianza | Si el problema sigue a la red móvil |

Comprueba que el teléfono puede cargar una página web nueva antes de cada prueba. En la aplicación Remote Play, toque el icono de configuración y active Datos móviles → Utilice Datos móviles si planea utilizar el servicio celular. Apaga el Wi-Fi para esa prueba; Sony observa que la aplicación sigue usando Wi-Fi cuando se conecta a ella. Observa tu asignación de datos y restaura el Wi-Fi después.

Si solo fallan los datos móviles, pero funciona otra conexión Wi-Fi remota, investigue los permisos de datos móviles y el portaviones del teléfono antes de cambiar cualquier cosa en tu router. Si ambas pruebas remotas fallan, todavía necesita comprobar la consola y la conexión.

[Imagen: Por qué el Uso a distancia de PS5 solo funciona en casa]

## ¿Puede despertar el PS5 cuando estás fuera?

Prueba esto mientras estés en casa.

1. En PS5, abre Configuración → Sistema → Remote Play y comprueba que Habilitar Remote Play está activado para su usuario.
2. Ir a Configuración → Sistema → Ahorro de energía → Características disponibles en modo de descanso.
3. Activar Mantener conectado a Internet y Activar Activar PS5 desde la red si desea despertar remotamente.
4. Ponga la consola en modo de descanso, luego conéctese desde tu teléfono.

La guía de configuración de juegos remotos móviles de Sony confirma que necesitas la misma cuenta de PlayStation en la consola y la aplicación. La guía también recomienda comprobar la conexión cerca de la consola antes de salir de casa, especialmente si no has iniciado sesión durante un tiempo. [\[1\]](https://www.playstation.com/en-us/support/games/playstation-remote-play-on-mobile-devices/)

Una consola que está totalmente desactivada no puede despertarse a través de Remote Play. Si tu conexión móvil funciona con el PS5 activado pero falla cuando está en modo de descanso, primero arregla la configuración de despertador de red. Si es posible, repita el modo de reposo en los datos móviles antes de salir de casa.

## Lea el tipo NAT en la aplicación Remote Play

En la aplicación telefónica, vaya a Configuración → Tipo NAT. Comprueba mientras está conectado a la red doméstica, luego mientras está conectado a cada red que ha estado causando problemas.

NAT (Network Address Translation) permite que los dispositivos de una red compartan una dirección de conexión, pero las restricciones de la red pueden interferir con las conexiones hechas desde el exterior. Sony advierte que NAT Tipo 3, o una lectura NAT no disponible, puede evitar una conexión de Remote Play.

| Lectura NAT | Cómo usarlo |
| --- | --- |
| Tipo 2 y trabajos de conexión local | Comprobar la accesibilidad de las conexiones externas y de la consola; el tipo 2 por sí solo no garantiza el juego remoto |
| Tipo 3 únicamente en datos móviles | Pregunte al operador móvil sobre las restricciones que afectan a Remote Play |
| Tipo 3 en múltiples redes remotas | Comprueba las redes restringidas y la conexión de la casa de PS5 |
| Ninguna lectura o prueba falla | Confirme el acceso a Internet en el teléfono, reinicia la aplicación y vuelva a intentarlo |

Una lectura NAT pertenece a la red o dispositivo donde se mide. No identifica a cada router involucrado ni prueba que un puerto en particular está bloqueado. No hay necesidad de forzar la consola a utilizar NAT Tipo 1.

### Comprueba la conexión del PS5

En la PS5, abrir Configuración → Red → Estado de conexión → Probar conexión a Internet. Guardar el resultado, incluyendo el Tipo NAT y las velocidades estimadas de carga y descarga. Si la consola no tiene conexión a Internet, resuelva esto antes de solucionar problemas de acceso remoto.

Si tiene una pasarela ISP y un segundo router personal, comprueba qué dispositivo conduce el tráfico. Utilice nuestra búsqueda IP del router para encontrar la pasarela actual. Nuestra guía de modo de punto de acceso explica una manera de ampliar Wi-Fi utilizando un router primario único. Mantenga la configuración existente hasta que sepa qué dispositivo maneja tu red. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/) [\[2\]](https://routeriphub.com/es/howto/two-routers-access-point-mode/)

La guía de resolución de problemas de Sony Remote Play identifica el puerto UDP 8572 como el puerto de conexión. Si las pruebas apuntan a una restricción de red, pregunte a tu ISP, operador o fabricante de routers sobre las opciones compatibles. Esta no es una razón para habilitar puertos DMZ o no relacionados con el avance. Si su proveedor utiliza la traducción de direcciones compartidas, los cambios de puerto local no pueden resolver la restricción. [\[1\]](https://www.playstation.com/en-in/support/games/ps4-remote-play-connection-troubleshooting/)

## Cuando se conecta pero la imagen tartamudea

| Comprobación de conexión | Guía de Sony |
| --- | --- |
| Carga y descarga | Al menos 5 Mbps en ambas direcciones |
| Rendimiento recomendado | Al menos 15 Mbps en ambas direcciones |

[Imagen: Cuando se conecta pero la imagen tartamudea]

Cuando se conecta pero la imagen tartamudea

Estas cifras son para el juego remoto, no una garantía de que la transmisión será suave en cada conexión. Latencia y congestión todavía puede causar tartamudez.

El PS5 envía vídeo a través de tu conexión a Internet doméstica, por lo que es importante cargar ancho de banda en casa. Pruebe una conexión por cable entre la consola y el router. Pausa grandes cargas en casa; si el juego mejora, ejecuta nuestra prueba de retraso en la carga para investigar más. [\[1\]](https://routeriphub.com/es/howto/internet-lags-when-uploading/)

## Preguntas frecuentes

### ¿Puede el juego remoto trabajar a través de 5G?

Sí, en dispositivos móviles y redes compatibles con datos móviles habilitados para la aplicación. Restricciones de portador, calidad de conexión y NAT pueden afectar el resultado. Pruebe otra conexión de Internet de confianza para reducir el fallo.

### ¿Por qué puedo conectarme solo cuando mi PS5 está activado?

Comprueba la red de modo reposo y la configuración remota de los despertadores de PS5. Comience con la consola encendida hasta que funcione el acceso remoto normal, luego pruebe el despertar del modo de reposo. No hay una consola completamente apagada disponible para el juego remoto.

### ¿Qué pasa si la aplicación no puede iniciar sesión en PlayStation?

Comprueba el estado actual del servicio de PlayStation, asegúrate de que el teléfono tiene acceso a Internet y reinicia la aplicación. Utilice la misma cuenta que utiliza en la consola. Una cuenta o corte de servicio puede parecer un problema de red, así que no empieces a reenviar puertos de router para corregir un error de inicio de sesión.

### ¿Debería reenviar los puertos primero?

No. Compare las redes y comprueba el tipo NAT en ambos dispositivos. Si los resultados apuntan a una restricción de red, consulte al proveedor o fabricante. Mantenga la protección del cortafuegos en su lugar.

*Comprobado con documentación oficial de soporte. Las fotos son guías visuales generadas para los pasos documentados; no se reclaman pruebas de dispositivos de control o resultados medidos.*

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes PlayStation support documentation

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

- [Realizar tres pruebas de conexión](https://routeriphub.com/es/howto/ps5-remote-play-works-home-not-away/#make-three-connection-tests)
- [¿Puede despertar el PS5 cuando estás fuera?](https://routeriphub.com/es/howto/ps5-remote-play-works-home-not-away/#can-the-ps5-wake-up-when-you-are-away)
- [Lea el tipo NAT en la aplicación Remote Play](https://routeriphub.com/es/howto/ps5-remote-play-works-home-not-away/#read-the-nat-type-in-the-remote-play-app)
- [Cuando se conecta pero la imagen tartamudea](https://routeriphub.com/es/howto/ps5-remote-play-works-home-not-away/#when-it-connects-but-the-picture-stutters)
- [Preguntas frecuentes](https://routeriphub.com/es/howto/ps5-remote-play-works-home-not-away/#frequently-asked-questions)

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

- [Cómo comprobar las actualizaciones de seguridad de tu router TP-Link →](https://routeriphub.com/es/howto/tp-link-router-security-update/)
- [Cómo comprobar la actualización de seguridad del TP-Link Archer AX12 →](https://routeriphub.com/es/howto/tp-link-archer-ax12-security-update/)
- [Cómo actualizar el firmware del GL.iNet Beryl AX →](https://routeriphub.com/es/howto/update-gl-inet-beryl-ax-firmware/)
