# Cómo acceder a la configuración de un router de fibra Huawei

Canonical HTML: https://routeriphub.com/es/howto/access-huawei-fiber-router-settings/

Inicio de sesión y acceso 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Consulte la dirección WEB en la etiqueta de la unidad de fibra de Huawei o en la guía de configuración de su proveedor de Internet. Algunos terminales de red óptica de Huawei utilizan [192.168.100.1](https://routeriphub.com/es/ip/192-168-100-1/). Conéctese al Wi-Fi de la unidad o a un puerto LAN accesible al cliente, abre la dirección documentada y utilice el acceso suministrado para tu dispositivo.

[Imagen: Utilice la dirección web y el acceso al cliente documentados para su ONT instalado.]

Utilice la dirección web y el acceso al cliente documentados para su ONT instalado.

## ¿A qué caja deberías registrarte?

Siga el cable de fibra con sus ojos y déjelo conectado. La caja donde termina es el terminal de red óptica, a menudo llamado ONT. Algunos ONTs Huawei también proporcionan Wi-Fi. En otras casas, un cable Ethernet conduce desde la ONT a un router Wi-Fi separado.

| Lo que quieres hacer | Dispositivo para comprobar primero |
| --- | --- |
| Cambiar la transmisión de la red por la unidad Huawei | Huawei ONT o la aplicación de gestión del proveedor |
| Cambiar el nombre Wi-Fi utilizado por un sistema de malla separado | Controles propios del sistema de malla |
| Comprobar una luz de advertencia de fibra u estado óptico | La ONT y las instrucciones de servicio de su proveedor |

Si tu teléfono muestra [192.168.1.1](https://routeriphub.com/es/ip/192-168-1-1/) como su puerta de enlace, podría ser el router separado. Compare su modelo con la etiqueta Huawei antes de escribir una contraseña.

[Imagen: Identificar qué unidad maneja Wi-Fi sin desconectar el conector de fibra.]

Identificar qué unidad maneja Wi-Fi sin desconectar el conector de fibra.

## Abre la página web de Huawei ONT

1. Lea el número de modelo y la etiqueta de hardware. Busque una dirección web, nombre de usuario y contraseña de inicio de sesión. Algunos proveedores los emiten por separado.
2. Únete a la red Wi-Fi actual de la unidad Huawei o conecta un ordenador a un puerto LAN accesible al cliente. Deja cualquier cable para el servicio de televisión o teléfono en su lugar.
3. Escriba la dirección web documentada del proveedor en el navegador. Si tu ordenador tiene múltiples conexiones activas, confirme cuál es el que está utilizando. EG8145V5-V2 de Huawei inicio rápido describe una configuración cableada con el ordenador en la misma subred que la ONT. Utilice la guía exacta del proveedor para una dirección manual temporal si es necesario y restaurar la configuración original del ordenador después. [\[1\]](https://www.terrakom.hr/api/v3/public/documents/13/huawei_echolife_eg8145v5.pdf#page=13)
4. Comprueba la página en contra de las instrucciones del proveedor. Detenga si llega a un sitio desconocido o no puede verificar una advertencia de seguridad del navegador.
5. Ingrese su acceso al cliente. Busque el estado o **WLAN**, dependiendo de lo que necesite y de la configuración que el proveedor ponga a disposición.

### ¿Qué contraseña en la etiqueta debo usar?

| Etiqueta | Finalidad |
| --- | --- |
| SSID | Nombre de la red Wi-Fi |
| Clave de WLAN o contraseña Wi-Fi | Conecta un teléfono o computadora a esa red |
| Contraseña WEB o Contraseña de acceso | Inicia sesión en la página de gestión local cuando el proveedor lo permite |

Si el formulario dice que el inicio de sesión falló, comprueba si el instalador ha establecido una nueva contraseña. Evite probar credenciales copiadas de la guía de configuración de un proveedor diferente.

## Ejemplo de Huawei EG8145V5

La guía de Cheetah para su instalación EG8145V5 lista `192.168.100.1` primero y `192.168.18.1` como alternativa. Utilice esas direcciones sólo cuando coincidan con las instrucciones de su proveedor. El mismo modelo Huawei puede llegar con diferentes configuraciones de otro ISP. [\[1\]](https://support.cheetah.com.ph/hc/en-us/articles/12789467591577-How-to-change-WiFi-Settings-Huawei-EG8145V5)

En la interfaz documentada de ese proveedor, abre **Advanced → WLAN**. Elija **2.4G Basic Network** o **5G Basic Network**. El campo SSID Name controla el nombre de la red. **WPA PreSharedKey** mantiene la contraseña Wi-Fi. Aquí, 5G significa la banda Wi-Fi de 5 GHz.

Cheetah documenta un bloqueo de un minuto después de tres registros consecutivos fallidos en este modelo. Si ve un bloqueo, espere el intervalo mostrado en lugar de adivinar más. Si el navegador se desconecta, vuelva a reunirse con los nuevos detalles de Wi-Fi y confirme la configuración guardada. [\[1\]](https://routeriphub.com/es/howto/change-wifi-password/)

[Imagen: Las etiquetas WLAN se muestran para orientación; la disponibilidad depende del proveedor y el modelo.]

Las etiquetas WLAN se muestran para orientación; la disponibilidad depende del proveedor y el modelo.

## Cuando la página se ve diferente

| Resultado | Qué comprobar |
| --- | --- |
| Aparece la página de otro router | Comprueba qué unidad suministra Wi-Fi y encuentre su puerta de entrada actual. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/) |
| La página de Huawei se abre sin menú WLAN | Confirme si esta unidad proporciona Wi-Fi y qué ajustes pone a disposición su proveedor. |
| La página se multiplica a través de su propio router | Pregunte al proveedor qué método de gestión local admite para este modo ONT y operativo. |

### ¿Debo cambiar al modo puente para obtener los controles que faltan?

Los modos de conmutación pueden mover las responsabilidades de enrutamiento a otro dispositivo e interrumpir el servicio. Si su único objetivo es un cambio de Wi-Fi, primero confirme qué caja transmite la red. Póngase en contacto con el proveedor si el acceso al cliente está restringido. No intenta obtener credenciales de nivel de servicio o restablecer una ONT de fábrica para que el menú aparezca; Huawei advierte que un restablecimiento puede dejar a la ONT incapaz de acceder a Internet.

*Por RouterIPHub · Propietario del sitio Vikas Behl. Esta guía utiliza el manual de inicio rápido EG8145V5-V2 de Huawei y la guía de configuración Cheetah EG8145 V5. No se reclaman resultados de pruebas de hardware.*

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes Huawei quick-start and Cheetah ISP setup documentation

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

- [¿A qué caja deberías registrarte?](https://routeriphub.com/es/howto/access-huawei-fiber-router-settings/#which-box-should-you-sign-in-to)
- [Abre la página web de Huawei ONT](https://routeriphub.com/es/howto/access-huawei-fiber-router-settings/#open-the-huawei-ont-web-page)
- [Ejemplo de Huawei EG8145V5](https://routeriphub.com/es/howto/access-huawei-fiber-router-settings/#example-for-a-huawei-eg8145v5)
- [Cuando la página se ve diferente](https://routeriphub.com/es/howto/access-huawei-fiber-router-settings/#when-the-page-looks-different)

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

- [Qué hacer si no funciona el código de acceso del dispositivo de AT&T →](https://routeriphub.com/es/howto/att-device-access-code-not-working/)
- [Qué hacer si 192.168.1.1 rechaza la contraseña de administrador →](https://routeriphub.com/es/howto/192-168-1-1-admin-password-incorrect/)
- [Cómo configurar el Wi-Fi desde 192.168.1.1 →](https://routeriphub.com/es/howto/wireless-settings-192-168-1-1/)
