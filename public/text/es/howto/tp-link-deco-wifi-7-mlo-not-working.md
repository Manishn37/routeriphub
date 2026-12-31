# Qué hacer si MLO no funciona en un TP-Link Deco con Wi-Fi 7

Canonical HTML: https://routeriphub.com/es/howto/tp-link-deco-wifi-7-mlo-not-working/

Wi-Fi y redes mesh 7 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Respuesta rápida

Si el MLO de Deco TP-Link sigue cayendo, pruebe el mismo dispositivo Wi-Fi 7 junto a un Wi-Fi 7 Deco en las redes regular y MLO. Comprueba qué Deco sirve el dispositivo. Si sólo falla la conexión MLO, compare las bandas, software y controlador compatibles con el cliente antes de cambiar toda la malla.

[Imagen: Compare el mismo portátil con Wi-Fi y MLO junto a una unidad Wi-Fi compatible 7.]

Compare el mismo portátil con Wi-Fi y MLO junto a una unidad Wi-Fi compatible 7.

## ¿Debería tu dispositivo usar dos bandas?

La operación multi-enlace (MLO) permite que un dispositivo Wi-Fi 7 compatible use más de un enlace inalámbrico. Las bandas disponibles dependen del Deco, el teléfono o el portátil en particular, y el software en ambos. El logotipo Wi-Fi 7 por sí solo no te dice qué combinación esperar.

