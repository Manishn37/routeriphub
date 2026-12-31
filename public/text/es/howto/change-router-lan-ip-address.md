# Cómo cambiar la dirección IP de la red LAN del router

Canonical HTML: https://routeriphub.com/es/howto/change-router-lan-ip-address/

Inicio de sesión y acceso 6 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Conectar un ordenador al router por Ethernet, registrar la dirección LAN actual y el rango DHCP, a continuación, elegir una red privada no utilizada que no se superpondrá con el router de aguas arriba. Cambie la IP de la LAN, comprueba el rango DHCP y vuelva a conectarse usando la nueva dirección de pasarela. Espere una breve interrupción.

[Imagen: Comprueba qué router necesita una subred LAN diferente antes de editar sus ajustes.]

Comprueba qué router necesita una subred LAN diferente antes de editar sus ajustes.

## ¿Necesita cambiar la dirección del router?

Si una impresora sigue moviéndose a una IP diferente, reserve la dirección de la impresora en el router. Si desea que los sitios web vean una dirección pública diferente, cambiar su IP LAN no lo hará. Si la dirección cambió inesperadamente en lugar de como parte de su plan, compare primero la puerta de enlace y las lecturas WAN. Una razón común para cambiar la LAN es un conflicto entre dos routers. [\[1\]](https://routeriphub.com/es/howto/router-ip-address-keeps-changing/)

Por ejemplo, supongamos que una pasarela de proveedores utiliza [192.168.1.1](https://routeriphub.com/es/ip/192-168-1-1/) y el router separado conectado a ella también utiliza esa red en su lado de casa. Si ambas unidades necesitan permanecer en modo router, puede darle al segundo router una gama LAN diferente.

Si sólo desea que la segunda caja extienda Wi-Fi, seleccione la guía de configuración del punto de acceso primero. Esa configuración generalmente deja al router principal a cargo de la dirección. [\[1\]](https://routeriphub.com/es/howto/two-routers-access-point-mode/)

## Planifique el cambio antes de hacer clic en Guardar

Haga el cambio desde casa usando un dispositivo que controle. Pausa llamadas y descargas. Guarde una copia de seguridad de configuración si tu router lo soporta, luego registre la configuración actual en algún lugar donde pueda leer sin acceso a Internet.

| Grabe esto | ¿Por qué importa? |
| --- | --- |
| Máscara IP y subred de Router LAN | Necesitará ambos para reconocer la red actual. |
| Dirección WAN y red de aguas arriba | Elija un rango de LAN que no se superponga con ellos. |
| Reglas de reenvío locales existentes y direcciones de dispositivo guardadas | Registra las dependencias para que puedas revisarlas después del cambio. |
| DHCP pool y reservas de direcciones | Los clientes necesitarán direcciones que se ajusten a la nueva gama. |
| Impresoras, cámaras, puntos de acceso y servidores con IPs fijos | Los dispositivos asignados manualmente pueden permanecer en la antigua red. |

### Ejemplo para dos routers caseros

Este ejemplo asume una máscara de subred de `255.255.255.0` en ambas redes. La pasarela del proveedor mantiene sus configuraciones originales. Primero confirme que el rango propuesto no está utilizado, incluyendo cualquier red VPN que necesite alcanzar.

| Ajuste | Antes | Después |
| --- | --- | --- |
| Portal del proveedor | `192.168.1.1` | `192.168.1.1` |
| IP LAN del segundo router | `192.168.1.1` | `192.168.20.1` |
| Grupo DHCP del segundo router | `192.168.1.100–199` | `192.168.20.100–199` |

Cambiar el segundo router a `192.168.1.2` le daría un número final diferente, pero dejar los dos rangos de direcciones superpuestas con esta máscara. Una red local diferente resuelve esa superposición en particular.

[Imagen: Anote la dirección y la máscara antes de hacer un cambio planeado.]

Anote la dirección y la máscara antes de hacer un cambio planeado.

## Cambiar la dirección LAN y volver a conectar

1. Conecta el ordenador en un puerto LAN en el router que tiene la intención de cambiar. Apague el Wi-Fi del ordenador temporalmente. Abre la configuración del router y confirme el modelo antes de editar cualquier cosa. [\[1\]](https://routeriphub.com/es/howto/access-my-router-settings-page/)
2. En routers compatibles con TP-Link, abre **Advanced → Network → LAN**. Las interfaces más antiguas pueden mostrar Network → LAND. En [ASUS](https://www.asus.com/us/support/faq/1011245/), vaya a LAN → IP LAN. [\[1\]](https://www.tp-link.com/us/support/faq/67/)
3. Introduzca la dirección prevista en el campo IP de la LAN. Deje la configuración de Internet o WAN en paz. Comprueba la máscara de subred y cualquier cambio DHCP propuesto.
4. Siga las indicaciones del modelo para guardar o aplicar. Algunos routers ajustan el grupo DHCP automáticamente. Otros necesitan una edición separada. Si la interfaz rechaza el nuevo rango, detenga y comprueba las instrucciones del modelo antes de continuar.
5. Espere a que el router termine de aplicar el cambio. Si el equipo normalmente obtiene su dirección automáticamente y todavía tiene el antiguo concesión DHCP, desenchufe y vuelva a conectar su cable Ethernet. Comprueba la puerta de enlace predeterminada actual de nuevo. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/)
6. Abre la nueva dirección y confirme el modelo de router esperado antes de iniciar sesión. Verifica la nueva dirección LAN y el grupo DHCP, luego pruebe un sitio web desde un segundo dispositivo y una dependencia local como una impresora o un NAS. Restaurar Wi-Fi en el ordenador.

[Imagen: Comprueba la puerta de enlace predeterminada real después de reconectar, a continuación, probar un dispositivo local.]

Comprueba la puerta de enlace predeterminada real después de reconectar, a continuación, probar un dispositivo local.

## La vieja página desapareció. ¿Qué debo ver ahora?

| Resultado | Siguiente comprobación |
| --- | --- |
| El ordenador muestra la nueva puerta de enlace | Abre ese número exacto en una pestaña nueva y reemplaza tu antiguo marcador. |
| La computadora todavía muestra la puerta de entrada antigua | Comprueba el adaptador activo, dirección automática y a qué router llega el cable. |
| No hay puerta de entrada | Espere a que se inicie, vuelva a conectarse y comprueba si otro dispositivo recibe una dirección. Si no lo hace, utilice las instrucciones de recuperación local del fabricante. |
| Internet funciona pero la impresora no está | Actualizar la IP o la reserva fija de la impresora y comprobar la dirección de la impresora guardada del ordenador. |

### ¿Qué más debo actualizar?

La guía Archer AX10 y AX1500 de TP-Link advierte que las reservas existentes y los ajustes de reenvío pueden necesitar reconfiguración cuando la subred cambia. Revise sólo las reglas existentes que todavía necesita, URL locales guardadas y cualquier configuración que se refiera a direcciones de dispositivos antiguos. No active el acceso a Internet a dispositivos locales. Pruebe un dispositivo afectado a la vez. Si necesita deshacer el cambio y todavía puede iniciar sesión en la nueva dirección, restaurar la dirección LAN grabada y el rango DHCP juntos. Reconecta tu ordenador y abre la dirección original. Recuerde que esto también trae de vuelta cualquier superposición que usted comenzó con. [\[1\]](https://www.tp-link.com/us/user-guides/archer-ax10%26ax1500_v1/chapter-12-customize-your-network-settings)

*Guía editorial de RouterIPHub basada en la documentación del fabricante; los rangos de direcciones anteriores son un ejemplo trabajado, no una prueba de dispositivo.*

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes TP-Link and ASUS router documentation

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

- [¿Necesita cambiar la dirección del router?](https://routeriphub.com/es/howto/change-router-lan-ip-address/#do-you-need-to-change-the-routers-address)
- [Planifique el cambio antes de hacer clic en Guardar](https://routeriphub.com/es/howto/change-router-lan-ip-address/#plan-the-change-before-you-click-save)
- [Cambiar la dirección LAN y volver a conectar](https://routeriphub.com/es/howto/change-router-lan-ip-address/#change-the-lan-address-and-reconnect)
- [La vieja página desapareció. ¿Qué debo ver ahora?](https://routeriphub.com/es/howto/change-router-lan-ip-address/#the-old-page-disappeared-what-should-i-see-now)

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

- [Cómo acceder a la configuración de un router de fibra Huawei →](https://routeriphub.com/es/howto/access-huawei-fiber-router-settings/)
- [Qué hacer si no funciona el código de acceso del dispositivo de AT&T →](https://routeriphub.com/es/howto/att-device-access-code-not-working/)
- [Qué hacer si 192.168.1.1 rechaza la contraseña de administrador →](https://routeriphub.com/es/howto/192-168-1-1-admin-password-incorrect/)
