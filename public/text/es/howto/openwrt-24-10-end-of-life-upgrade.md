# Cómo actualizar OpenWrt al finalizar el soporte de la versión 24.10

Canonical HTML: https://routeriphub.com/es/howto/openwrt-24-10-end-of-life-upgrade/

Seguridad y DNS 4 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Cómo actualizar OpenWrt al finalizar el soporte de la versión 24.10]

Si tu router ejecuta OpenWrt 24.10, busca su modelo exacto y revisión de hardware antes de descargar nada. Actualiza solo si OpenWrt ofrece una imagen mantenida y una ruta documentada para ese dispositivo. Haga una copia de seguridad de su configuración primero, y pare si el firmware comprueba un desajuste inesperado.

El anuncio de la política de seguridad del 8 de diciembre de OpenWrt confirma que 24.10 llegó al final de su vida en septiembre de 2026 e identifica 25.12 como la serie estable mantenida en esa fecha. El proyecto planificó una construcción final de 24.10.9 que dejaría algunos problemas conocidos sin resolver. Incluso si esa construcción aparece en Descargas, no trae actualizaciones de seguridad regulares para 24.10. [\[1\]](https://lists.openwrt.org/pipermail/openwrt-announce/2026-December/000091.html)

## 1. Coincide con el dispositivo antes de descargar cualquier cosa

Mira la etiqueta en el router para el modelo completo y la revisión. Luego inicia sesión en LuCI, la interfaz web de OpenWrt, y nota la versión instalada, el modelo de dispositivo y el objetivo desde la vista general de estado. Usted está revis**and**o el hardware y la construcción ya se ejecuta en él.

Introduzca el modelo completo en el Selector de Firmware OpenWrt. Elija la serie estable mantenida y confirme la entrada exacta del hardware. Si el selector muestra los resultados separados V1 y V2, no elija el primero por hábito. Si no puede asignar su etiqueta y el objetivo instalado a una entrada, haga una pausa y comprueba las notas de instalación del dispositivo. [\[1\]](https://firmware-selector.openwrt.org/)

Antes de proceder, compare el modelo, la revisión y el destino en el selector con lo que el router informa. Nombres de productos similares pueden referirse a hardware diferente. Si el modelo exacto no tiene imagen mantenida, no descargue uno de una entrada vecina.

| Lo que tienes | Qué hacer antes de descargar |
| --- | --- |
| OpenWrt 24.10 y una coincidencia exacta compatible | Abre las instrucciones de ese dispositivo y comprueba la imagen de actualización y cualquier excepción específica del modelo. |
| OpenWrt 23.05 o anterior | No asuma que se admite una actualización directa a 25.12. Encuentre la ruta documentada para el dispositivo y la versión actual. |
| Firmware del proveedor o no hay coincidencias compatibles exactas | El firmware del proveedor necesita sus propias instrucciones de instalación. Detenga si el hardware no tiene imagen mantenida, y planifique un reemplazo soportado si es tu router principal. |

Para un router típico que ya está ejecutando OpenWrt, la imagen de actualización está etiquetada **SYSUPGRADE**. Una imagen de **FACTORY** es comúnmente destinada para una primera instalación del firmware del proveedor. Algunos dispositivos tienen una ruta de actualización o disposición de almacenamiento diferente, por lo que utilice las notas del dispositivo para resolver cualquier incertidumbre antes de parpadear.

## 2. Decida qué guardar antes de flashear

Descargue una copia de seguridad de configuración del sistema → Copia de seguridad / Flash Firmware y guardarlo en otro lugar que el router. Una copia de seguridad de la configuración no se reinstala el firmware antiguo. Por separado, registra cualquier cosa que necesites para volver a conectar el hogar: la dirección LAN del router, el tipo de conexión WAN, VLAN ISP si se requiere, nombres Wi-Fi y cualquier paquete que hayas añadido. Mantén las contraseñas y copias de seguridad privadas. Tenga las instrucciones de recuperación del modelo disponibles fuera de línea antes de comenzar; es posible que no tenga acceso a Internet mientras el router está apagado. Si no puede recuperar la conexión usted mismo, organizar una copia antes de parpadear.

Ahora lea las notas de la versión que eligió y las instrucciones para tu dispositivo. Revise las notas de la publicación para ver si hay alguna excepción a llevar encima de su configuración. OpenWrt dice que la mayoría de los dispositivos pueden llevar su configuración de 24.10 a 25.12, pero hay excepciones.El Bananapi BPI-R4, por ejemplo, ha cambiado los nombres de la interfaz de red y requiere actualización sin preservar la configuración. Ese es el tipo de detalle que la casilla de verificación Mantener ajustes no puede decidir por usted.

- Mantenga la configuración si el dispositivo y las notas de liberación dicen que la actualización lo admite.
- Comience de nuevo si las notas le dicen que. Re-introducir su configuración selectivamente; no restaurar inmediatamente el respaldo antiguo completo y traer la configuración de red incompatible de nuevo con él.
- Comprobar los paquetes adicionales por separado. Mantener la configuración no significa que cada complemento se instala después. OpenWrt 25.12 utiliza `apk`; los comandos escritos para `opkg` el 24.10 no son intercambiables.

[Imagen: Cómo actualizar OpenWrt al finalizar el soporte de la versión 24.10]

## 3. Flash por Ethernet y verificar el resultado

Utilice un ordenador conectado a un puerto LAN y elija un momento en que un breve corte de Internet es tolerable. Comprueba el archivo descargado en el registro de verificación SHA-256 publicado si se proporciona uno. En la pantalla de **Backup / Flash Firmware** de LuCI, subir la imagen de actualización correcta y revisar la comprobación de compatibilidad antes de confirmar. Si LuCI rechaza la imagen, detener y comprobar las instrucciones del dispositivo de nuevo. No utilice una opción de fuerza para superar un desajuste inexplicable. Deje la energía y Ethernet conectados mientras el router parpadea y reinicia. Una conexión del navegador caído durante el reinicio no es, por sí mismo, un flash fallido. Espere a los indicadores de estado normales del modelo antes de intentar iniciar sesión de nuevo.

Después de que vuelva, inicie sesión desde el ordenador cableado y comprueba la versión de firmware en LuCI. Luego, pruebe que un cliente puede llegar a Internet, abrir un sitio web por nombre y unirse a la red Wi-Fi prevista. Si tiene una red de invitados, VLAN o VPN, pruebe lo que realmente utiliza antes de terminar la ventana de mantenimiento. Ver un nuevo número de versión por sí solo no le dice que esos servicios regresaron.

Si el router aparece pero la antigua dirección de acceso no responde, comprueba primero la puerta de enlace actual del ordenador cableado. Si ha cambiado, utilice la puerta de enlace corriente de la conexión cableada activa y verifica que LuCI identifica tu router. Si el ordenador cableado no consigue ninguna dirección utilizable o el router no termina de comenzar, siga las instrucciones exactas de recuperación del dispositivo. No reinicia ni pruebe una imagen de firmware diferente para ver qué sucede. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/)

## FAQs

[Imagen: FAQs]

FAQs

### ¿OpenWrt 24.10 sigue siendo seguro si dice que no hay actualizaciones disponibles?

No se ofrece ninguna actualización que no le diga nada sobre el soporte de seguridad en curso. La política de diciembre dice que 24.10 está fuera de mantenimiento regular. Comprueba la serie soportada actual y si proporciona una imagen compatible para tu router exacto.

### ¿Puedo usar la imagen de fábrica para actualizarla a partir de 24.10?

Usualmente utiliza la imagen sysupgrade cuando OpenWrt ya está instalado. Siga las instrucciones de tu dispositivo si especifican un método diferente.

### ¿La actualización mantendrá mis paquetes instalados?

No necesariamente. Haga una copia de seguridad de su configuración y mantenga una lista de paquetes que instaló. Comprueba los complementos esenciales contra la liberación de destino antes de iniciar. Una vez que la conexión básica esté funcionando de nuevo, restaura o reinstala sólo los complementos que necesitas y prueba que cada uno comienza.

### ¿Puedo saltar de OpenWrt 23.05 directamente a 25.12?

OpenWrt no admite oficialmente el sysupgrade directo. Utilice la ruta de actualización documentada para tu dispositivo en lugar de aplicar estas instrucciones de 24.10 a una versión anterior.

### ¿Qué pasa si mi router no tiene una imagen estable compatible?

No flashear una imagen para otro modelo o revisión. Comprueba las notas del dispositivo para una ruta de acceso compatible. Si no hay uno, plan para reemplazar tu router principal con un dispositivo compatible.

## En resumen

¿No está seguro de si tu router ejecuta OpenWrt o el firmware original de su fabricante? Comience con ¿Tu router todavía recibe actualizaciones de seguridad? para averiguar qué fuente de soporte se aplica a tu dispositivo. Para una actualización de OpenWrt, comprueba el modelo exacto antes de elegir el archivo, las notas de la versión antes de mantener la configuración, y tanto la versión y sus tareas de red normales después de reiniciar. [\[1\]](https://routeriphub.com/es/howto/check-router-security-updates/)

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes OpenWrt Firmware Selector and release notes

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

- [1. Coincide con el dispositivo antes de descargar cualquier cosa](https://routeriphub.com/es/howto/openwrt-24-10-end-of-life-upgrade/#1-match-the-device-before-you-download-anything)
- [2. Decida qué guardar antes de flashear](https://routeriphub.com/es/howto/openwrt-24-10-end-of-life-upgrade/#2-decide-what-to-keep-before-you-flash)
- [3. Flash por Ethernet y verificar el resultado](https://routeriphub.com/es/howto/openwrt-24-10-end-of-life-upgrade/#3-flash-by-ethernet-and-verify-the-result)
- [FAQs](https://routeriphub.com/es/howto/openwrt-24-10-end-of-life-upgrade/#faqs)
- [En resumen](https://routeriphub.com/es/howto/openwrt-24-10-end-of-life-upgrade/#bottom-line)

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

- [Check Router Security Updates →](https://routeriphub.com/es/howto/check-router-security-updates/)
- [Port Forwarding Guide →](https://routeriphub.com/es/howto/port-forwarding-gaming-servers/)
- [Change Router DNS →](https://routeriphub.com/es/howto/change-router-dns/)
