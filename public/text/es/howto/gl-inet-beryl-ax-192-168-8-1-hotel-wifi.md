# Cómo conectar un GL.iNet Beryl AX al Wi-Fi del hotel desde 192.168.8.1

Canonical HTML: https://routeriphub.com/es/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/

Wi-Fi y redes mesh 4 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: La página de administración local de Beryl y el inicio de sesión Wi-Fi del hotel son dos páginas diferentes.]

La página de administración local de Beryl y el inicio de sesión Wi-Fi del hotel son dos páginas diferentes.

Respuesta rápida: Únete a la propia Wi-Fi de Beryl AX e introduce [192.168.8.1](https://routeriphub.com/es/ip/192-168-8-1/) en la barra de direcciones del navegador. La página de administración del router no necesita Internet. Si no se abre, comprueba la puerta de enlace en esa conexión o conectarse al puerto LAN. Si la página de administración se abre, pero los sitios web no, solucionar problemas de inicio de sesión del hotel por separado.

| Lo que ves | Qué comprobar a continuación |
| --- | --- |
| Su teléfono muestra el nombre de la red del hotel | Cambia a la principal Wi-Fi de Beryl. Confirma el nombre de nuevo antes de abrir la página de administración. |
| Estás en el Wi-Fi de Beryl, pero la página no se cargará | Comprueba la puerta de enlace para esa conexión. Pruebe el puerto LAN de Beryl si el Wi-Fi todavía no funciona. |
| La página de administración se abre, pero los sitios web no | Chequea Internet → Repetidor y completa el inicio de sesión del hotel. |
| Beryl informa de un conflicto de subredes LAN/WAN | Resolver la superposición y confirmar la nueva dirección de administración local antes de volver a intentar el inicio de sesión del hotel. |

## 1. Entrar en el AX Beryl sin Internet del hotel

Comience con el nombre Wi-Fi. Su teléfono puede volver a conectarse a la red del hotel mientras que el Beryl no tiene Internet. Si advierte que la conexión Beryl no tiene internet, mantenerse conectado el tiempo suficiente para probar la página de administración local.

1. Únete a la conexión Wi-Fi principal de tu **Beryl AX (GL-MT3000)**. Usa el nombre y contraseña de Wi-Fi que hayas configurado, o comprueba la etiqueta del router si nunca las cambiaste.
2. En el iPhone, vaya a Configuración → Wi-Fi, toque i junto a la red Beryl y busque **Router**. En Windows, ejecute `ipconfig` y lea el Portal predeterminado bajo el adaptador conectado al Beryl. En el modo normal del router de Beryl, intenta esa dirección IPv4 si previamente ha cambiado el valor predeterminado. Encuentre su IP de router. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/)
3. Si el Wi-Fi todavía te deja adivinar, conecta un portátil al puerto **LAN** de Beryl y apaga brevemente el Wi-Fi en el portátil. Busca la puerta IPv4 bajo el adaptador Ethernet e introdúcela en el navegador. Si Ethernet no muestra ninguna puerta de enlace, confirme que el cable está en el puerto con la etiqueta LAN y que el portátil informa de una conexión Ethernet antes de probar otra dirección.

[Imagen: Para una comprobación directa, utilice el puerto LAN etiquetado en su propio router. Ejemplo de foto generada.]

Para una comprobación directa, utilice el puerto LAN etiquetado en su propio router. Ejemplo de foto generada.

Busque la pantalla de administración de GL.iNet antes de introducir la contraseña de administrador. Si aparece un inicio de sesión en un hotel, una página de administración desconocida o una advertencia de seguridad del navegador, no introduzca la contraseña del router.

Si previamente cambiaste el modo Beryl a Punto de Acceso o WDS, el campo de gateway puede apuntar al router ascendente, no al Beryl. En una red que administras, busca la dirección asignada del Beryl en la lista de dispositivos del router ascendente. En un hotel, pídale ayuda al personal o comprueba la manera documentada de volver al modo Router en su propio dispositivo. No intenta iniciar sesión en el router del hotel.

## 2. La página de administración funciona: ahora conectar al hotel Wi-Fi

Si el hotel permite routers de viaje, abre Internet → Repetidor, elija Conectar y seleccione el nombre de la red que el hotel le dio. Mantenga tu teléfono o portátil en el Wi-Fi de Beryl mientras completa el inicio de sesión del hotel. Una vez que el portal acepte el código o términos, abre un sitio web regular desde esa misma conexión para comprobar que tiene Internet.

