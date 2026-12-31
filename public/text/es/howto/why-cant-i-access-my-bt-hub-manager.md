# Cómo recuperar el acceso a BT Hub Manager

Canonical HTML: https://routeriphub.com/es/howto/why-cant-i-access-my-bt-hub-manager/

Inicio de sesión y acceso 6 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Respuesta rápida: Conéctese a la Wi-Fi de su BT Hub o a un puerto LAN y escriba [192.168.1.254](https://routeriphub.com/es/ip/192-168-1-254/) en la barra de direcciones del navegador. Confirme que la página de BT Hub Manager aparece antes de introducir la contraseña de administración. Si ves el inicio de sesión de otro router o una advertencia de seguridad no puedes verificar, detener y comprobar la conexión.

La guía de BT para el administrador de centros también lista `http://bthomehub.home`. Pruebe la conexión y la dirección antes de restablecer su centro. [\[1\]](https://www.bt.com/help/broadband/learn-about-broadband/learn-about-the-bt-hub-manager)

[Imagen: Conéctese localmente a su BT Hub para llegar a 192.168.1.254 o bthomehub.home, y localice la contraseña de administración del Hub en la tarjeta de configuración trasera.]

Conéctese localmente a su BT Hub para llegar a 192.168.1.254 o bthomehub.home, y localice la contraseña de administración del Hub en la tarjeta de configuración trasera.

## Respuesta rápida

| Causa probable | Qué hacer |
| --- | --- |
| Desconectado al BT Hub | Conectarse al Wi-Fi del Hub o utilizar un cable Ethernet |
| El navegador muestra una advertencia de seguridad | Deténgase antes de introducir credenciales; verifica la dirección y tu conexión local |
| VPN o proxy está activo | Pruebe un segundo dispositivo en el Hub; deje la configuración administrada sola |
| Dirección incorrecta introducida | Utilice [192.168.1.254](https://routeriphub.com/es/ip/192-168-1-254/) o `bthomehub.home` |
| Se rechaza la contraseña de administración | Utilice la contraseña de administración actual, no la contraseña Wi-Fi |
| Hub no responde | Reiniciar el Hub |

BT Hub Manager es una página de gestión local. Debe abrirse desde un dispositivo conectado a la red del Hub, no a través de datos móviles.

## BT Hub Manager Detalles de inicio de sesión

| Ajuste | Qué usar |
| --- | --- |
| Dirección del gestor de Hub | [192.168.1.254](https://routeriphub.com/es/ip/192-168-1-254/) |
| Dirección alternativa | `http://bthomehub.home` |
| Confirmar antes de iniciar sesión | La página debería mostrar su BT Hub, no un acceso público o un router diferente |
| Ubicación de la contraseña de administración | Tarjeta de configuración del Hub en la parte posterior del Hub |
| Contraseña Wi-Fi | Separarse de la contraseña de administración del Hub |
| Contraseña de administrador personalizada | Utilice la contraseña que creó, si cambia |

La contraseña de administración del Hub protege la configuración. En los modelos compatibles, el original está en la tarjeta de configuración del Hub; si lo ha cambiado, utilice la contraseña de administración actual.

## Paso a paso: Abrir el gestor de Hub BT

[Imagen: Paso a paso: Abrir el gestor de Hub BT]

Paso a paso: Abrir el gestor de Hub BT

### 1. Conectarse al BT Hub

Conecta tu teléfono, tableta o computadora a la red Wi-Fi del BT Hub. Para una prueba más confiable, conecta un ordenador directamente a uno de los puertos Ethernet del Hub.

El Administrador de Hub es local. Si tu teléfono se cambia a celular porque Wi-Fi no tiene Internet, apague brevemente los datos móviles y comprueba que todavía está unido al Hub. En un ordenador que utiliza Ethernet, apague el Wi-Fi brevemente para confirmar la ruta con cable, y luego restaurarlo después de la prueba.

### 2. Abre la dirección del Administrador del Hub

En una nueva pestaña del navegador, introduzca `192.168.1.254`. También puede utilizar `http://bthomehub.home`. Escriba la dirección directamente en la barra de direcciones del navegador, no en un motor de búsqueda.

### 3. Verifica una advertencia inesperada del navegador

Parar antes de introducir credenciales. Confirme la dirección en las instrucciones de BT para su Hub exacto y asegúrate de que está conectado a su propia red. Pregunte soporte BT si no puede verificar la advertencia.

### 4. Introduzca la contraseña de administración

Cuando se le solicite, introduzca la contraseña de administración del Hub:

- Si no lo ha cambiado, utilice la contraseña de la tarjeta de configuración del Hub que está en la parte posterior del Hub.
- Si lo cambiaste previamente, usa tu contraseña de administrador personalizada actual.
- No utilice la contraseña Wi-Fi a menos que sea la misma contraseña que deliberadamente estableció para Hub Manager.

## Si la página no se abre

[Imagen: Si la página no se abre]

Si la página no se abre

### 1. Confirmar la conexión

Asegúrate de estar conectado al BT Hub correcto. Si tiene un sistema de malla, extensor, adaptador de línea eléctrica u otro router, puede estar conectado a un dispositivo de red diferente.

Utilice un cable Ethernet directamente al BT Hub cuando sea posible. Esto elimina los problemas de señal Wi-Fi del proceso de resolución de problemas.

### 2. Pruebe la dirección alternativa

Si `192.168.1.254` no se abre, pruebe `http://bthomehub.home`. Esta es una forma alternativa de llegar al Administrador del Hub.

### 3. Comprueba la dirección cuidadosamente

Introduzca la dirección directamente en la barra de direcciones del navegador en lugar de buscarla.

Usar esta dirección

- `http://192.168.1.254`
- `http://bthomehub.home`

Evitar entradas incorrectas

- `192.168.l.254`
- `192.168.1.254.com`
- `192.168.1.254 acceso al router`
- `192.168.1.254/admin` cuando sólo desea la página principal del Administrador del Hub

### 4. Desconectar VPN y proxy

Si una VPN personal cambia la ruta de red, primero compare un segundo dispositivo. Puede desconectar brevemente su propia VPN personal si es seguro hacerlo, pruebe la página local y luego vuelva a conectarla. No deshabilite una VPN corporativa o un proxy; use su propio dispositivo en el Wi-Fi del Hub o pregunte a IT.

### 5. Pruebe otro navegador o dispositivo

Pruebe la misma dirección en otro navegador o en un segundo dispositivo conectado al mismo BT Hub. Si se abre el Administrador de Hub, el Hub se puede alcanzar en esa red; concéntrese en qué red o navegador estaba usando el primer dispositivo. Si ambos fallan, prueba la prueba con cable antes de interrumpir a todos con un reinicio.

### 6. Reiniciar el Hub

Reinicia el Hub usando las instrucciones de BT para su modelo. Esto interrumpe el acceso a Internet para otras personas que lo utilizan. Cuando las luces vuelvan a su estado normal, confirme que tu dispositivo se ha reincorporado al Hub e intenta de nuevo `192.168.1.254`.

Un reinicio preserva la configuración del Hub. No lo confunda con un reinicio de fábrica.

## Si se rechaza la contraseña de administración

### Comprueba el campo de contraseña correcto

Busque la contraseña de administración, no la contraseña Wi-Fi. La contraseña de administración abre la configuración del Administrador de Hub; la contraseña Wi-fi conecta dispositivos a la red inalámbrica.

### Comprueba el modelo Hub

La ubicación varía según el modelo. La guía de la tarjeta de configuración de BT identifica qué buscar; nuestra guía de BT Smart Hub Gateway Portal tiene notas relacionadas con el modelo. [\[1\]](https://www.bt.com/help/broadband/manage-service/where-do-i-find-the-default-admin-password-for-my-bt-hub-) [\[2\]](https://routeriphub.com/isp/bt-smart-hub-manager-login-admin-access/)

| Modelo de hub | Ubicación predeterminada de la contraseña de administración |
| --- | --- |
| BT Smart Hub 3 | Tarjeta de configuración del Hub |
| BT Smart Hub 2 | Tarjeta de configuración del Hub en la parte posterior |
| BT Smart Hub | Tarjeta de configuración del Hub en la parte posterior |
| BT Home Hub 4 o Hub 5 | Tarjeta o etiqueta de configuración del Hub en la base |
| BT Hogar Hub 3 | Tarjeta o etiqueta de configuración del Hub en la base |

### Considere si la contraseña fue cambiada

Si previamente cambiaste la contraseña de administrador, la contraseña original de la tarjeta de configuración ya no funcionará. Usa la contraseña actual en su lugar.

### Utilice la opción de reestablecimiento de contraseña si está disponible

Si no puede recordar la contraseña de administrador cambiada, comprueba la guía de recuperación de contraseña de BT para su modelo exacto. Una recuperación de contraseña de administrador compatible puede preservar otras configuraciones. Si las instrucciones de BT entran en conflicto con su unidad, pregúntele a BT antes de intentar una anulación o un reinicio. [\[1\]](https://www.bt.com/help/broadband/fix-a-problem/log-in-issues/i-can-t-log-in-to-bt-hub-manager/how-can-i-set-up-or-change-the-admin-password-on-my-bt-hub-)

## Por qué puede llegar a una página de router diferente

Si tiene otro router, sistema de malla o extensor, tu dispositivo puede estar conectado a una red que utiliza una dirección de puerta de enlace diferente. En ese caso, `192.168.1.254` puede no ser la dirección del dispositivo que está tratando de administrar. Utilice la dirección de puerta de enlace de tu dispositivo para ver qué router está manejando tu conexión. Si la puerta de enlace abre otro router, no lo trate como el BT Hub. Conéctese directamente al Hub y vuelva a probar su dirección documentada. La puerta de enlace de tu red actual identifica tu router; no enumera todos los dispositivos que puede administrar. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/)

## Cuándo se debe volver a crear el BT Hub

No reinicia el Hub como la primera solución de fábrica. Antes de restablecer:

- Confirme que está conectado al BT Hub.
- Prueba `192.168.1.254` y `bthomehub.home`.
- Compare un segundo dispositivo en el mismo Hub sin cambiar la configuración administrada.
- Pruebe otro navegador o dispositivo.
- Reiniciar el Hub.
- Comprueba la contraseña de administración correcta.

Un restablecimiento de fábrica puede eliminar la configuración personalizada del Hub, incluyendo nombres de Wi-Fi, contraseñas y otra configuración. Grabe todo lo que necesite antes de reiniciarlo y siga las instrucciones de restablecimiento para su modelo exacto del Hub (revisar las prácticas de restablecimiento seguras). [\[1\]](https://routeriphub.com/es/howto/30-second-hard-factory-reset/)

## Errores comunes

- Usando datos móviles en lugar de conectarse al BT Hub.
- Suponiendo que la contraseña Wi-Fi es la contraseña de administración del Hub.
- Introducir credenciales después de una advertencia inesperada del navegador o en una página de inicio de sesión desconocida.
- Intentando `192.168.1.1` cuando el BT Hub utiliza `192.168.1.254`.
- Suponiendo que los resultados a través de un router, VPN o proxy diferente reflejan la conexión directa al Hub.
- Reajuste de fábrica antes de probar las correcciones de acceso más simples.

## FAQs

### ¿Qué es la dirección del gestor de BT Hub?

La dirección estándar es 192.168.1.254. También puede utilizar http://bthomehub.home.

### ¿Por qué mi navegador dice que la conexión BT Hub no es privada?

Una advertencia inesperada del navegador significa que debe detenerse antes de introducir credenciales. Confirme la dirección y las instrucciones de conexión para su BT Hub exacto, o póngase en contacto con el soporte de BT.

### ¿Cuál es la contraseña predeterminada de administración de BT Hub?

Está impreso en la tarjeta de configuración del Hub en la parte posterior del Hub, a menos que lo haya cambiado. La ubicación puede variar ligeramente según el modelo del Hub.

### ¿Es la contraseña de administración BT Hub la misma que la contraseña Wi-Fi?

No. La contraseña de administración abre la configuración del Administrador de Hub; la contraseña Wi-Fi conecta dispositivos a la red inalámbrica.

### ¿Puedo acceder al administrador de BT Hub desde fuera de mi casa?

No. Hub Manager es una interfaz de gestión local y debe ser accesada desde un dispositivo conectado a la red del Hub.

### ¿Debería restablecer mi BT Hub si 192.168.1.254 no funciona?

No inmediatamente. Comprueba la conexión y la dirección, a continuación, comparar otro dispositivo en el mismo Hub. Si ambos fallan, probar sobre Ethernet y considerar un reinicio. Si la página se abre pero rechaza la contraseña, siga la recuperación de contraseña del modelo en su lugar.

## En resumen

Conéctese a su BT Hub y confirme que 192.168.1.254 o http://bthomehub.home abre la página de Administrador de Hub esperado. Deje las credenciales en blanco si una advertencia o la página no se puede verificar. Si dos dispositivos conectados directamente no pueden abrirlo, intenta Ethernet antes de reiniciar. Si la página espera cargar pero rechaza la contraseña de administración, utilice las instrucciones de recuperación de BT para su modelo.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

FuentesBT Help and BT Hub documentation

Actualizado 18 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [Respuesta rápida](https://routeriphub.com/es/howto/why-cant-i-access-my-bt-hub-manager/#quick-answer)
- [BT Hub Manager Detalles de inicio de sesión](https://routeriphub.com/es/howto/why-cant-i-access-my-bt-hub-manager/#bt-hub-manager-login-details)
- [Paso a paso: Abrir el gestor de Hub BT](https://routeriphub.com/es/howto/why-cant-i-access-my-bt-hub-manager/#step-by-step-open-bt-hub-manager)
- [Si la página no se abre](https://routeriphub.com/es/howto/why-cant-i-access-my-bt-hub-manager/#if-the-page-will-not-open)
- [Si se rechaza la contraseña de administración](https://routeriphub.com/es/howto/why-cant-i-access-my-bt-hub-manager/#if-the-admin-password-is-rejected)
- [Por qué puede llegar a una página de router diferente](https://routeriphub.com/es/howto/why-cant-i-access-my-bt-hub-manager/#why-you-may-reach-a-different-router-page)
- [Cuándo se debe volver a crear el BT Hub](https://routeriphub.com/es/howto/why-cant-i-access-my-bt-hub-manager/#when-to-factory-reset-the-bt-hub)
- [Errores comunes](https://routeriphub.com/es/howto/why-cant-i-access-my-bt-hub-manager/#common-mistakes)
- [FAQs](https://routeriphub.com/es/howto/why-cant-i-access-my-bt-hub-manager/#faqs)
- [En resumen](https://routeriphub.com/es/howto/why-cant-i-access-my-bt-hub-manager/#bottom-line)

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

- [Fix fritz.repeater →](https://routeriphub.com/es/howto/fritz-repeater-not-working/)
- [Fix the TP-Link Modem Login →](https://routeriphub.com/es/howto/tplinkmodem-net-not-working/)
- [JioFi Hotspot Login →](https://routeriphub.com/es/howto/jiofi-local-html-login/)

VB

[Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Ingeniero de soporte de redes • Más de 12 años

Basado en la documentación de fabricantes y proveedores.
