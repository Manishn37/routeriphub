# Cómo actualizar el firmware del GL.iNet Beryl AX

Canonical HTML: https://routeriphub.com/es/howto/update-gl-inet-beryl-ax-firmware/

Router Security 6 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Cómo actualizar el firmware del GL.iNet Beryl AX]

Conéctese a su Beryl AX, abre [192.168.8.1](https://routeriphub.com/es/ip/192-168-8-1/) e vaya al sistema → Actualizar. Comprueba que el modelo es **GL-MT3000**, luego instale el firmware estable más reciente. Mantenga el router conectado a través del reinicio. Una vez que vuelva, comprueba la versión instalada y pruebe la conexión que usará en su viaje.

Su portátil puede volver al hotel Wi-Fi cuando el AX Beryl se reinicia. Un sitio web puede cargar incluso mientras el router de viajes todavía está desconectado. Comprueba el nombre de la red antes de iniciar sesión de nuevo.

## Antes de empezar, comprueba la etiqueta y la fuente de alimentación

Busca **GL-MT3000** en el AX de Beryl. El código **GL-MT1300** similar pertenece al original de Beryl. Si el código en la parte inferior de tu router difiere, para aquí y busca el modelo correspondiente en la guía de router GL.iNet. [\[1\]](https://routeriphub.com/brands/gl-inet/)

[Imagen: Deje el cable de alimentación USB-C conectado hasta que el router termine de reiniciarse.]

Deje el cable de alimentación USB-C conectado hasta que el router termine de reiniciarse.

Utilice el adaptador de alimentación suministrado si lo tiene. GL.iNet especifica 5 V, 3 A sobre USB-C para el AX Beryl. Si el router se ejecuta desde un portátil que está a punto de empacar, moverlo a una fuente de alimentación fiable antes de empezar. [\[1\]](https://www.gl-inet.com/en-us/products/gl-mt3000/)

| Su situación | La mejor manera de actualizar |
| --- | --- |
| Los sitios web se cargan cuando se conecta a través del AX Beryl. | Utilice Actualización en línea. El router descarga su propio archivo. |
| Puede abrir la página de administración, pero el inicio de sesión del hotel sigue caducando. | Descargue el archivo GL-MT3000 oficial a través de una conexión confiable. Reúnase al AX Beryl y utilice Actualización Local. |
| No puede abrir la página de administración. | Primero, arregle el acceso local. Ambos métodos necesitan una conexión local de trabajo. |

Si cambia la dirección LAN, utilice la puerta de enlace actual que se muestra en tu dispositivo mientras está conectado al AX Beryl. Si la página de inicio de sesión del hotel se abre en su lugar, siga las comprobaciones de acceso Wi-Fi del hotel Beryl AX. [\[1\]](https://routeriphub.com/es/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/)

### Cuándo guardar sus ajustes

Si ha pasado tiempo configurando una VPN o red personalizada, haga una copia de seguridad antes de una actualización de rutina. Las instrucciones de copia de seguridad de GL.iNet le llevan a través de System → Advanced Settings → Ir a LuCI, a continuación, System → Backup / Flash Firmware → Generar archivo. Mantenga el archivo privado y úselo sólo con la versión de firmware que lo creó. [\[1\]](https://docs.gl-inet.com/router/en/4/tutorials/how_to_upgrade_downgrade_router/)

Si sospecha que hay acceso no autorizado, haga una pausa antes de actualizar. La guía de recuperación de GL.iNet cubre la preservación de pruebas y la reinstalación con Mantener Configuración fuera. Restaurar una copia de seguridad sospechosa podría traer cambios no deseados de nuevo. [\[1\]](https://www.gl-inet.com/en-us/blogs/blog/glinet-security-notice-2026-11-20)

## Cómo actualizar a través del panel de administración de Beryl AX

1. Únete al Wi-Fi de Beryl AX o conecta un ordenador a su puerto **LAN**. Inicia sesión con la contraseña de administrador del router.
2. Open **System → Upgrade → Online Upgrade**. Anote la versión de firmware instalada para que pueda compararla después del reinicio.
3. Revisa la versión ofrecida. Deja Aceptar Previsualización Planear para una actualización de rutina. Si ves una opción de Mantener Configuración, déjala encendida para una actualización normal a menos que las instrucciones de la versión digan lo contrario.
4. Inicie la actualización. La página de administración puede dejar de responder y la red Wi-Fi puede desaparecer. Deje la energía conectada mientras el router instala el firmware y se reinicia.
5. Reúnete al AX Beryl y vuelve a Actualizar en línea. La versión instalada debe coincidir con la versión que hayas seleccionado.

## ¿Qué archivo GL-MT3000 debería descargar?

Para una actualización manual, abre las descargas de firmware de Beryl AX y seleccione **Stable**. Una sola versión puede tener dos botones de descarga. La elección depende de cómo planea instalarlo. [\[1\]](https://dl.gl-inet.com/?model=mt3000)

[Imagen: Elija la versión GL-MT3000 Stable marcada como actualización común cuando se utiliza actualización local.]

Elija la versión GL-MT3000 Stable marcada como actualización común cuando se utiliza actualización local.

| Descargar etiqueta | Cuándo usarlo |
| --- | --- |
| Descargar para actualización común | Elija este archivo para Actualizar Local en el panel de administración de trabajo. |
| Descargar para U-Boot | Reserve este archivo para un procedimiento de recuperación separado. |
| Actualización común y U-Boot | Algunas versiones anteriores utilizan un archivo para ambos métodos. Confirme que la etiqueta incluye la actualización común. |

Guarde el archivo en tu computadora. Vuelva a conectarse al Beryl AX, abre **System → Upgrade → Local Upgrade** y seleccione el archivo. Comprueba la versión, revise la opción **Keep Settings** y pulse **Install**. Si el panel rechaza el archivo, comprueba el modelo y el tipo de descarga antes de volver a intentarlo.

## La actualización ha terminado. ¿Por qué el hotel está sin conexión Wi-Fi?

Abre la página de **Internet** del router y comprueba el repetidor. Su portátil puede haber vuelto a reunirse con el AX Beryl mientras el router todavía está esperando que el hotel le asigne una dirección. Pruebe cada conexión por separado.

| Lo que ves | Qué comprobar |
| --- | --- |
| Puede llegar a la página de administración, pero Repetidor está desconectado. | Seleccione la red del hotel de nuevo. Complete el inicio de sesión del hotel si se le solicita. |
| Los sitios web se cargan, pero un recurso de trabajo no se abrirá. | Comprueba el estado del cliente VPN y confirme que el perfil esperado está conectado antes de trabajar. |
| Falta un plug-in que instaló. | Una vez que el router tenga acceso a Internet, abre Aplicaciones → Plug-ins para activar la reinstalación de paquetes soportados. |

Las notas de la versión 4.11.5 de GL.iNet describen una solución para reconectarse a la misma red Wi-Fi y obtener una dirección IP. El hotel todavía puede requerir un nuevo inicio de sesión. [\[1\]](https://dl.gl-inet.com/release/router/release/mt3000/4.11.5)

## Preguntas frecuentes

### ¿Por qué la actualización en línea dice “Descargue falló”?

Primero, asegúrate de que un dispositivo conectado a través del AX de Beryl puede abrir un sitio web. Si eso funciona, abre el Sistema → Zona horaria, sincronice el reloj del router con tu navegador e inténtelo de nuevo. Si la descarga todavía falla, utilice el método manual arriba.

### ¿Puedo actualizar mi AX Beryl sin acceso a internet?

Sí, si ya tiene el archivo de firmware correcto en tu computadora. Actualización local lo transfiere a través de tu conexión al AX Beryl. Mantenga esa conexión activa durante la carga. Necesitará acceso a Internet más tarde para comprobar los servicios en línea y reinstalar paquetes adicionales.

### ¿Necesito restablecer el AX de Beryl después de una actualización?

Una actualización de rutina suele terminar con un reinicio automático. Una vez que pueda iniciar sesión, comprueba la versión instalada, el acceso a Internet y cualquier VPN en la que confíe. Si esos cheques pasan, no hay razón para borrar su configuración sólo porque el firmware cambió.

*Comprobado contra los listados de firmware de GL.iNet y la documentación de soporte el 23 de diciembre de 2026. No se probó ningún router físico.*

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes GL.iNet Beryl AX firmware listings and support documentation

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

- [Antes de empezar, comprueba la etiqueta y la fuente de alimentación](https://routeriphub.com/es/howto/update-gl-inet-beryl-ax-firmware/#before-you-start-check-the-label-and-the-power-supply)
- [Cómo actualizar a través del panel de administración de Beryl AX](https://routeriphub.com/es/howto/update-gl-inet-beryl-ax-firmware/#how-to-update-through-the-beryl-ax-admin-panel)
- [¿Qué archivo GL-MT3000 debería descargar?](https://routeriphub.com/es/howto/update-gl-inet-beryl-ax-firmware/#which-gl-mt3000-file-should-you-download)
- [La actualización ha terminado. ¿Por qué el hotel está sin conexión Wi-Fi?](https://routeriphub.com/es/howto/update-gl-inet-beryl-ax-firmware/#the-update-finished-why-is-the-hotel-wi-fi-still-offline)
- [Preguntas frecuentes](https://routeriphub.com/es/howto/update-gl-inet-beryl-ax-firmware/#frequently-asked-questions)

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
- [GL.iNet Router Security Update →](https://routeriphub.com/es/howto/gl-inet-router-security-update-cve-2026-156901/)
- [Update Nighthawk Firmware →](https://routeriphub.com/es/howto/update-netgear-nighthawk-firmware/)
