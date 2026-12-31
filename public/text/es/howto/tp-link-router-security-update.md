# Cómo comprobar las actualizaciones de seguridad de tu router TP-Link

Canonical HTML: https://routeriphub.com/es/howto/tp-link-router-security-update/

Router Security 7 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Antes de actualizar tu router TP-Link, comprueba su número de modelo, versión de hardware y firmware instalado. Compare estos detalles con los avisos oficiales de seguridad de TP-Link. Una aplicación que dice que tu router está actualizado no significa necesariamente que todavía esté recibiendo parches de seguridad o que se haya corregido cada vulnerabilidad conocida.

[Imagen: Los ajustes de firmware se encuentran en la interfaz de gestión local del router. La disposición varía según el modelo.]

Los ajustes de firmware se encuentran en la interfaz de gestión local del router. La disposición varía según el modelo.

## 1. Encuentre la versión de hardware y firmware de tu router

Gire tu router y busque la etiqueta cerca de su número de serie. Debe encontrar un nombre de modelo y una revisión de hardware marcada como **Ver**.

[Imagen: Busque el nombre del modelo y el campo Ver en su propia etiqueta de router.]

Busque el nombre del modelo y el campo Ver en su propia etiqueta de router.

Conéctese al Wi-Fi principal de su propio router o a un puerto LAN. Abre sus ajustes a través de [192.168.0.1](https://routeriphub.com/es/ip/192-168-0-1/) sólo si es la puerta de enlace actual de tu router, o utilice `tplinkwifi.net` si su modelo lo admite. Confirme que la página pertenece a tu router antes de introducir la contraseña del administrador. Si ve una advertencia de seguridad inesperada, detenga y verifica la dirección y el método de conexión.

En muchos routers Archer, los detalles del firmware y hardware instalados aparecen en Avanzado → Sistema → Actualización de firmware.

Anote estos cuatro detalles:

| Información | Ejemplo |
| --- | --- |
| Modelo del router | Archer AX55 |
| Versión de hardware | V1 |
| Firmware regional | US |
| Firmware instalado | Versión completa y número de compilación |

La etiqueta de tu router y el firmware instalado diferirán. Grabe la revisión completa del hardware, incluyendo cualquier dígito decimal.

Si la etiqueta de tu router dice V2, no descargues un archivo de firmware V1 simplemente porque tiene una fecha de lanzamiento más reciente.

## 2. Comprueba si TP-Link ha lanzado un parche de seguridad

Visite el Centro de Seguridad de Productos TP-Link y busque avisos que mencionen su modelo de router. [\[1\]](https://www.tp-link.com/us/product-security/)

Lea la tabla de productos afectados cuidadosamente. Las advertencias de seguridad suelen identificar revisiones particulares del hardware y las versiones del firmware que abordan la vulnerabilidad reportada.

Por ejemplo, el asesoramiento de TP-Link que cubre CVE-2026-9254 y vulnerabilidades relacionadas enumera las siguientes versiones fijas:

| router | Equipo de ferretería | Firmware fijo incluido en la lista consultiva |
| --- | --- | --- |
| Archer BE800 | V1 | 1.4.2 Build 260708 |
| Archer BE3600 | V1 | 1.2.6 Build 20260617 |
| Archer AX75 | V1 | 1.1.6 Build 260716 |
| Archer AX55 | V1 | 1.5.14 Build 20261020 |

El 25 de diciembre de 2026 se verificó el asesoramiento de seguridad de TP-Link. Proporciona enlaces a las descargas de firmware regionales para los modelos afectados. [\[1\]](https://www.tp-link.com/us/support/faq/5264/)

**Archer AX55 (US) V1:** Las notas de lanzamiento para [1.5.14 Build 20261020](https://www.tp-link.com/us/support/download/archer-ax55/v1/#Firmware) requieren 1.1.7 Build 20230213 o más tarde antes de la instalación. TP-Link dice que esta actualización no puede ser degradada. Una copia de seguridad de configuración no es una reversión de firmware.

Estas versiones abordan las vulnerabilidades identificadas en ese aviso. No son necesariamente el firmware más reciente disponible o compatibles con cada variante regional.

Los propietarios de Archer AX12 deben seguir nuestra guía de actualización de seguridad separada de Archer Ax12, que explica los requisitos de hardware y firmware regional para ese modelo. [\[1\]](https://routeriphub.com/es/howto/tp-link-archer-ax12-security-update/)

## 3. Actualiza tu router TP-Link de forma segura

Elija un momento en que nadie necesita Internet. Tu router puede reiniciarse durante la instalación, desconectándose temporalmente teléfonos, computadoras y dispositivos inteligentes para el hogar.

### Actualizar usando la aplicación TP-Link Tether

Si tu router es compatible con actualizaciones de firmware basadas en la nube:

1. Conecta tu teléfono a tu router principal Wi-Fi. Abre la aplicación Tether y seleccione tu router.
2. Ir a Más → Sistema → Actualización de firmware.
3. Comprueba si una versión más reciente está disponible. Lea las notas de la versión (incluyendo cualquier configuración-restablecimiento o instrucciones previas) antes de comenzar.
4. Inicie la actualización y espere a que el router se reinicia.
5. Reconectar y confirmar la versión de firmware instalada.

[Imagen: Busque Firmware Update. Utilice la ruta documentada arriba para los modelos compatibles; la interfaz varía según la versión del router y la aplicación.]

Busque Firmware Update. Utilice la ruta documentada arriba para los modelos compatibles; la interfaz varía según la versión del router y la aplicación.

Los nombres de menú pueden diferir entre los modelos de router y las versiones de la aplicación. Para el diseño exacto de la pantalla, consulte las instrucciones de actualización de firmware de TP-Link enlazadas a continuación.

### Actualizar a través de la página de configuración del router

Conectar un ordenador a un puerto LAN utilizando un cable Ethernet siempre que sea posible.

Abre `tplinkwifi.net` e inicie sesión usando la contraseña de administrador de tu router. Navegue a Avanzado → Sistema → Actualización de firmware o la sección correspondiente de actualización de firmware.

Si hay una opción de actualización en línea disponible, comprueba si hay actualizaciones y siga las instrucciones en pantalla.

¿No puede abrir la página de gestión? Utilice nuestra guía de acceso de configuración del router para encontrar la dirección actual antes de restablecer nada. [\[1\]](https://routeriphub.com/es/howto/access-my-router-settings-page/)

### Instalar el firmware manualmente

Los routers sin soporte de TP-Link Cloud necesitan una actualización manual del firmware. Siga las instrucciones de firmware del fabricante para su modelo exacto. [\[1\]](https://www.tp-link.com/us/support/faq/2796/)

Descárgalo desde el sitio web oficial de soporte de TP-Link para la región de compra del router. Seleccione la revisión correcta del hardware y lea las notas de la versión.

Respalde su configuración si el router lo soporta y mantenga el archivo privado. Comprueba cualquier firmware previo en las notas de lanzamiento. Extraiga el archivo descargado y seleccione el archivo de firmware especificado en las instrucciones del fabricante, no la copia de seguridad de su configuración.

Cargar el archivo a través de la página de actualización del firmware. No desconecta la energía o Ethernet mientras la instalación se está ejecutando.

Espere a que el router se reinicia completamente antes de intentar acceder a sus ajustes de nuevo.

## 4. Tether dice que tu router está actualizado. ¿Es seguro?

Hay varias razones por las que una actualización puede no aparecer en la aplicación.

| Lo que ves | Qué comprobar a continuación |
| --- | --- |
| Tether informa que la última versión está instalada | Compare el número completo de construcción con el asesoramiento de seguridad pertinente. |
| Una versión más reciente aparece en el sitio web de TP-Link | Confirme la revisión de hardware, la región de compra y notas de lanzamiento. |
| Tu router rechaza el archivo de firmware | Detenga y verifica la compatibilidad. No obligue la instalación. |
| No han aparecido actualizaciones de firmware durante años | Comprueba si el modelo ha alcanzado el extremo de soporte. |
| Su ISP suministró el router TP-Link | Pregunte al proveedor si gestiona actualizaciones de firmware. |

Un parche de seguridad puede requerir la instalación manual en algunos dispositivos antiguos. Comprueba las instrucciones del fabricante en lugar de suponer que cada actualización llegará a través de Tether.

## 5. ¿Debería reemplazar un viejo router TP-Link?

Algunos routers más antiguos continúan proporcionando acceso a Internet mucho después de que termine el mantenimiento de seguridad regular.

En su asesoramiento para CVE-2023-50224, TP-Link identificó varios productos heredados fuera de su ciclo de vida normal de mantenimiento. Algunos recibieron parches adicionales, mientras que otros quedaron sin parches. [\[1\]](https://www.tp-link.com/us/support/faq/5058/)

Instalar un parche de seguridad excepcional no significa que el router haya regresado al soporte de seguridad regular.

Si su modelo ya no se mantiene, considere reemplazarlo por un dispositivo compatible. Mientras organiza un reemplazo, instale cualquier actualización oficial aplicable, desactive la gestión remota innecesaria y utilice una contraseña de administrador fuerte.

Nuestra guía para comprobar el soporte de seguridad del router explica cómo distinguir el firmware disponible más reciente del soporte de fabricante en curso.Para CVE-2026-79062, utilice el modelo y firmware de búsqueda. [\[1\]](https://routeriphub.com/es/howto/check-router-security-updates/) [\[2\]](https://routeriphub.com/es/howto/tp-link-mediatek-wifi-firmware-update/)

## 6. Comprueba tu router después de la actualización de seguridad

Una vez que el router se haya reiniciado, abre de nuevo sus ajustes.

Confirme que el firmware instalado coincide con la versión que tenía la intención de instalar. A continuación, comprueba que tu conexión a Internet funciona, que sus redes Wi-Fi habituales están disponibles y que los dispositivos conectados pueden acceder a Internet.

Revise la configuración de acceso al administrador y DNS para cambios inesperados.

Si sospecha que alguien obtuvo previamente acceso no autorizado a tu router, instalar una actualización por sí solo puede no ser suficiente. Póngase en contacto con TP-Link o su proveedor de Internet para obtener instrucciones de recuperación y cambiar contraseñas potencialmente expuestas desde un dispositivo de confianza.

Evite restaurar una configuración antigua automáticamente si sospecha que contiene ajustes no autorizados.

## Preguntas frecuentes

### ¿Necesita cada router TP-Link la misma actualización de seguridad?

No. Las actualizaciones de seguridad dependen del modelo exacto, revisión de hardware, rama de firmware y a veces la región donde se compró el router. Siempre revise la tabla de productos afectados en el aviso pertinente.

### ¿Puedo instalar firmware estadounidense en un router indio TP-Link?

No asuma que los archivos son intercambiables. TP-Link aconseja a los clientes que utilicen firmware destinado a la región de compra de tu dispositivo y la versión de hardware.

### ¿Actualizar el firmware de TP-Link eliminará mis ajustes?

Depende de la versión del firmware. Algunas actualizaciones conservan la configuración existente, mientras que otras requieren que se recreen los ajustes. Lea las notas de la versión y guarde una copia de seguridad de configuración compatible antes de instalar.

### ¿Necesito restablecer mi router después de una actualización de seguridad?

No normalmente. Primero verifica el firmware instalado y pruebe tu conexión. Sólo realice un restablecimiento de fábrica cuando el fabricante lo recomiende o cuando un procedimiento de recuperación específico lo requiera.

### ¿Se instalan actualizaciones de seguridad TP-Link Deco a través de Tether?

Los sistemas de malla Deco generalmente utilizan la aplicación Deco para la gestión de firmware. Siga las instrucciones para su modelo Deco exacto en lugar de aplicar procedimientos de actualización de Archer o Tether.

Documentación del fabricante y avisos de seguridad comprobados. Las imágenes son guías visuales en lugar de capturas de dispositivos. No se ha probado ningún router físico.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes TP-Link security advisories and firmware release notes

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

- [1. Encuentre la versión de hardware y firmware de tu router](https://routeriphub.com/es/howto/tp-link-router-security-update/#1-find-your-routers-hardware-and-firmware-version)
- [2. Comprueba si TP-Link ha lanzado un parche de seguridad](https://routeriphub.com/es/howto/tp-link-router-security-update/#2-check-whether-tp-link-has-released-a-security-patch)
- [3. Actualiza tu router TP-Link de forma segura](https://routeriphub.com/es/howto/tp-link-router-security-update/#3-update-your-tp-link-router-safely)
- [4. Tether dice que tu router está actualizado. ¿Es seguro?](https://routeriphub.com/es/howto/tp-link-router-security-update/#4-tether-says-your-router-is-up-to-date-is-it-secure)
- [5. ¿Debería reemplazar un viejo router TP-Link?](https://routeriphub.com/es/howto/tp-link-router-security-update/#5-should-you-replace-an-old-tp-link-router)
- [6. Comprueba tu router después de la actualización de seguridad](https://routeriphub.com/es/howto/tp-link-router-security-update/#6-check-your-router-after-the-security-update)
- [Preguntas frecuentes](https://routeriphub.com/es/howto/tp-link-router-security-update/#frequently-asked-questions)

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

- [Cómo comprobar la actualización de seguridad del TP-Link Archer AX12 →](https://routeriphub.com/es/howto/tp-link-archer-ax12-security-update/)
- [Cómo actualizar el firmware del GL.iNet Beryl AX →](https://routeriphub.com/es/howto/update-gl-inet-beryl-ax-firmware/)
- [GL.iNet Router Security Update →](https://routeriphub.com/es/howto/gl-inet-router-security-update-cve-2026-156901/)
