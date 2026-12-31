# Cómo encontrar la IP del router desde cualquier dispositivo

Canonical HTML: https://routeriphub.com/es/howto/find-router-ip/

[Inicio](https://routeriphub.com/) › Diagnóstico › **Encontrar la IP del router**


[Imagen: Cómo encontrar la IP del router desde cualquier dispositivo]

Cómo encontrar la IP del router desde cualquier dispositivo

[Imagen: Cómo encontrar la IP del router desde cualquier dispositivo]

Cómo encontrar la IP del router desde cualquier dispositivo

[Imagen: Cómo encontrar la IP del router desde cualquier dispositivo]

Cómo encontrar la IP del router desde cualquier dispositivo

Resumen de comandos rápidos

Para encontrar la IP del *router* en Windows, ejecute `ipconfig` en el símbolo del sistema y busque «Puerta de enlace predeterminada». En **macOS**, ejecute `route -n get default | grep gateway` en Terminal. En **iOS**, abre Ajustes → Wi-Fi, toque el icono de información y busque «Router». En **Android**, abre los detalles de la red y busque «Puerta de enlace».

## 1. Encontrar el router IP en Windows 11 y Windows 10

Windows se refiere a la IP de tu router como el Portal predeterminado.

### Método A: A través de la orden Prompt (Fastest)

1. Pulse Win + R, escriba `cmd` y pulse Enter.
2. Type the following command and hit Enter:
   ```
   ipconfig
   ```
3. Desplácese a tu conexión activa (por ejemplo, adaptador LAN inalámbrico Wi-Fi o adaptador Ethernet).
4. Busque la línea que dice Portal por defecto (por ejemplo, `192.168.1.1` o `192.168.0.1`).

### Método B: Vía PowerShell 1-Liner

```
Get-NetRoute -DestinationPrefix '0.0.0.0/0' | Select-Object -ExpandProperty NextHop
```

## 2. Encontrar el router IP en macOS (Sonoma, Sequoia, Ventura)

### Método A: Vía Terminal

1. Abrir `Terminal` pulsando Cmd + Space, escribiendo Terminal y pulsando Enter.
2. Execute this command:
   ```
   route -n get default | grep gateway
   ```
3. Su terminal saldrá: puerta de enlace: 192.168.1.1 (o su puerta de enlace local de subred).

### Método B: A través de la configuración del sistema

1. Haga clic en el logotipo de Apple en la esquina superior izquierda &gt; Configuración del sistema.
2. Seleccione **Wi-Fi** en la barra lateral.
3. Haga clic en el botón Detalles... junto a tu red conectada.
4. Seleccione la pestaña **TCP/IP**. Lea la IP junto al **router**.

## 3. Encontrar Router IP en iPhone y iPad (iOS)

1. Abre la aplicación Configuración en tu iPhone o iPad.
2. Toca **Wi-Fi**.
3. Asegúrate de estar conectado a la red, luego pulse el icono azul **(i)** info a la derecha del nombre de la red.
4. Desplácese hacia abajo a la sección Dirección IPv4.
5. La dirección que se muestra junto a **Router** es su IP de pasarela. Identifica tu router principal, no necesariamente un dispositivo secundario. Si la dirección cambia, compare la puerta de enlace, el cliente y la IP pública antes de cambiar la configuración. Vea cómo encontrar la IP actual del extensor NETGEAR. Vea cómo abrir la página del router en tu teléfono. [\[1\]](https://routeriphub.com/es/howto/router-ip-address-keeps-changing/) [\[2\]](https://routeriphub.com/es/ip/192-168-1-250/) [\[3\]](https://routeriphub.com/es/howto/open-192-168-1-1-on-phone/)

## 4. Encontrar el router IP en Android

1. Abrir Configuración &gt; Red e Internet (o Conexiones).
2. Toque **Wi-Fi** o **Internet**.
3. Pulsa el icono de engranaje junto al nombre de tu red activa.
4. Desplazarse hacia abajo o expandir Avanzado. Localizar la entrada **Gateway**.
5. Sugerencia: Si el campo de puerta de enlace no se muestra, toque el icono de edición de lápiz, cambie Configuración IP de **DHCP** a **Static** y anote la dirección de puerta de enlace precargada.

## 5. Encuentre la IP del router en Linux

Abre una ventana de terminal y ejecute cualquiera de los siguientes comandos:

```
ip route show default | awk '{print $3}'
```

VB

Written & Tested by [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Reviewed by [RouterIPHub Technical Lab](https://routeriphub.com/about/) ✓ Hardware Verified

Last Updated November 2026

### Guías y recursos de diagnóstico relacionados

Looking for additional configuration support? Explore our verified [Router Models Directory (252 Models)](https://routeriphub.com/routers/), [192.168.1.1 Gateway Setup](https://routeriphub.com/es/ip/192-168-1-1/), [192.168.0.1 Gateway Setup](https://routeriphub.com/es/ip/192-168-0-1/), [10.0.0.1 Admin Login](https://routeriphub.com/es/ip/10-0-0-1/).
