# Cómo separar las redes Wi-Fi de 2,4 y 5 GHz

Canonical HTML: https://routeriphub.com/es/howto/separate-2-4-ghz-and-5-ghz-wifi/

Wi-Fi y redes mesh 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Apaga **Smart Connect** o el ajuste que combina las bandas Wi-Fi, luego da 2,4 GHz y 5 GHz diferentes nombres de red. Guarde ambos nombres y compruébelos en un teléfono de doble banda. Algunos routers mantienen el mismo nombre en ambas bandas incluso después de apagar Smart Connect.

[Imagen: Comprueba si ambos nombres Wi-Fi aparecen después de guardar.]

Comprueba si ambos nombres Wi-Fi aparecen después de guardar.

Antes de dividir, comprueba si utiliza Wi-Fi 6E o Wi-Fi 7 con la banda de 6 GHz. La guía de compatibilidad de Apple recomienda un nombre compartido en las tres bandas. Los nombres separados pueden limitar la compatibilidad en los dispositivos Apple compatibles; primero, prueba la opción de configuración temporal si solo necesitas conectar un accesorio. [\[1\]](https://support.apple.com/en-us/102285)

## ¿Qué banda debería conservar el nombre antiguo?

Si ya tienes una docena de enchufes inteligentes en `MapleHome`, mantén ese nombre y contraseña en 2,4 GHz. Renombra sólo la banda de 5 GHz a `MapleHome-5`. Puede mover un puñado de portátiles y teléfonos sin configurar cada enchufe de nuevo, siempre que la seguridad de 2,4 GHz y la contraseña se mantengan compatibles.

| Qué desea mantener conectado | Nombre para dejar en paz | Cambia este |
| --- | --- | --- |
| Luces y enchufes de 2,4 GHz existentes | 2,4 GHz | Dar 5 GHz un nuevo nombre |
| Laptops que deben permanecer en 5 GHz | 5 GHz | Dar 2,4 GHz un nuevo nombre y reconectar los dispositivos antiguos |
| Un único accesorio nuevo durante la configuración | Ambas, si es posible | Primero pruebe una opción temporal de configuración de 2,4 GHz |

Si sólo necesita emparejar un enchufe inteligente, pruebe sus instrucciones de configuración en la red combinada primero. Un dispositivo de 2,4 GHz puede unirse a una radio compatible de 2,4 GHz incluso cuando tu teléfono utiliza 5 GHz. [\[1\]](https://routeriphub.com/es/howto/smart-plug-wont-connect-2-4-ghz-wifi/)

[Imagen: Mantenga el nombre original de los dispositivos que lo necesitan. La configuración de la imagen es para la orientación.]

Mantenga el nombre original de los dispositivos que lo necesitan. La configuración de la imagen es para la orientación.

## Cambiar los nombres en un router TP-Link

1. Guarde una copia privada de la configuración de Wi-Fi existente. Use Ethernet si puede, ya que guardar puede desconectar tu teléfono.
2. Abre la configuración de tu router. Si un sistema de malla suministra el Wi-Fi, utilice sus controles. [\[1\]](https://routeriphub.com/es/howto/access-my-router-settings-page/)
3. Encuentre el menú inalámbrico que coincida con su pantalla utilizando las rutas específicas del modelo de TP-Link. Apaga **Smart Connect** y deja ambas bandas habilitadas. [\[1\]](https://www.tp-link.com/us/support/faq/3085/)
4. Edite el nombre de red o **SSID** para la banda que eligió. Mantenga una fuerte seguridad y contraseñas en ambas bandas. No degrade la seguridad sólo para dividir los nombres.
5. Guardar y reabrir la lista Wi-Fi cerca del router. Únase al nuevo nombre y cargue una página web.

| Interfaz web TP-Link | Dónde buscar |
| --- | --- |
| Una sección Wi-Fi en el menú principal | **Wi-Fi → Red principal** |
| Una pestaña avanzada con controles inalámbricos | **Avanzado → Inalámbrico → Configuración inalámbrica** |
| Un nombre sin campos separados | Comprueba si su modelo o proveedor soporta una división; en algunas pasarelas Xfinity, los controles pueden no estar disponibles. [\[1\]](https://routeriphub.com/es/howto/xfinity-wifi-settings-grayed-out/) |

[Imagen: Mantener el nombre de 2,4 GHz puede evitar la reparación de accesorios compatibles.]

Mantener el nombre de 2,4 GHz puede evitar la reparación de accesorios compatibles.

## Sólo aparece un nombre después de guardar

Primero lea los dos campos SSID de nuevo. Un interruptor Smart Connect desactivado y dos nombres idénticos todavía pueden producir una sola entrada en la lista de tu teléfono. Confirme que ambas radios están habilitadas y que ninguno de los SSID está oculto.

| Lo que ves | Qué comprobar |
| --- | --- |
| Ambos nombres en un portátil, uno en un enchufe | Un enchufe de 2,4 GHz-sólo no lista 5 GHz. |
| El segundo nombre aparece sólo cerca del router | Prueba el mismo teléfono en ambas habitaciones antes de cambiar cualquier otra cosa. |
| El nombre original permanece en un extensor | Comprueba la configuración inalámbrica del extensor por separado. [\[1\]](https://routeriphub.com/es/howto/install-wifi-extender/) |

### ¿Los diferentes nombres Wi-Fi mantienen los dispositivos separados?

Dos nombres todavía pueden conducir a la misma red doméstica. Para los visitantes, utilice una red de invitados con acceso local restringido y comprueba si un dispositivo invitado puede llegar a tu impresora. [\[1\]](https://routeriphub.com/es/howto/guest-wifi-network-setup/)

### ¿Puedo combinar las bandas de nuevo?

Sí, si tu router lo admite. Restaurar la configuración de nombre y seguridad original y volver a activar Smart Connect. Los dispositivos que guardan sólo el nombre temporal pueden necesitar reunirse. Con una red compatible de 6 GHz, restaurar el nombre compartido también puede restaurar la compatibilidad completa descrita en la guía de Apple arriba.

No se reclaman resultados de pruebas de hardware.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes TP-Link and Apple wireless support documentation

Actualizado 30 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [¿Qué banda debería conservar el nombre antiguo?](https://routeriphub.com/es/howto/separate-2-4-ghz-and-5-ghz-wifi/#which-band-should-keep-the-old-name)
- [Cambiar los nombres en un router TP-Link](https://routeriphub.com/es/howto/separate-2-4-ghz-and-5-ghz-wifi/#change-the-names-on-a-tp-link-router)
- [Sólo aparece un nombre después de guardar](https://routeriphub.com/es/howto/separate-2-4-ghz-and-5-ghz-wifi/#only-one-name-appears-after-saving)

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

- [Qué hacer si MLO no funciona en un TP-Link Deco con Wi-Fi 7 →](https://routeriphub.com/es/howto/tp-link-deco-wifi-7-mlo-not-working/)
- [Qué hacer si un solo dispositivo no se conecta al Wi-Fi de Deco →](https://routeriphub.com/es/howto/one-device-wont-connect-deco-wifi/)
- [Cómo configurar TP-Link Deco como punto de acceso →](https://routeriphub.com/es/howto/tp-link-deco-access-point-mode/)
