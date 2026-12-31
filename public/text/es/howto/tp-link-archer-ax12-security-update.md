# Cómo comprobar la actualización de seguridad del TP-Link Archer AX12

Canonical HTML: https://routeriphub.com/es/howto/tp-link-archer-ax12-security-update/

Router Security 6 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Cómo comprobar la actualización de seguridad del TP-Link Archer AX12]

Si posee un Archer AX12 de TP-Link, comprueba la versión de hardware en su etiqueta antes de descargar el firmware. TP-Link lista 1.5.4 Construya 20261118 como la solución para Archer AX 12 (EU) V1. Utilice la página de soporte para el país donde compró el router, especialmente si el código de la región difiere.

¿Usando un router TP-Link diferente? Vea nuestra guía de actualización de seguridad de router TP-link para comprobar el modelo, región y firmware correctos. [\[1\]](https://routeriphub.com/es/howto/tp-link-router-security-update/)

## ¿Qué se fijó TP-Link en el Archer AX12?

El asesoramiento de seguridad de TP-Link del 21 de diciembre de 2026 cubre **CVE-2026-114172**, un defecto en el controlador VPN Archer AX12 V1. TP-Link lo valora como alto. Alguien en la red local que ya haya iniciado sesión como administrador del router podría usar el defecto para tomar el control total del dispositivo. [\[1\]](https://www.tp-link.com/us/support/faq/5442/)

Saber la contraseña Wi-Fi por sí solo no cumple con esas condiciones. Si comparte la contraseña de administrador del router con alguien que ya no gestiona tu red, cámbiela así como la instalación de la actualización.

## Cómo comprobar su firmware Archer AX12

Gire el router y busque **Ver** junto al número de modelo. Copiar la revisión completa del hardware, incluyendo los dígitos después del punto decimal. Encontrará la versión de software instalada en una pantalla diferente.

[Imagen: Lea los campos modelo, región y Ver en la etiqueta del router antes de elegir firmware.]

Lea los campos modelo, región y Ver en la etiqueta del router antes de elegir firmware.

1. Conéctese al Archer AX12 por Ethernet o tu red Wi-Fi principal. Abre **tplinkwifi.net** en la barra de direcciones del navegador.
2. Inicia sesión con la contraseña de administrador local o el ID de TP-Link vinculado a este router. Si la página no se abre, encuentra la dirección de configuración actual del router. [\[1\]](https://routeriphub.com/es/howto/access-my-router-settings-page/)
3. Ir a Advanced → System → Actualización de firmware. Copiar la versión de hardware y toda la línea de firmware, incluyendo el número después de **Build**.
4. Haga clic en Comprobar para las actualizaciones. Compare la versión instalada con la actualización ofrecida para ese dispositivo.

Aquí está cómo leer el nombre TP-Link da la versión fija, **AX12(EU)_V1_1.5.4 Build 20261118**.

| Parte del nombre | Lo que te dice |
| --- | --- |
| AX12 | Coincide con el modelo exacto de Archer. AX1500 en la caja describe una clase de velocidad compartida por varios routers. |
| (EU) | Este archivo pertenece a la línea de firmware de la UE. |
| V1 | Esta es la versión de hardware nombrada en el aviso. |
| 1.5.4 Build 20261118 | Estos dos números identifican la versión de software y la construcción. |

La página de descarga de Archer AX12 V1 de TP-Link lista el archivo de la UE con una fecha de publicación del 19 de diciembre de 2026. Por eso el número de noviembre en su pantalla puede coincidir con la descarga de diciembre. [\[1\]](https://www.tp-link.com/en/support/download/archer-ax12/v1/)

## ¿Por qué la página de descarga muestra una versión diferente?

TP-Link distribuye diferentes archivos de firmware por mercado. Un Archer AX12 comprado en la India es un buen ejemplo. El 23 de diciembre de 2026, la página V1 de TP-Link India en la lista Archer AX 12(US)_V1_1.5.1 Build 20260721. Esa etiqueta de los EE.UU. puede aparecer incluso cuando usted compró el router en la India. [\[1\]](https://www.tp-link.com/in/support/download/archer-ax12/v1/)

| Lo que encuentres | Qué hacer a continuación |
| --- | --- |
| EU V1 con 1.5.3 Construcción 20261008 | Esta es una versión anterior de la UE. Busque 1.5.4 Build 20261118 o la actualización más reciente que ofrece TP-Link para tu dispositivo. |
| EU V1 con 1.5.4 Construcción 20261118 | Tiene la versión nombrada en el aviso. Siga revisando para las actualizaciones posteriores. |
| Una etiqueta estadounidense, un código de región diferente o una revisión de hardware poco clara | Utilice la página de soporte local para el país de compra. Pregunte a TP-Link que construye cubre el asesoramiento para su unidad. |

¿Qué pasa si usted está en los Estados Unidos? El consejo dice que TP-Link no vendió AX12 V1 en los Estados Unidos. Si usted importó uno, comprueba dónde se vendió originalmente. Su ubicación actual y el país mostrado en un resultado de búsqueda pueden ambos señalarle al archivo incorrecto.

## Instale la actualización y verifica la compilación

Si **Online Upgrade** ofrece una actualización que coincida, utilice esa opción primero. Antes de comenzar, guarde una copia de su configuración. El manual AX12 pone **Backup & Restore** en Herramientas del Sistema avanzadas →. Mantenga la copia de seguridad privada.

[Imagen: Para la solución UE nombrada, confirme tanto 1.5.4 como Build 20261118 después del reinicio.]

Para la solución UE nombrada, confirme tanto 1.5.4 como Build 20261118 después del reinicio.

1. Conecta tu ordenador a un puerto LAN con un cable Ethernet si es posible. Pausa grandes transferencias y deja el router conectado.
2. En la página de actualización de firmware, seleccione Actualizar en Actualización en línea. Deja que el router termine de instalar y reiniciar.
3. Inicie sesión de nuevo y lea la línea de firmware instalada. Para la solución UE nombrada, confirme tanto **1.5.4** como **Build 20261118**. Si TP-Link ha suministrado una versión más reciente, comprueba contra esa versión en su lugar.
4. Abre un sitio web. Si utiliza la VPN del router, vuelva a conectarse y comprueba que funciona.

Para una actualización manual, seleccione primero el país de compra. Encuentre el Archer AX12 en Soporte técnico, elija la revisión de hardware correspondiente y lea las notas para esa versión exacta. Por ejemplo, la lista de la India para 1.5.1 requiere 1.4.1 Build 20260410 o posterior. Comprueba cada versión por separado. [\[1\]](https://www.tp-link.com/en/choose-your-location/)

Extraiga la descarga si es un archivo ZIP. En Actualización local, haga clic en Examinar, seleccione el archivo de firmware extraído y confirme Actualizar. Mantenga el archivo de copia de seguridad separado. Una copia de seguridad de configuración también puede tener una extensión .bin.

## ¿Qué pasa si el router dice que está actualizado?

| Lo que muestra el router | Siguiente paso |
| --- | --- |
| No hay actualización, pero la página regional que coincide tiene una nueva construcción | Vuelve a comprobar el selector de hardware y libera notas antes de usar la actualización local. |
| No hay una fijación de coincidencia en el sitio local | Pregunta TP-Link si CVE-2026-114172 se aplica a tu línea de firmware exacta y qué construcción lo resuelve. |
| El router rechaza el archivo | Detenga y compare el modelo, la región, la revisión de hardware y los requisitos previos. No renombrar el archivo para forzarlo a través. |

Enviar soporte para el modelo, revisión completa del hardware, país de compra y construcción instalada. Deje sus contraseñas y la configuración de copia de seguridad fuera del mensaje. Si varias actualizaciones parecen faltar, comprueba si tu router todavía recibe actualizaciones de seguridad. [\[1\]](https://routeriphub.com/es/howto/check-router-security-updates/)

## Preguntas frecuentes

### ¿Puedo instalar firmware de la UE en un Archer AX12 con la etiqueta estadounidense?

Utilice la versión TP-Link aprueba para su unidad específica. Un nombre de modelo similar no establece la compatibilidad entre las regiones. Si el sitio de su país de compra lista un archivo de los EE.UU. y no está seguro de qué versión se aplica, obtenga confirmación de TP-Link antes de cargar cualquier cosa.

### ¿Desactivar la VPN soluciona esta vulnerabilidad?

TP-Link recomienda una actualización de firmware para los routers afectados. Su asesoramiento no identifica el desconectamiento de la VPN como una solución. Incluso si nunca utiliza la función VPN, comprueba el software instalado y siga las instrucciones de actualización de su hardware y región.

### ¿Un reinicio de fábrica instalará la actualización de seguridad?

No. Un restablecimiento borra la configuración del router. El firmware instalado permanece en el dispositivo. Para volver a la pantalla del firmware, utilice la guía de acceso TP-Link. Puede comprobar la versión sin borrar ninguna de sus configuraciones. [\[1\]](https://routeriphub.com/brands/tp-link/)

*Listas de firmware regional y de asesoramiento comprobadas el 23 de diciembre de 2026. Esta guía utiliza la documentación de TP-Link. No se probó ningún router físico.*

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes TP-Link security advisory and regional firmware listings

Actualizado 23 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [¿Qué se fijó TP-Link en el Archer AX12?](https://routeriphub.com/es/howto/tp-link-archer-ax12-security-update/#what-did-tp-link-fix-on-the-archer-ax12)
- [Cómo comprobar su firmware Archer AX12](https://routeriphub.com/es/howto/tp-link-archer-ax12-security-update/#how-to-check-your-archer-ax12-firmware)
- [¿Por qué la página de descarga muestra una versión diferente?](https://routeriphub.com/es/howto/tp-link-archer-ax12-security-update/#why-does-the-download-page-show-a-different-version)
- [Instale la actualización y verifica la compilación](https://routeriphub.com/es/howto/tp-link-archer-ax12-security-update/#install-the-update-and-verify-the-build)
- [¿Qué pasa si el router dice que está actualizado?](https://routeriphub.com/es/howto/tp-link-archer-ax12-security-update/#what-if-the-router-says-its-up-to-date)
- [Preguntas frecuentes](https://routeriphub.com/es/howto/tp-link-archer-ax12-security-update/#frequently-asked-questions)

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

- [Cómo actualizar el firmware del GL.iNet Beryl AX →](https://routeriphub.com/es/howto/update-gl-inet-beryl-ax-firmware/)
- [GL.iNet Router Security Update →](https://routeriphub.com/es/howto/gl-inet-router-security-update-cve-2026-156901/)
- [Update Nighthawk Firmware →](https://routeriphub.com/es/howto/update-netgear-nighthawk-firmware/)