Si Repetidor dice que está conectado pero los sitios web no se cargan, el Beryl puede haberse unido a la Wi-Fi del hotel sin completar el inicio de sesión del hotel. Si el router ofrece el modo de conexión para Hotspots públicos, GL.iNet documenta esta opción en el firmware 4.6 y posteriores. GL.iNet dice que este modo cambia DNS a automático y pausa algunos servicios, así que comprueba que cualquier VPN o DNS personalizado en el que confíe ha vuelto antes de utilizar la conexión para trabajos sensibles. Si el portal todavía no aparece, pregunte en recepción cómo autorizar un router de viajes. Guía de puntos calientes de GL.iNet hotel. [\[1\]](https://docs.gl-inet.com/router/en/4/faq/connect_to_a_hotspot_with_captive_portal/)

## 3. Si falla después de que Beryl se une a la red hotelera

Reconecte directamente a través de LAN, con el Wi-Fi del portátil apagado. Si eso devuelve el panel de administración, desconecta la red del hotel bajo Repetidor, a continuación, reabra la misma dirección verificada mientras el Beryl está desconectado. Si el panel todavía se abre, usted ha confirmado que la conexión local funciona sin el hotel. Si el panel todavía no se puede alcanzar a través de LAN, mantenga su configuración intacta y utilice el soporte de GL.iNet antes de intentar un reinicio.

Si Beryl reporta un conflicto de subred LAN/WAN, la red hotelera y la red local de Beryl se solapan. Use **Change LAN Subnet** en su propio Beryl y elija un rango que no se solape con la red de aguas arriba. Por ejemplo, si el hotel utiliza `192.168.8.0/24` y no también utiliza `192.168.10.0/24`, `192.168.10.1` es una posible nueva dirección Beryl. Simplemente cambiar el último número de .1 a `.2` se mantiene en la misma red 24 y no resolverá la superposición.

Después de aplicar el cambio, vuelva a conectarse al Beryl y confirme **Router** o Portal por defecto muestra la nueva dirección. Abre y confirme la GL.iNet carga la pantalla antes de volver a probar el repetidor. Un antiguo marcador no se actualizará. Instrucciones de conflicto de la subred de GL.iNet. [\[1\]](https://docs.gl-inet.com/router/en/4/faq/how_to_resolve_a_subnet_conflict/)

## FAQs

### ¿Qué contraseña uso en 192.168.8.1?

Utilice la contraseña de administrador que creó para su Beryl AX. La contraseña Wi-Fi lleva tu dispositivo a la red de Beryl. El código del hotel o los detalles de la habitación pertenecen sólo en la página de inicio de sesión verificada del hotel. Durante la primera configuración, el Beryl le pide que cree una contraseña de administrador.

### ¿Debo restablecer el Beryl si el registro de entrada del hotel no aparece?

Mantenga su configuración por ahora. Si puede abrir la página de administración de Beryl, comprueba el estado de Repetidor y pregunte al hotel qué requiere tu red. Un restablecimiento borra la configuración guardada y no se fijará un código caducado o una restricción de hotel en routers de viaje.

[Imagen: FAQs]

FAQs

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes GL.iNet hotspot and subnet conflict documentation

Actualizado 17 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [1. Entrar en el AX Beryl sin Internet del hotel](https://routeriphub.com/es/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/#1-get-into-the-beryl-ax-without-hotel-internet)
- [2. La página de administración funciona: ahora conectar al hotel Wi-Fi](https://routeriphub.com/es/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/#2-the-admin-page-works-now-connect-to-hotel-wi-fi)
- [3. Si falla después de que Beryl se une a la red hotelera](https://routeriphub.com/es/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/#3-if-it-only-fails-after-the-beryl-joins-the-hotel-network)
- [FAQs](https://routeriphub.com/es/howto/gl-inet-beryl-ax-192-168-8-1-hotel-wifi/#faqs)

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

- [TP-Link Deco Red Light →](https://routeriphub.com/es/howto/tp-link-deco-red-light/)
- [Smart Plug 2.4 GHz Wi-Fi →](https://routeriphub.com/es/howto/smart-plug-wont-connect-2-4-ghz-wifi/)
- [Windows Wi-Fi: No Internet →](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/)
