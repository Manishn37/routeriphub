# Por qué no abre 192.168.1.1 y cómo solucionarlo

Canonical HTML: https://routeriphub.com/es/howto/why-is-192-168-1-1-not-working/

Inicio de sesión y acceso 6 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Respuesta rápida: Únete al Wi-Fi principal de tu router o conéctate a un puerto LAN. Revisa la puerta IPv4 de esa conexión antes de intentar de nuevo [192.168.1.1](https://routeriphub.com/es/ip/192-168-1-1/). Si la pantalla de administración esperada se abre pero rechaza tu contraseña, la dirección está funcionando. Utilice los pasos de recuperación de contraseña de administración de su modelo antes de considerar un restablecimiento.

[Imagen: Conéctese a su propia red y verifica la pasarela de tu router antes de iniciar sesión.]

Conéctese a su propia red y verifica la pasarela de tu router antes de iniciar sesión.

## Respuesta rápida

| Causa probable | Qué comprobar |
| --- | --- |
| Conexión de red incorrecta | Conéctese al Wi-Fi del router o utilice un cable Ethernet |
| Router utiliza una dirección diferente | Lea primero su dirección de puerta de enlace. Si el dispositivo que necesita es un punto de acceso, comprueba su dirección de gestión asignada. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/) |
| La misma dirección funciona en otro navegador | Comprueba la configuración del navegador original para esta dirección, no el router. Si sólo funciona tu teléfono, compare tu navegador y puerta de enlace con tu ordenador. [\[1\]](https://routeriphub.com/es/howto/router-login-works-on-phone-not-computer/) |
| Error de mecanografía | Introduzca `192.168.1.1` exactamente, sin `.com` |
| Gateway está en blanco en la conexión activa | Comprueba Wi-Fi o el enlace Ethernet antes de volver a probar una dirección. |
| Una página inesperada de inicio de sesión aparece | Verifica la red y el dispositivo antes de entrar en cualquier cosa. |

`192.168.1.1` es una dirección IP privada utilizada por muchos routers. No es una dirección web pública, por lo que debe abrirse desde un dispositivo conectado a la red local del router.

## Primero: Confirmar que usted está en la red correcta

Conecta tu teléfono, tableta o computadora a la red Wi-Fi que transmite el router que desea administrar. Para una prueba más confiable, conecta un ordenador directamente a uno de los puertos LAN del router usando Ethernet.

Utilice la conexión Wi-Fi principal, no datos móviles o una red de invitados que puedan bloquear el acceso a la administración. Durante una prueba directa Ethernet, apague brevemente Wi-Fi en el ordenador y confirme que el adaptador Ethernet muestra una puerta de enlace. Eso te dice que estás probando la conexión de cable en lugar de la vieja ruta Wi-Fi.

El gateway es generalmente el router que maneja el tráfico de tu red actual. Un nodo de malla, extensor o segundo router en modo punto de acceso puede tener una dirección de gestión diferente. Si posee o administra la red, busque la dirección asignada a ese dispositivo en la lista de dispositivos del router principal o siga las instrucciones de gestión del fabricante. Vea qué cambios en el modo de punto de acceso. [\[1\]](https://routeriphub.com/es/howto/two-routers-access-point-mode/)

## Comprueba la dirección primero

Introduzca la dirección directamente en la barra de direcciones de tu navegador:

`http://192.168.1.1`

No escriba en un motor de búsqueda. Una página de resultados de búsqueda no es la página de inicio de sesión de tu router.

Entrada correcta

- `http://192.168.1.1`

Entradas comunes incorrectas

- `192.168.l.1`
- `192.168.1.l`
- `192.168.1.1.com`
- `192.168.1.1 acceso al router`
- `192.168.1.1/admin` cuando solo necesita la página principal de acceso

`L`a letra minúscula l se parece al número `1`, así que doble comprobación de los dígitos. Utilice la dirección y HTTP o HTTPS esquema de sus documentos de modelo. Algunos navegadores prueban HTTPS automáticamente. Si ve una advertencia de certificado o aterriza en una página inesperada, detenga y comprueba la dirección, la red y las instrucciones del fabricante antes de introducir credenciales. Utilice la guía de advertencia de privacidad del navegador para distinguir esto de una etiqueta HTTP local. [\[1\]](https://routeriphub.com/es/howto/router-login-connection-not-private/)

[Imagen: Escriba la dirección del router confirmado en la barra de direcciones del navegador. La VPN del gráfico y la configuración del proxy son ejemplos, no pasos que necesita seguir.]

Escriba la dirección del router confirmado en la barra de direcciones del navegador. La VPN del gráfico y la configuración del proxy son ejemplos, no pasos que necesita seguir.

## Pruebe otra dirección común del router

Estos son ejemplos, no una lista para adivinar. Comprueba la puerta de enlace o la documentación exacta de su modelo antes de abrir una dirección diferente. Si está buscando un extensor o punto de acceso, utilice su dirección de gestión asignada cuando el manual lo solicite.

| Dirección | Uso frecuente |
| --- | --- |
| [http://192.168.0.1](https://routeriphub.com/es/ip/192-168-0-1/) | Común en [TP-Link](https://routeriphub.com/brands/tp-link/), [D-Link](https://routeriphub.com/brands/d-link/) y algunos otros routers |
| [http://192.168.1.1](https://routeriphub.com/es/ip/192-168-1-1/) | Común en [Linksys](https://routeriphub.com/brands/linksys/), [ASUS](https://routeriphub.com/brands/asus/), [Netgear](https://routeriphub.com/brands/netgear/) y muchos otros routers |
| [http://10.0.0.1](https://routeriphub.com/es/ip/10-0-0-1/) | Común en las pasarelas Xfinity y algunas otras redes [\[1\]](https://routeriphub.com/isp/xfinity-gateway-login-admin-access/) |
| [http://192.168.1.254](https://routeriphub.com/es/ip/192-168-1-254/) | Común en las pasarelas AT&T [\[1\]](https://routeriphub.com/isp/att-fiber-gateway-login-admin-access/) |
| `http://192.168.1.253` | Utilizado por algunos repetidores y extensores [\[1\]](https://routeriphub.com/extenders/) |

No asuma que cada dispositivo en su hogar utiliza la misma dirección. Un repetidor, extensor, nodo de malla o router separado puede tener su propia dirección de gestión.

## Encuentre la dirección de la pasarela real de tu router

Lea la puerta de enlace para la red a la que está conectado. Esta comprobación funciona incluso si el Internet está desconectado. El Auto-Detector de pasarela puede ayudar, pero utilice la configuración del adaptador activo para confirmar cualquier resultado. [\[1\]](https://routeriphub.com/tools/detect-gateway/)

### En Windows

1. Abre el comando Prompt y ejecute `ipconfig`.
2. Encuentre el adaptador **Wi-Fi** o **Ethernet** que está conectado al router. Ignore los adaptadores VPN y desconectados.
3. Lea la dirección IPv4 junto a la puerta de enlace predeterminada y pruébelo en el navegador. Si el campo está en blanco, comprueba la conexión primero. La referencia de configuración ipconfig de Microsoft explica lo que informa el comando. [\[1\]](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig)

[Imagen: Ejemplo: utilice el valor de Gateway por defecto para su adaptador activo. Su dirección puede diferir.]

Ejemplo: utilice el valor de Gateway por defecto para su adaptador activo. Su dirección puede diferir.

### En Mac

1. Abre Configuración del sistema.
2. Vaya a **Wi-Fi** o a **Network**.
3. Abre los detalles para tu conexión activa.
4. Encuentra **Router** o **Gateway**.
5. Introduzca esa dirección en tu navegador.

### En Android

1. Abre Configuración.
2. Vaya a Red e Internet o conexiones.
3. Abre la conexión **Wi-Fi**.
4. Toque tu red conectada.
5. Busque en los detalles de red **Gateway** o **Router**. Las etiquetas varían según el dispositivo. Si ninguna de las dos aparece, comprueba desde otro dispositivo en el mismo Wi-Fi en lugar de cambiar el teléfono a una IP estática.

### En el iPhone o iPad

1. Abre Configuración.
2. Ve a **Wi-Fi**.
3. Pulsa el icono de información junto a tu red conectada.
4. Encuentra a **Router**.
5. Introduzca esa dirección en tu navegador.

Introduzca la dirección IPv4 verificada directamente. Vea los pasos específicos del teléfono si está usando iPhone o Android. Si muestra la página de administración o estado esperado, el navegador llegó al dispositivo. Si muestra otro router, es posible que haya encontrado la puerta de enlace principal en lugar del dispositivo que está tratando de configurar. [\[1\]](https://routeriphub.com/es/howto/open-192-168-1-1-on-phone/)

## Arreglar las preferencias del navegador y de la red

### 1. Pruebe otro navegador

Abre la dirección en Chrome, Firefox, Edge, o Safari. Si funciona en otro navegador, borrar la caché y los datos del sitio en el navegador original.

### 2. Desactivar temporalmente la VPN

Algunas VPN restringen el acceso a la red local. Para su propio router, pruebe otro dispositivo de confianza que no esté usando la VPN, o use la opción de la VPN documentada de la red local. Si hace una pausa breve en una VPN personal para comparar el resultado, enciéndalo de nuevo después del cheque. Deje el lugar de trabajo o la configuración de la escuela solos.

### 3. Desactivar la configuración del proxy

Si utiliza un proxy que se configura, compare con un dispositivo que no lo está utilizando. Si sólo el dispositivo proxy falla, comprueba la documentación de su proxy para el manejo de direcciones locales. No apague un proxy administrado para llegar a la página.

### 4. Comprueba DNS privado

El DNS privado resuelve nombres, no una IP numérica tecleada directamente en la barra de direcciones. Déjelo activado mientras se comprueba una IP local. Si sólo falla un nombre de host de configuración, verifica el nombre o dirección alternativa en el manual de su modelo.

### 5. Desactivar extensiones del navegador

Pruebe una ventana privada u otro navegador primero. Si la página funciona allí, comprueba extensiones y datos del sitio para esa dirección local. Las ventanas privadas todavía pueden ejecutar extensiones que usted permitió explícitamente, así que utilice un segundo navegador si el resultado no está claro.

## Reiniciar el router

Si la página del router todavía no se abrirá:

1. Si nadie confía en la conexión, utilice la opción de reinicio normal o siga las instrucciones de ciclo de potencia de su modelo. No presione el botón de reinicio.
2. Espera a que los indicadores de inicio normales para tu modelo. No es necesario esperar a que el servicio de Internet para probar la página local.
3. Reconectar a la red Wi-Fi o LAN principal. Confirmar la puerta de enlace IPv4 de nuevo, luego abrir esa dirección.

Un reinicio preserva la configuración del router. No lo confunda con un reinicio de fábrica.

## Comprueba las luces de estado del router

| Comportamiento de la luz | ¿Qué significa eso? |
| --- | --- |
| Sin luz de alimentación | Comprueba el adaptador de alimentación y la salida |
| Apagar la luz Wi-Fi | Wi-Fi puede estar desactivado o el router puede necesitar un reinicio |
| Apagado la luz de Internet | El router puede estar conectado pero no recibir servicio |
| Luces parpadeando normalmente | El router puede estar funcionando; comprueba la dirección de gestión |
| Luces atascadas o inusuales | Reinicia el router y comprueba su manual |

Un router puede estar en línea sin su página de configuración de apertura. El problema puede ser la dirección, conexión o navegador en lugar del servicio de Internet en sí.

## Si la página se abre pero falla el inicio de sesión

Si el formulario de inicio de sesión del router esperado se abre en la dirección verificada, la conexión local está funcionando. Comprueba qué tipo de inicio de sesión el router quiere antes de escribir una contraseña. Algunos modelos usan una contraseña de administrador local, mientras que otros usan una cuenta de fabricante o ISP.

| Situación de acceso | Qué usar |
| --- | --- |
| La etiqueta del router lista las credenciales de administrador | Úsalos sólo si tu modelo dice que son para administración y que no han sido cambiados. |
| Creaste una contraseña durante la configuración | Utilice su contraseña de administrador personalizada |
| La página le pide que cree una contraseña | Crear y guardar una nueva contraseña fuerte |
| La página pide credenciales de Wi-Fi | Comprueba si está en la página de inicio de sesión correcta |

La contraseña del administrador del router no es necesariamente la contraseña Wi-Fi. Comprueba el campo de etiquetado Admin Password, Router Password o Network Settings Password, o revise nuestra guía de inicio de sesión de Router Settings. [\[1\]](https://routeriphub.com/es/howto/access-my-router-settings-page/)

## Cuándo se debe volver a fabricar el router

Antes de restablecer la fábrica, confirme el dispositivo y la dirección, pruebe otra conexión local y pruebe la cuenta del modelo o la recuperación de contraseña si está disponible. Para una puerta de enlace administrada por ISP, pregunte primero al proveedor. Un restablecimiento de fábrica puede borrar:

- Nombres y contraseñas Wi-Fi personalizados.
- Contraseñas del administrador.
- Ajustes de control parental.
- Reglas de transporte de puerto.
- Otra configuración de router personalizada.

Antes de volver a configurar, registre los ajustes que necesita restaurar. Siga las instrucciones de restablecimiento para su modelo exacto de router, porque el tiempo de reset-botón y el comportamiento de recuperación varían (ver pasos de restablecimiento de fábrica). [\[1\]](https://routeriphub.com/es/howto/30-second-hard-factory-reset/)

## Errores comunes

- Usando datos móviles en lugar de conectarse a la red del router.
- Tecleando `192.168.1.1` en un motor de búsqueda.
- Añadir `.com` a una dirección IP.
- Suponiendo que cada router use `192.168.1.1`.
- Usar la contraseña Wi-Fi como contraseña de administrador.
- Fábrica de reajuste antes de comprobar las instrucciones exactas de recuperación del router.

## FAQs

### ¿Por qué no se abre 192.168.1.1?

Es posible que tu dispositivo no esté conectado al router, que el router pueda utilizar una dirección diferente, o que una configuración de VPN, proxy o navegador esté bloqueando el acceso.

### ¿Es 192.168.1.1 lo mismo para cada router?

No. Muchos routers usan 192.168.1.1, pero otros usan 192.168.0.1, 10.0.0.1, 192.168.1.254, u otra dirección.

### ¿Puedo abrir 192.168.1.1 sin Wi-Fi?

Necesita una conexión a la red local del router. Use Wi-Fi o un cable Ethernet. Los datos móviles no abrirán una página de router local.

### ¿Por qué 192.168.1.1 dice que “el sitio no se puede llegar”?

El navegador no podía cargar una página en esa dirección. Verificar la puerta de enlace, probar un segundo dispositivo en tu red principal, y confirmar el router correcto. Un tiempo de espera no muestra si la dirección está mal o la página simplemente no respondió.

### ¿Requiere Internet 192.168.1.1?

No. Puede abrir la página de configuración del router desde la red local, incluso si el servicio de Internet no está disponible temporalmente.

### ¿Qué debo hacer si la página de inicio de sesión se abre pero mi contraseña falla?

Utilice la contraseña del administrador, no la contraseña Wi-Fi. Si ha cambiado la contraseña previamente, utilice la contraseña personalizada actual.

## En resumen

Comience con la puerta de enlace activa en lugar de adivinar direcciones. Confirme la pantalla de inicio de sesión esperada antes de introducir una contraseña. Si la dirección verificada sigue fallando en Wi-Fi y Ethernet directo, comprueba las instrucciones de soporte del modelo antes de cambiar la configuración o restablecerla.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes Microsoft ipconfig, TP-Link support and Chrome Help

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

- [Respuesta rápida](https://routeriphub.com/es/howto/why-is-192-168-1-1-not-working/#quick-answer)
- [Primero: Confirmar que usted está en la red correcta](https://routeriphub.com/es/howto/why-is-192-168-1-1-not-working/#first-confirm-you-are-on-the-right-network)
- [Comprueba la dirección primero](https://routeriphub.com/es/howto/why-is-192-168-1-1-not-working/#check-the-address-first)
- [Pruebe otra dirección común del router](https://routeriphub.com/es/howto/why-is-192-168-1-1-not-working/#try-another-common-router-address)
- [Encuentre la dirección de la pasarela real de tu router](https://routeriphub.com/es/howto/why-is-192-168-1-1-not-working/#find-your-routers-real-gateway-address)
- [Arreglar las preferencias del navegador y de la red](https://routeriphub.com/es/howto/why-is-192-168-1-1-not-working/#fix-browser-and-network-settings)
- [Reiniciar el router](https://routeriphub.com/es/howto/why-is-192-168-1-1-not-working/#restart-the-router)
- [Comprueba las luces de estado del router](https://routeriphub.com/es/howto/why-is-192-168-1-1-not-working/#check-the-router-status-lights)
- [Si la página se abre pero falla el inicio de sesión](https://routeriphub.com/es/howto/why-is-192-168-1-1-not-working/#if-the-page-opens-but-login-fails)
- [Cuándo se debe volver a fabricar el router](https://routeriphub.com/es/howto/why-is-192-168-1-1-not-working/#when-to-factory-reset-the-router)
- [Errores comunes](https://routeriphub.com/es/howto/why-is-192-168-1-1-not-working/#common-mistakes)
- [FAQs](https://routeriphub.com/es/howto/why-is-192-168-1-1-not-working/#faqs)
- [En resumen](https://routeriphub.com/es/howto/why-is-192-168-1-1-not-working/#bottom-line)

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

Sources checked: Microsoft ipconfig, TP-Link support and Chrome Help.
