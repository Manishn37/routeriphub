# Fallo de Wi-Fi en MediaTek ¿Qué routers TP-Link necesitan una actualización?

Canonical HTML: https://routeriphub.com/es/howto/tp-link-mediatek-wifi-firmware-update/

Router Security 10 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


TP-Link lista correcciones de firmware para **CVE-2026-79062** en las variantes específicas Archer, TL-MR, WR850N y EC220-F5. Coincide con su modelo, región y versión de hardware a continuación. Si está revisando la alerta Wi-Fi separada de 19 de diciembre MediaTek, TP-Link sigue evaluando qué dispositivos afecta.

[Imagen: Identifique su modelo exacto y revisión de hardware antes de revisar la tabla de asesoramiento.]

Identifique su modelo exacto y revisión de hardware antes de revisar la tabla de asesoramiento.

## ¿Qué advertencia de Wi-Fi MediaTek viste?

Dos avisos TP-Link aparecieron con cinco días de diferencia. Si el titular que lees menciona **SAEnguine** o **mt_wifi**, comienza con el aviso del 19 de diciembre. Un router puede tener instalada la corrección del 14 de diciembre mientras que su estado bajo el aviso del 19 sigue abierto.

| Asesoramiento TP-Link | Lo que confirmó TP-Link | Qué comprobar |
| --- | --- | --- |
| [14 de diciembre · CVE-2026-79062](https://www.tp-link.com/us/support/faq/5434/) | Un controlador Wi-Fi puede dañar la memoria mientras que se ponen partes de una transmisión de nuevo juntos. | Compare su producto exacto con la tabla de abajo. |
| [19 de diciembre · SAEnguine / mt_wifi](https://www.tp-link.com/us/support/faq/5441/) | Dependiendo del dispositivo, los defectos podrían permitir que alguien se una a una red sin permiso o dispositivos de desconexión. | Mantenga el firmware oficial actualizado y comprueba que el aviso para las adiciones. |

Ambos informes se refieren a alguien dentro del rango inalámbrico. Para CVE-2026-79062, TP-Link dice que la persona no necesita iniciar sesión. Cambiar su contraseña Wi-Fi por sí solo no corregirá la forma en que el conductor maneja los datos inalámbricos entrantes.

## Comprueba el nombre completo del modelo antes de descargar

Si compró el router en EE. UU., comprueba si es el **Archer C20&lt;W&gt;(US1)**. TP-Link indica la versión de hardware **V6.40/6.0** y el firmware **3.17.0 0.9.1 v605c.0 Build 261208 Rel.12684n**. Si su etiqueta solo dice Archer C20, confirme la variante con soporte antes de elegir un archivo.

La entrada Archer C20(INACT) también comienza con 3.17.0 y tiene la misma fecha de compilación. Su número de lanzamiento termina en **11343n**, mientras que la versión de US1 termina en **12684n**.

1. Lea el modelo y el campo **Ver** en la parte posterior o inferior. Copie cada dígito, incluyendo decimales. Busque el código regional en la etiqueta o en los detalles del producto.
2. Conectar a tu router y registrarse localmente. Utilice [192.168.0.1](https://routeriphub.com/es/ip/192-168-0-1/) sólo si esa es la dirección actual del router. Si no está seguro, encontrar su dirección de puerta de enlace primero. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/)
3. En muchos modelos, abre Avanzado → Sistema → Actualización de firmware. Algunos menús utilizan Herramientas del sistema. Escriba la versión completa, incluyendo los caracteres después de Construir.

[Imagen: Coincide con el modelo y el campo Ver en su propia etiqueta; etiqueta genérica se muestra para la orientación.]

Coincide con el modelo y el campo Ver en su propia etiqueta; etiqueta genérica se muestra para la orientación.

## Encuentre su modelo de TP-Link y firmware fijo

Las tablas cubren las 27 entradas en el aviso de TP-Link del 14 de diciembre, comprobado el 29 de diciembre de 2026. Muestran las versiones TP-Link identifica como fijación CVE-2026-79062. Una nueva versión oficial para su variante exacta puede estar disponible. Una compilación fija que aparece en un aviso no es necesariamente un paquete de venta al por menor descargable para cada región o unidad administrada por ISP; confirme la disponibilidad a través de su actualizador de dispositivos, TP-Link o su proveedor antes de instalar. [\[1\]](https://www.tp-link.com/us/support/faq/5434/)

### Archer C20, WR850N y EC220-F5

| Modelo y región | Equipo de ferretería | Firmware fijo para CVE-2026-79062 |
| --- | --- | --- |
| Archer C20&lt;W&gt;(US1) | V6.40/6.0 | 3.17.0 0.9.1 v605c.0 Build 261208 Rel.12684n |
| Archer C20 (INACT) | V6.48/6.8 | 3.17.0 0.9.1 v60ca.0 Build 261208 Rel.11343n |
| WR850N(IN) | V3.48/3.8 | 3.16.0 0.9.1 v6031.0 Build 261127 Rel.27211n |
| WR850N(CO) / WR850N(AR) / WR850N(MX) / WR850N(PE) | V3.40/3.0 | 3.16.0 0.9.1 v6031.0 Build 261202 Rel.21412n |
| WR850N(UA) | V3.40/3.0 | 3.16.0 0.9.1 v6040.0 Build 261201 Rel.7533n |
| WR850N(ZA) | V3.40/3.0 | 3.16.0 0.9.1 v6031.0 Build 261203 Rel.28032n |
| WR850N(EU1) | V2.40/2.0 | 3.16.0 0.9.1 v6011.0 Build 261207 Rel.28060n |
| EC220-F5(EU1) | V1.0 | 3.17.0 0.9.1 v605c.0 Build 261208 Rel.8398n |

### Archer MR200, MR202 y MR402

| Modelo y región | Equipo de ferretería | Firmware fijo para CVE-2026-79062 |
| --- | --- | --- |
| Archer MR200(ES) | V8 | 1.6.0 0.9.1 v0001.0 Build 261125 RC.72335n |
| Archer MR200(UE) | V9.0 | 1.2.0 0.9.1 v0001.0 Build 261127 RC.63179n |
| Archer MR202(UE) | V1.0 | 1.6.0 0.9.1 v0001.0 Build 261125 RC.72335n |
| Archer MR402(UE) | V1.0 | 1.6.0 0.9.1 v0001.0 Build 261118 RC.71280n |
| Archer MR402-Exterior(UE) | V1.0 | 1.2.0 0.9.1 v0001.0 Build 261119 RC.42754n |

### TL-MR100, TL-MR101, TL-MR105, TL-MR110 y TL-MR150

| Modelo y región | Equipo de ferretería | Firmware fijo para CVE-2026-79062 |
| --- | --- | --- |
| TL-MR100(EN) | V4.0 | 1.2.0 0.9.1 v0001.0 Build 261118 RC.57327n |
| TL-MR100(EU) | V3 | 1.5.0 0.9.1 v0001.0 Build 261118 Rel.57993n |
| TL-MR100(EU) | V5.0 | 1.4.0 0.9.1 v0001.0 Build 261118 Rel.57318n |
| TL-MR100-Outdoor(EU) | V1.0 | 1.2.0 0.9.1 v0001.0 Build 261119 RC.43292n |
| TL-MR101(EU) | V1.0 | 1.2.0 0.9.1 v0001.0 Build 261127 RC.57372n |
| TL-MR105(EU) | V1.20 | 1.2.0 0.9.1 v0001.0 Build 261118 RC.58803n |
| TL-MR110(EU) | V3 | 1.5.0 0.9.1 v0001.0 Build 261118 Rel.57993n |
| TL-MR150(EN) | V4.0 | 1.6.0 0.9.1 v0001.0 Build 261208 Rel.45346n |
| TL-MR150(EU) | V3.20 | 1.4.0 0.9.1 v0001.0 Build 261208 Rel.44461n |
| TL-MR150(EU) | V5.0 | 1.4.0 0.9.1 v0001.0 Build 261119 Rel.40765n |

### TL-MR3020 y TL-MR6400

| Modelo y región | Equipo de ferretería | Firmware fijo para CVE-2026-79062 |
| --- | --- | --- |
| TL-MR3020(EU) | V3.40 | 1.11.0 0.9.1 v0001.0 Build 261126 RC.35505n |
| TL-MR6400(EN) | V8.0 | 1.6.0 0.9.1 v0001.0 Build 261208 Rel.45346n |
| TL-MR6400(EU) | V7.20 | 1.4.0 0.9.1 v0001.0 Build 261208 Rel.44461n |
| TL-MR6400(EU) | V9.0 | 1.4.0 0.9.1 v0001.0 Build 261119 Rel.40765n |

## Mi modelo está en la lista. ¿Necesito actualizarlo?

Si ya tiene la compilación fija para su variante exacta, no necesita reinstalarla. Por ejemplo, un TL-MR6400(EU) V7.20 ejecutando el resultado completo de la compilación en **261208 Rel.44461n** ya coincide con su fila. La entrada V9.0 pertenece a otra revisión de hardware.

| Lo que ves | Siguiente paso |
| --- | --- |
| Coincidencia exacta del producto, firmware antiguo | Instala la actualización de seguridad correspondiente o una versión oficial posterior que lo incluya. |
| Mismo nombre de modelo, sufijo o hardware diferentes | Encontrar la página de soporte regional correcta. No utilice el archivo de la fila vecina. |
| Una versión de firmware más reciente | Comprueba el historial de versiones o solicite soporte para confirmar la corrección. Evite bajar de categoría para que coincida con esta tabla. |
| No hay fila que coincida | Esta lista no puede confirmar su estado bajo la alerta del 19 de diciembre. Comprueba el aviso provisional por separado. |

Utilice el Centro de descargas de EE.UU. para productos estadounidenses o seleccione la región apropiada en el sitio de soporte global de TP-Link. Si su proveedor de Internet suministra y administra el router, pídale al proveedor que confirme la construcción instalada antes de intentar una actualización manual. [\[1\]](https://www.tp-link.com/us/support/download/) [\[2\]](https://www.tp-link.com/en/support/download/)

### Si la actualización no está disponible en la aplicación

El equipo de soporte puede darle una respuesta más precisa cuando se incluye la versión de tu router. Aquí hay un mensaje que puede copiar.

Tengo un \[modelo y región\] con hardware \[Ver\] corriendo \[cadena de firmware completa\]. ¿Esta compilación corrige CVE-2026-79062? Si necesito una construcción diferente, ¿qué actualización está aprobada para esta unidad? ¿Hay una actualización separada para el 19 de diciembre mt_wifi advisory?

Deje las contraseñas y las teclas inalámbricas fuera del mensaje. Si el soporte necesita una foto de etiqueta, cubra primero la contraseña Wi-Fi y el código QR.

[Imagen: Utilice el procedimiento de actualización por cable documentado para su modelo específico; pantalla mostrada para orientación.]

Utilice el procedimiento de actualización por cable documentado para su modelo específico; pantalla mostrada para orientación.

## Cómo confirmar que la actualización funcionó

Lea las instrucciones de actualización de TP-Link y las notas de liberación para tu dispositivo. Si las notas de liberación mencionan un restablecimiento, guarde los detalles de conexión que necesita para volver a conectarse. [\[1\]](https://www.tp-link.com/us/support/faq/2796/)

Utilice la opción de actualización integrada si ofrece la versión correcta. Para una actualización manual, conecta mediante Ethernet cuando esté disponible y siga las instrucciones para su modelo. Mantenga el router encendido durante todo el tiempo.

Después de reiniciar, inicie sesión de nuevo y compare la versión completa instalada con la versión seleccionada. Si nada cambia, comprueba los requisitos previos de la revisión del hardware y la actualización en la guía de firmware TP-Link antes de intentarlo de nuevo. [\[1\]](https://routeriphub.com/es/howto/tp-link-router-security-update/)

## Preguntas sobre Wi-Fi MediaTek

### ¿Esto afecta a cada TP-Link Archer o Deco?

TP-Link no ha dicho que cada Archer o Deco se ve afectado. La lista del 14 de diciembre cubre ciertas variantes y no nombra ningún sistema Deco. El aviso del 19 de diciembre dice que el resultado depende del controlador y las funciones inalámbricas que cada dispositivo utiliza. Una marca compartida o proveedor de chips por sí solo no puede establecer si tu router está afectado.

### Mi router dice que es actual. ¿Qué debo hacer con la alerta del 19 de diciembre?

Mantenga la versión instalada a mano y comprueba el aviso interino de nuevo cuando TP-Link añade detalles del producto. Mientras tanto, limite el acceso a dispositivos de confianza e investigue conexiones inesperadas. No hay ninguna versión de destino modelo-específico en ese aviso para comparar con todavía.

### ¿Desactivar la gestión remota me protegerá?

Desactivarlo puede ayudar a limitar el acceso a su página de administración desde Internet. Estos problemas implican la radio Wi-Fi y su controlador. Instale la corrección de firmware relevante cuando esté disponible y desactive cualquier red inalámbrica que no use mientras espera.

**Cómo comprobamos esta guía**

Comparamos los dos avisos de diciembre de TP-Link y comprobamos cada modelo, revisión de hardware y construir con la lista del 14 de diciembre. La búsqueda cubre solamente CVE-2026-79062. Usamos documentación pública y no probamos routers físicos.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes TP-Link FAQ 5434, FAQ 5441 and firmware upgrade instructions

Actualizado 29 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [¿Qué advertencia de Wi-Fi MediaTek viste?](https://routeriphub.com/es/howto/tp-link-mediatek-wifi-firmware-update/#which-mediatek-wi-fi-warning-did-you-see)
- [Comprueba el nombre completo del modelo antes de descargar](https://routeriphub.com/es/howto/tp-link-mediatek-wifi-firmware-update/#check-the-whole-model-name-before-downloading)
- [Encuentre su modelo de TP-Link y firmware fijo](https://routeriphub.com/es/howto/tp-link-mediatek-wifi-firmware-update/#find-your-tp-link-model-and-fixed-firmware)
- [Mi modelo está en la lista. ¿Necesito actualizarlo?](https://routeriphub.com/es/howto/tp-link-mediatek-wifi-firmware-update/#my-model-is-listed-do-i-need-to-update-it)
- [Cómo confirmar que la actualización funcionó](https://routeriphub.com/es/howto/tp-link-mediatek-wifi-firmware-update/#how-to-confirm-the-update-worked)
- [Preguntas sobre Wi-Fi MediaTek](https://routeriphub.com/es/howto/tp-link-mediatek-wifi-firmware-update/#mediatek-wi-fi-questions)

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

- [Alerta de seguridad de GL.iNet para cuatro modelos antiguos →](https://routeriphub.com/es/howto/gl-inet-cve-2026-160464-160465/)
- [Vulnerabilidad crítica del Linksys E5600 ¿Qué deben hacer sus propietarios? →](https://routeriphub.com/es/howto/linksys-e5600-cve-2026-160180/)
- [Por qué el Uso a distancia de PS5 solo funciona en casa →](https://routeriphub.com/es/howto/ps5-remote-play-works-home-not-away/)