| Su equipo | Qué esperar |
| --- | --- |
| [Deco BE25](https://www.tp-link.com/us/deco-mesh-wifi/product-family/deco-be25/) | Este modelo de doble banda tiene 2.4 y 5 GHz. No hay radio de 6 GHz en este modelo. No espere una conexión MLO de 5 + 6 GHz de ella. |
| [Deco BE85](https://www.tp-link.com/us/deco-mesh-wifi/product-family/deco-be85/v1/) | Este modelo de tres bandas añade 6 GHz. Un cliente todavía necesita apoyar las bandas que está tratando de utilizar. |
| Deco XE75 | Wi-Fi 6E puede proporcionar 6 GHz de servicio. El XE75 no puede proporcionar una conexión Wi-Fi 7 MLO a tu teléfono o portátil. |
| Deco X20 o X55 | Estos 6 Wi-Fi pueden servir a clientes Wi-Fi ordinarios en una malla mixta. Prueba MLO en una unidad Wi-Fi 7. |

Considere un BE85 en la sala de estar y un XE75 más viejo arriba. En una red común entre modelos, el teléfono puede permanecer conectado a medida que se mueve, pero ya no tiene la opción de utilizar MLO en el XE75. Si utiliza un nombre de red MLO solo separado, esa red sólo está disponible en unidades Wi-Fi 7 Deco. Comprueba la unidad vinculada antes de decidir que la BE85 es deficiente.

[Imagen: Comprueba cada revisión real de modelos y hardware; oculte los códigos de identificación antes de compartir una foto.]

Comprueba cada revisión real de modelos y hardware; oculte los códigos de identificación antes de compartir una foto.

## Falta la red MLO

Comience con el número de modelo en cada Deco. En la aplicación, seleccione tu red de inicio y comprueba Más → Sistema → Actualizar Deco, la ruta de actualización de firmware documentada. Revisar las actualizaciones disponibles en un momento conveniente y dejar la energía conectada mientras se está realizando una actualización. La guía Wi-Fi 7 de TP-Link dice que algunas características dependen de firmware compatible a través de la malla. [\[1\]](https://www.tp-link.com/us/support/faq/1599/) [\[2\]](https://www.tp-link.com/us/support/faq/3594/)

Busque la red MLO en la configuración de Wi-Fi del Deco seleccionado cuando esté disponible. La guía de configuración BE85 V2 de EE.UU. muestra un paso separado para elegir un nombre de red MLO y contraseña. Comprueba el nombre real que guardó en lugar de asumir que termina en “MLO”. [\[1\]](https://static.tp-link.com/upload/manual/2023/202304/20230426/1910013376_Deco%20BE85%28US%292.0_User%20Guide_REV2.0.0.pdf#page=7)

Si la aplicación no tiene opción MLO, comprueba la unidad principal y cada satélite con la guía de modelo mixto de TP-Link. El Deco principal influye en la disponibilidad de las características. El firmware compatible en todas las unidades puede ser necesario para las características de malla de ancho, pero sólo el Wi-Fi 7 unidades ofrecen MLO. Si la opción existe, pero sólo un portátil no puede ver la red, comprobar que portátil primero. [\[1\]](https://www.tp-link.com/us/support/faq/2248/)

## Verificar la OPF en un portátil Windows 11

Hay dos preguntas diferentes aquí. ¿Puede el adaptador usar Wi-Fi 7? ¿Y qué ve Windows en esta conexión ahora?

1. Abrir Configuración → Sistema → Acerca de y leer la versión de Windows. Microsoft introdujo Wi-Fi 7 soporte en Windows 11 versión **24H2**.
2. En Terminal o Command Prompt, ejecute controladores netsh wlan show. Busque **802.11be** bajo tipos de radio soportados. Una entrada 802.11ax sin 802.11be indica Wi-Fi 6 o 6E de soporte, no confirmado Wi-Fi 7 con el controlador instalado. Comprueba el soporte personal de WPA3 en la misma salida; no apague la seguridad.
3. Conéctese a la red deseada. Vaya a Configuración → Red e Internet → Wi-Fi, abre las propiedades de la red conectada y lea la banda de red (canal).

La guía Wi-Fi de Microsoft explica cómo leer ese campo. Múltiples bandas en ese campo confirman el soporte MLO en la conexión. El campo no mide cuánto tráfico cruzó cada banda. Una sola banda es una razón para investigar el cliente, las capacidades de banda y la red, no por sí misma evidencia de un fallo de hardware. [\[1\]](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/faster-and-more-secure-wi-fi-in-windows)

| Lo que muestra Windows | Siguiente paso |
| --- | --- |
| No 802.11b) | Verifica el modelo de adaptador real con el fabricante de PC e instale el controlador recomendado. |
| 802.11be está en la lista, pero sólo aparece una banda | Vuelve a comprobar el nombre de la red y el Deco vinculado. Compare de nuevo cerca de la unidad Wi-Fi 7. En un BE25, 6 GHz nunca estará disponible; en un BE85, comprueba si el cliente soporta la banda. |
| Dos bandas aparecen, pero la llamada sigue cayendo | Ejecutar la comparación de abajo. Una prueba de velocidad por sí sola puede perder una breve interrupción. |

[Imagen: En Windows 11, comprueba el campo de banda de red en las propiedades de la red Wi-Fi conectada.]

En Windows 11, comprueba el campo de banda de red en las propiedades de la red Wi-Fi conectada.

## Comparar Wi-Fi regular con MLO en el mismo lugar

Si su sistema tiene nombres Wi-Fi separados, deje ambos activados. Comience junto a la unidad Wi-Fi 7, utilice el mismo portátil y repita la actividad que normalmente falla. Comprueba la unidad conectada entre las carreras para que no se compare accidentalmente dos satélites diferentes.

| Resultado del ensayo | Qué investigar |
| --- | --- |
| Sólo cae MLO en un portátil | Comprueba las actualizaciones de Windows y el controlador de adaptador. Volver a probar con un segundo cliente compatible si tiene uno. |
| Ambas redes caen en varios dispositivos | Comprueba las luces de la unidad Deco y la conexión que alimenta la unidad principal. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-red-light/) |
| Ambos trabajan al lado de la BE85 pero fallan arriba | Comprueba qué satélite sirve esa habitación y cómo se conecta a la unidad principal. [\[1\]](https://routeriphub.com/es/howto/tp-link-deco-ethernet-backhaul/) |
| Sólo la primera conexión después de despertar el portátil falla | Pruebe el wi-fi de Windows después de los controles de sueño. [\[1\]](https://routeriphub.com/es/howto/windows-11-wifi-disconnects-after-sleep/) |

Si la red regular es estable, úselo para llamadas mientras resuelve problemas. Mantenga una nota del modelo afectado Deco, versión del controlador del cliente, lecturas de banda y hora exacta de la siguiente gota. Estos detalles hacen que un problema MLO repetible sea mucho más fácil de reportar. Si el mismo síntoma aparece en varios dispositivos compatibles, utilice su modelo Deco, firmware y estas comparaciones al contactar con TP-Link. También puede investigar la compatibilidad de 6 GHz por separado en los modelos que lo soportan. [\[1\]](https://routeriphub.com/es/howto/wifi-7-6ghz-setup-guide/)

## Preguntas frecuentes

### ¿Mi teléfono necesita mostrar dos iconos de Wi-Fi?

No. Un teléfono puede mostrar un indicador Wi-Fi incluso cuando la conexión utiliza múltiples enlaces. Busque información del fabricante del dispositivo sobre sus capacidades Wi-Fi 7. Si el teléfono no muestra detalles de enlaces, el icono por sí solo no confirmará o descartará MLO.

### ¿Por qué no es MLO el doble de rápido?

Un segundo enlace no duplica la velocidad de internet entregada a la casa. El hardware del cliente, las combinaciones de bandas soportadas y el camino entre unidades Deco pueden limitar el resultado. Compare las interrupciones durante la misma tarea, así como la velocidad de descarga antes de decidir si MLO ayuda.

**Cómo comprobamos esta guía**

Comparamos las especificaciones BE25 y BE85 con las instrucciones de configuración de TP-Link y la guía Wi-Fi 7 de Microsoft. No realizamos pruebas de hardware de mano.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes TP-Link support documentation and Apple/Microsoft device guidance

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

- [¿Debería tu dispositivo usar dos bandas?](https://routeriphub.com/es/howto/tp-link-deco-wifi-7-mlo-not-working/#should-your-device-be-using-two-bands)
- [Falta la red MLO](https://routeriphub.com/es/howto/tp-link-deco-wifi-7-mlo-not-working/#the-mlo-network-is-missing)
- [Verificar la OPF en un portátil Windows 11](https://routeriphub.com/es/howto/tp-link-deco-wifi-7-mlo-not-working/#verify-mlo-on-a-windows-11-laptop)
- [Comparar Wi-Fi regular con MLO en el mismo lugar](https://routeriphub.com/es/howto/tp-link-deco-wifi-7-mlo-not-working/#compare-regular-wi-fi-with-mlo-in-the-same-spot)
- [Preguntas frecuentes](https://routeriphub.com/es/howto/tp-link-deco-wifi-7-mlo-not-working/#frequently-asked-questions)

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

- [Qué hacer si un solo dispositivo no se conecta al Wi-Fi de Deco →](https://routeriphub.com/es/howto/one-device-wont-connect-deco-wifi/)
- [Cómo configurar TP-Link Deco como punto de acceso →](https://routeriphub.com/es/howto/tp-link-deco-access-point-mode/)
- [Qué hacer si tu TP-Link Deco se reinicia solo →](https://routeriphub.com/es/howto/tp-link-deco-keeps-restarting/)
