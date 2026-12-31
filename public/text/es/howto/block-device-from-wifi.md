# Cómo bloquear un dispositivo en tu red Wi-Fi

Canonical HTML: https://routeriphub.com/es/howto/block-device-from-wifi/

Seguridad 5 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


En un router que soporta una lista de acceso a la red, abre Control de acceso y agregue la dirección MAC actual del dispositivo a esa lista. Si sólo necesita detener el acceso a Internet por un tiempo, busque **Pause** en la aplicación del router. El icono Wi-Fi puede mantenerse visible durante una pausa.

[Imagen: Una pausa y un bloque de red pueden tener diferentes efectos; comprueba la descripción de control de tu router.]

Una pausa y un bloque de red pueden tener diferentes efectos; comprueba la descripción de control de tu router.

## Elige lo que quieres parar

Una tableta puede mantenerse conectado al router y todavía perder acceso a Internet. Ese es un resultado útil a la hora de acostarse. Es una forma pobre de saber si un ex huésped todavía puede llegar a los equipos dentro de su casa.

| Tu meta | Control a buscar |
| --- | --- |
| Toma un descanso de streaming | Pausa internet para ese dispositivo o establece un horario |
| Detener un dispositivo en particular que se une a la red | Una regla de acceso a la red que niega explícitamente las conexiones |
| Retirar una contraseña que compartió | Cambiar la contraseña de la red que compartió [\[1\]](https://routeriphub.com/es/howto/change-wifi-password/) |
| Eliminar un antiguo listado desconectado | Olvidar o eliminar el registro guardado |

Lea la descripción del control antes de guardar. Algunas aplicaciones utilizan Bloque para el acceso a Internet solamente. Una entrada de historial eliminado no revocará una contraseña guardada.

[Imagen: La lista de denegación de un router compatible con un dispositivo en particular; las etiquetas de menú varían.]

La lista de denegación de un router compatible con un dispositivo en particular; las etiquetas de menú varían.

## Bloquear un dispositivo en un router TP-Link compatible

Utilice otro teléfono o computadora para administrar el router. Comprueba la dirección MAC del dispositivo seleccionado en función de los detalles de la red actual. Si el nombre parece desconocido, identifique el dispositivo primero. Evite seleccionar un extensor o un centro inteligente para el hogar, ya que varios dispositivos pueden depender de él. [\[1\]](https://routeriphub.com/es/howto/unknown-devices-on-router/)

1. Inicia sesión en el router que gestiona tu red doméstica. Abre Avanzado → Seguridad → Control de acceso. [\[1\]](https://routeriphub.com/es/howto/access-my-router-settings-page/)
2. Comprueba si ya existen reglas. Si el router utiliza una lista de permisos, revise esa política antes de cambiar su modo. Los modos de conmutación pueden afectar a todos.
3. Para una nueva política, active Control de acceso, seleccione Cambiar modo → Denegar lista y guardar.
4. Seleccione Agregar y seleccione el dispositivo que coincida en la lista en línea. Si es necesario, introduzca manualmente su nombre y la dirección MAC actual.
5. Seleccione Aceptar. Confirmar la dirección que aparece en la lista de denegación y un segundo dispositivo de confianza todavía funciona.

| Modo TP-Link | Efecto en otros dispositivos |
| --- | --- |
| Denegar la lista | Los dispositivos fuera de la lista todavía pueden conectarse si cumplen con los requisitos habituales de acceso. |
| Permitir lista | Los dispositivos que faltan en la lista pueden perder acceso. |

En la interfaz TP-Link que se describe aquí, las reglas de acceso también pueden afectar a los dispositivos cableados. Comprueba qué conexión seleccionó antes de asumir que el puerto Ethernet seguirá funcionando.

## Pausa un dispositivo en Google Nest Wi-Fi

En Google Home, abre Inicio → Wi-Fi → Dispositivos, seleccione el dispositivo y pulse Pausa dispositivo. Seleccione el período de tiempo, luego pulse Guardar. Para revertirlo, vuelva al mismo dispositivo y toque Pausa dispositivo.

Google advierte que los controles de Family Wi-Fi pueden fallar en dispositivos que utilizan direcciones MAC privadas o aleatorias. Si una regla deja de funcionar, compare la dirección actual con la entrada guardada antes de añadir más reglas.

### ¿Cómo puedo comprobar si funcionó?

| Lo que ves | Cómo interpretarlo |
| --- | --- |
| Un teléfono pausado todavía reproduce vídeo | Puede estar usando contenido búfer o datos celulares. Desactive los datos celulares brevemente, abre un sitio nuevo y restablezca los datos celulares. |
| El dispositivo se conecta con otro nombre Wi-Fi | Comprueba si conoce la contraseña de la red de invitados. [\[1\]](https://routeriphub.com/es/howto/guest-wifi-network-setup/) |
| El dispositivo equivocado se desactivó | Quitar esa entrada de denegación o deshacer la pausa inmediatamente, luego verificar la dirección. |

[Imagen: Al cambiar una contraseña compartida, vuelva a conectar solo los dispositivos autorizados en grupos pequeños.]

Al cambiar una contraseña compartida, vuelva a conectar solo los dispositivos autorizados en grupos pequeños.

### ¿Es suficiente bloquear si alguien sabe mi contraseña?

Una regla atada a una dirección no cubrirá un dispositivo diferente usando esa contraseña. Reemplace la contraseña compartida y vuelva a conectar a la gente y el equipo en el que confía. Mantenga la contraseña de administrador del router separada.

## Fuentes

Control de acceso TP-Link · De pausa para dispositivos de Google Home · Controles de dispositivos Xfinity [\[1\]](https://www.tp-link.com/us/support/faq/1535/) [\[2\]](https://support.google.com/googlehome/answer/7535858?hl=en) [\[3\]](https://www.xfinity.com/support/articles/xfinity-xfi-faqs)

No se reclaman resultados de pruebas de hardware.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes TP-Link and Google Nest device control guidance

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

- [Elige lo que quieres parar](https://routeriphub.com/es/howto/block-device-from-wifi/#choose-what-you-want-to-stop)
- [Bloquear un dispositivo en un router TP-Link compatible](https://routeriphub.com/es/howto/block-device-from-wifi/#block-one-device-on-a-supported-tp-link-router)
- [Pausa un dispositivo en Google Nest Wi-Fi](https://routeriphub.com/es/howto/block-device-from-wifi/#pause-a-device-on-google-nest-wifi)
- [Fuentes](https://routeriphub.com/es/howto/block-device-from-wifi/#sources)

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

- [Fallo de Wi-Fi en MediaTek ¿Qué routers TP-Link necesitan una actualización? →](https://routeriphub.com/es/howto/tp-link-mediatek-wifi-firmware-update/)
- [Alerta de seguridad de GL.iNet para cuatro modelos antiguos →](https://routeriphub.com/es/howto/gl-inet-cve-2026-160464-160465/)
- [Vulnerabilidad crítica del Linksys E5600 ¿Qué deben hacer sus propietarios? →](https://routeriphub.com/es/howto/linksys-e5600-cve-2026-160180/)
