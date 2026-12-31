# Cómo resolver un conflicto de direcciones IP en tu red doméstica

Canonical HTML: https://routeriphub.com/es/howto/fix-ip-address-conflict/

Solución de problemas 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Si dos dispositivos reclaman la misma dirección IP local, primero comprueba si tiene una dirección introducida manualmente. Si ese dispositivo no necesita una IP fija, devuélvela a dirección automática para que pueda solicitar una concesión DHCP de tu router. Comprueba ambos dispositivos mientras están conectados para confirmar que el conflicto se ha resuelto.

[Imagen: Dos dispositivos pueden entrar en conflicto cuando ambos reclaman una dirección IPv4 en la misma red.]

Dos dispositivos pueden entrar en conflicto cuando ambos reclaman una dirección IPv4 en la misma red.

## ¿Por qué sucede cuando la impresora sale del modo de suspensión?

Una impresora configurada manualmente a `192.168.1.40` puede funcionar durante meses. Mientras que está apagado, tu router puede ofrecer esa misma dirección a un portátil. El problema comienza cuando la impresora vuelve y ambos dispositivos tratan de utilizarlo.

Comprueba el informe de red de la impresora, así como la lista DHCP del router. Un dispositivo con una IP manual puede nunca haber solicitado una concesión DHCP, por lo que podrías pasarlo por alto mirando la tabla de concesión DHCP solo.

| Dispositivo en este ejemplo | Antes | Después de mover la impresora a DHCP |
| --- | --- | --- |
| Computadora portátil | `192.168.1.40` automático | `192.168.1.40` |
| Impresora | `192.168.1.40` manual | `192.168.1.53` |
| router | [192.168.1.1](https://routeriphub.com/es/ip/192-168-1-1/) | Sin modificar |

La nueva dirección de la impresora es un ejemplo. Deja que tu router elija una libre. Si el software todavía apunta al número antiguo, actualiza la conexión de la impresora después de que el conflicto se resuelve. [\[1\]](https://routeriphub.com/es/howto/hp-printer-offline-after-router-change/)

[Imagen: Lea la propia asignación IP de la impresora, así como la lista de clientes del router.]

Lea la propia asignación IP de la impresora, así como la lista de clientes del router.

## Comprueba si realmente tiene un duplicado

| ¿Qué coincide con | ¿Es un conflicto? |
| --- | --- |
| Dos dispositivos activos en la misma LAN de inicio reportan la misma dirección IPv4 | Sí, si lo están usando al mismo tiempo. |
| Ambos dispositivos muestran la misma puerta de enlace predeterminada | Eso se espera en una red típica de casa. |
| Una búsqueda pública de IP muestra el mismo resultado en dos teléfonos | Pueden compartir la misma conexión a Internet. |
| Dos contratos históricos muestran la misma dirección en fechas diferentes | El router puede reutilizar una dirección después de que finalice una concesión DHCP. |

## Solicitar una nueva dirección

Grabe cualquier configuración personalizada de IP, subred, pasarela y DNS antes de editarlos. Si un administrador de trabajo gestiona el dispositivo, pregúnteles antes de reemplazar una configuración manual.

1. Comience con el dispositivo que puede cambiar de forma segura. En una impresora, busque en **Network → IPv4** para Automático o **DHCP**.
2. En un ordenador, utilice los pasos siguientes. Si la conexión ya utiliza DHCP, déjela activada.
3. Reconecta el dispositivo afectado. Abre de nuevo los detalles de la red y compara la dirección IPv4 con la dirección del otro dispositivo.
4. Repita la tarea que falló mientras ambos están activos. Para el ejemplo de impresora, abre un nuevo sitio web en el portátil mientras envía una página de prueba.

| Computadora | Qué abrir |
| --- | --- |
| Ventanas 11 | Configuración → Red e Internet → Wi-Fi → Administrar redes conocidas. Seleccione tu red, luego asignación IP → Editar → Automático (DHCP) → Guardar. Para un cable, seleccione la red Ethernet activa en su lugar. |
| Mac | Configuración del sistema → Red → conexión activa → Detalles → TCP/IP. Si la dirección se ha configurado manualmente y debe ser automática, establezca Configurar IPv4 a Usar DHCP. Si ya utiliza DHCP, haga clic en Renovar DHCP Lease en su lugar. Haga clic en Aceptar. |

La renovación de una concesión DHCP puede devolver la misma dirección IP. Comprueba la dirección real en ambos dispositivos en lugar de suponer que una renovación ha solucionado el conflicto.

[Imagen: Cuando sea apropiado para un Mac no administrado, reemplace una IP manual innecesaria con Usar DHCP.]

Cuando sea apropiado para un Mac no administrado, reemplace una IP manual innecesaria con Usar DHCP.

### ¿Por qué el conflicto sigue regresando?

Comprueba si hay un segundo router que reparta direcciones en la misma LAN, especialmente después de instalar un router de repuesto. Si sólo se trata de ampliar la cobertura, revise la configuración de los puntos de acceso. No deshabilitar DHCP en las únicas direcciones de emisión del router. [\[1\]](https://routeriphub.com/es/howto/two-routers-access-point-mode/)

Para una impresora que necesita una IP predecible, reserve su dirección de trabajo en el router principal y deje la impresora en automático. Verifica que la reserva utiliza la conexión de red activa de la impresora. [\[1\]](https://routeriphub.com/es/howto/reserve-ip-address-on-router/)

## Fuentes

Configuración de asignación de Microsoft IP · Configuración de Apple TCP/IP · Renovación de concesión DHCP de Apple DHCP · Ayuda de conflicto de Apple IP · Reservas de Google DHCP • Recomendaciones de servidor de Apple DH CP [\[1\]](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/essential-network-settings-and-tasks-in-windows) [\[2\]](https://support.apple.com/guide/mac-help/mh14129/mac) [\[3\]](https://support.apple.com/en-us/guide/mac-help/mchlp1545/mac) [\[4\]](https://support.apple.com/en-in/guide/mac-help/mh27606/27/mac/27) [\[5\]](https://support.google.com/googlehome/answer/6274660?hl=en) [\[6\]](https://support.apple.com/en-us/102766)

No se reclaman resultados de pruebas de hardware.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes Apple, Microsoft and TP-Link address configuration documentation

Actualizado 31 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [¿Por qué sucede cuando la impresora sale del modo de suspensión?](https://routeriphub.com/es/howto/fix-ip-address-conflict/#why-does-it-happen-when-the-printer-wakes-up)
- [Comprueba si realmente tiene un duplicado](https://routeriphub.com/es/howto/fix-ip-address-conflict/#check-whether-you-really-have-a-duplicate)
- [Solicitar una nueva dirección](https://routeriphub.com/es/howto/fix-ip-address-conflict/#request-a-new-address)
- [Fuentes](https://routeriphub.com/es/howto/fix-ip-address-conflict/#sources)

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

- [Cómo medir la velocidad de conexión en Bell Home Hub →](https://routeriphub.com/es/howto/bell-home-hub-speed-test/)
- [TP-Link Powerline Not Pairing →](https://routeriphub.com/es/howto/tp-link-powerline-adapters-not-pairing/)
- [Fix Jio AirFiber Internet →](https://routeriphub.com/es/howto/jio-airfiber-connected-no-internet/)
