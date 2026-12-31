# Cómo recuperar Internet en Windows cuando el Wi-Fi está conectado

Canonical HTML: https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/

Wi-Fi y redes mesh 7 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Cómo recuperar Internet en Windows cuando el Wi-Fi está conectado]

Respuesta rápida: Pruebe dos sitios web no relacionados en un teléfono conectado a la misma Wi-Fi, con datos móviles apagados. Si se cargan en el teléfono, pero no en su PC Windows 11, comprueba la puerta de enlace del PC, a continuación, probar una IP pública y DNS. Si ninguno de los dos dispositivos puede navegar, pruebe Ethernet antes de cambiar la configuración de Windows.

Comience con los controles de abajo. Deje el botón de reinicio del router solo, y guarde el reinicio de la red de Windows para el último. Si sólo un cliente falla en un sistema Deco, comprueba la configuración de Wi-Fi específica del dispositivo Deco. [\[1\]](https://routeriphub.com/es/howto/one-device-wont-connect-deco-wifi/)

## ¿Qué significa “No internet, asegurado”?

Windows se ha unido a una red Wi-Fi protegida, pero su comprobación de Internet no ha pasado. El PC todavía se puede conectar al router, mientras que el router ha perdido tu conexión de origen. Una red de invitados que espera el inicio de sesión o un proxy de trabajo que bloquea la comprobación de Windows puede mostrar la misma advertencia, así que vea si dos sitios web no relacionados realmente fallan.

### Referencia de triaje rápido

| Lo que ves | Qué revisar a continuación |
| --- | --- |
| El teléfono funciona con el mismo Wi-Fi; PC no. | Comience con la dirección y el gateway del PC. [\[1\]](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/#check-gateway) |
| El teléfono falla en Wi-Fi, pero funciona con datos móviles. | Pruebe Ethernet en el router principal antes de llamar al proveedor. [\[1\]](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/#all-devices-offline) |
| Wi-Fi IPv4 comienza con `169.254.` y no tiene puerta IPv4. | Comience con el contrato de arriendo de la dirección local. Comprueba primero el contrato de arrienda de la dirección si la navegación también falla. |
| Una IP numérica acepta TCP en el puerto 443, pero las consultas DNS se quedan fuera. | Compare los solucionadores DNS antes de tocar el reinicio de la red de Windows. [\[1\]](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/#check-dns) |
| Dos sitios web funcionan a pesar del icono de advertencia. | Comprueba si hay un portal cautivo o una sonda de Windows bloqueada. [\[1\]](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/#status-only) |

## 1. Comprueba si el PC puede llegar a tu router

Abre el terminal de Windows y elija una pestaña **PowerShell**. Ejecute [ipconfig](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig). Lea la sección para su adaptador Wi-Fi activo; ignore los bloques de adaptador marcados desconectados y no utilice la puerta de enlace desde un adaptador Ethernet o VPN.

```
ipconfig
```

- `169.254.x.x` sin puerta de enlace IPv4 por defecto: En una red que utiliza DHCP, esta combinación generalmente significa que Windows no obtuvo una concesión DHCP IPv4. No descarta IPv6 utilizable. Si los sitios web todavía se cargan, no asuma que toda la conexión está desactivada o establezca una dirección estática para deshacerse de la advertencia. Reúnese con el `Wi-Fi` adecuado cerca del router principal. Si la red utiliza la dirección automática, intenta `ipconfig` /renovar "Wi-Fi" (reemplace Wi-Fi con su nombre de adaptador si es diferente).Verifica: Ejecute ipconfig de nuevo. El adaptador Wi-Fi debe mostrar una dirección IPv4 fuera de 169.254.x.x y una puerta de enlace predeterminada IPv4. Si falta cualquiera de los dos y la navegación sigue fallando, compare otro dispositivo en la misma red antes de cambiar cualquier otra cosa.
- Una dirección IPv4 local y una puerta de enlace: Ping la puerta de enlace listada. El ejemplo siguiente utiliza `192.168.1.1`; substituya la dirección que en realidad muestra Windows.

```
ping -n 4 192.168.1.1
```

Las respuestas confirman que este PC puede llegar al router a través de la red local. Un tiempo de espera por sí solo no prueba que su Wi-Fi está roto; un router puede ignorar pings. Pruebe la página de gestión local habitual en un router que posee. Introduzca la puerta de enlace real en la barra de direcciones del navegador, no el campo de búsqueda. Confirme que ve la página de inicio de sesión o estado esperado del router antes de introducir credenciales. Si eso también falla, vea si otro dispositivo puede llegar a él desde el mismo Wi-Fi.

Si la reconexión no ayuda y sólo este PC se ve afectado, guarde la contraseña Wi-Fi, a continuación, abre Configuración → Red e Internet → Wi-Fi → Administrar redes conocidas. Olvídese de la red y reunírselo. Verificar: Confirmar muestra Windows Conectado en la red deseada. Volver a ejecutar `ipconfig` para comprobar la dirección IPv4 Wi-Fi y el Portal predeterminado, luego volver a probar la prueba de pasarela.

## 2. Probar una dirección de Internet sin DNS

Ejecute la siguiente prueba de conectividad PowerShell . Abre una conexión TCP al solucionador público de Cloudflare en el puerto 443 utilizando su dirección numérica . No realiza una consulta DNS o probar que tu navegador puede cargar una página . [\[1\]](https://learn.microsoft.com/en-us/powershell/module/nettcpip/test-netconnection) [\[2\]](https://developers.cloudflare.com/1.1.1.1/encryption/dns-over-https/)

[Imagen: 2. Probar una dirección de Internet sin DNS]

2. Probar una dirección de Internet sin DNS

```
Test-NetConnection 1.1.1.1 -Port 443
```

### Verificar la prueba realmente utilizada Wi-Fi

En un PC con más de una conexión, primero enumere los adaptadores físicos. Compare el `nombre` del adaptador inalámbrico con la interfaz de la prueba TCPAlias. Un portátil puede usar una etiqueta como `Wi-Fi 2`. Si el resultado TCP omite los detalles del adaptador, añada -InformationLevel Detallado al comando.

```
Get-NetAdapter -Physical | Format-Table Name, InterfaceDescription, Status
```

Si el resultado muestra Ethernet o una ruta VPN, no confirma Wi-Fi. En un dispositivo personal, desenchufa Ethernet y desconecta temporalmente una VPN personal si es seguro hacerlo. Repita la prueba TCP, confirme la interfaz inalámbricaAlias y compare la dirección IPv4 de Wi-Fi con la dirección IPv4, de `ipconfig`. Reconecte la VPN después. Deje la configuración de VPN administrada por sí sola.

`-InterfaceAlias` no es una entrada a esta prueba TCP. Documentos de Microsoft `-ConstrainInterface` para el diagnóstico de rutas, un modo separado que no se puede combinar con `-Port`. [\[1\]](https://learn.microsoft.com/en-us/powershell/module/nettcpip/test-netconnection?view=windowsserver2025-ps)

- TcpTestSuccesed : True: Este PC alcanzó al menos un punto final de internet sobre IPv4. Interpreta ese éxito sólo para el adaptador mostrado en `InterfaceAlias`.
- TcpTestSucceed : Falso: Este punto final no respondió sobre esa ruta. Podría ser bloqueado en una red administrada o cautiva, por lo que tratar una prueba fallida como una pista. En casa Wi-Fi, comparar otro dispositivo o una conexión por cable. Si la navegación normal funciona, no solucione problemas basados en una sola prueba TCP fallida. Si falla, compare el PC en un punto de acceso a un teléfono de confianza que ha confirmado que tiene Internet móvil. Tenga en cuenta que la prueba de acceso a un punto de acceso puede utilizar datos móviles.

| Lo que muestra la comparación | ¿Dónde buscar a continuación |
| --- | --- |
| El PC funciona en el punto de acceso; otro dispositivo funciona en el Wi-Fi doméstico. | Inspeccione la red doméstica guardada del PC y la concesión DHCP DHCP. El PC todavía puede conectarse en una red diferente. |
| La PC falla en ambos, pero otros dispositivos navegan por esas redes. | Concéntrate en el PC. Empieza con Obtener ayuda y comprueba si el problema afecta a cada aplicación o solo al navegador. |
| Otros dispositivos también fallan en casa; el PC funciona en el punto de acceso. | Pruebe el router principal sobre Ethernet antes de solucionar los problemas del PC. |

## 3. Comparar DNS sin cambiar ninguna configuración

En su propia red doméstica, busque el mismo nombre público dos veces. El primer [nslookup](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) utiliza el servidor DNS predeterminado mostrado en su salida. La segunda consulta Cloudflare en `1.1.1.1` para esa búsqueda solamente. Omitir la segunda consulta en una red administrada que requiere su propio DNS.

[Imagen: 3. Comparar DNS sin cambiar ninguna configuración]

3. Comparar DNS sin cambiar ninguna configuración

```
nslookup www.microsoft.com
nslookup www.microsoft.com 1.1.1.1
```

Ejemplo: La prueba TCP pasa, la primera búsqueda reporta repetidamente la solicitud DNS cronometrada, y la segunda devuelve direcciones. Eso apunta al solucionador configurado o la ruta a él. Comprueba las líneas de servidor y `dirección` antes de hacer un cambio; Servidor: Desconocido por sí solo no es un fallo de DNS si el nombre solicitado resuelve.

Si el PC tiene una entrada DNS manual antigua y tu red doméstica normalmente suministra DNS automáticamente, restaurar Automático (DHCP) bajo asignación de servidor DNS en las propiedades de la red Wi-Fi. Volver a probar la primera búsqueda. Si varios dispositivos fallan a través del mismo solucionador proporcionado por el router, comprueba la configuración DNS del router o pregunte al proveedor antes de cambiar cada dispositivo.

Si ambas consultas resuelven pero sólo falla tu navegador, intenta otro navegador o aplicación. DNS Seguro de un navegador puede utilizar un solucionador diferente de la que se muestra por el comando. Extensiones, proxies, o VPNs también pueden afectar a una aplicación de manera diferente. Comience comparando navegadores, en lugar de cambiar el DNS del router para todos. Si la segunda búsqueda se multiplica, la red puede bloquear DNS público directo; que el resultado por sí solo no justifica cambiar el solucionador.

## Si cada dispositivo está desconectado, intenta Ethernet antes de llamar al ISP

Conecta un ordenador a un puerto **LAN** en el router principal, apague el Wi-Fi en ese ordenador y pruebe dos sitios web. Si se cargan, el router todavía tiene una ruta de Internet. Reconectar cerca del router principal y, si el router o la aplicación muestra el nodo de malla conectado, confirmar que está probando la unidad principal en lugar del extensor que sigue cayendo.

Si Ethernet falla también, utilice los datos móviles para comprobar la página de interrupción del proveedor. En tu router, busque el estado de Internet o WAN, y comprueba el cable WAN si tiene un módem o fibra ONT separado. Una dirección WAN privada puede ser normal detrás de otro router o en la red compartida de un proveedor. Un estado WAN de desconectado, o ninguna dirección WAN en una conexión que normalmente tiene uno, es evidencia más fuerte.

Reinicia el equipo utilizando las instrucciones del proveedor. Con un módem y router separados, encienda primero el módem. Verifica: Espere a que el indicador de Internet/línea del módem alcance su estado normal de equilibrio, como lo describe el proveedor, antes de encender el router de nuevo. Una vez que el router informe de tu conexión WAN está arriba, vuelva a probar los mismos dos sitios web de Ethernet y Wi-Fi. Si ambas conexiones todavía fallan, dé soporte a la hora de inicio de la interrupción, el resultado de la prueba por cable, y el estado WAN. No reestablezca el equipo de fábrica.

## Si los sitios web funcionan pero Windows todavía dice “No Internet”

Consultar una página de inicio de sesión o términos en el hotel o Wi-Fi público. Usa el nombre de la red y las instrucciones de inicio de sesión proporcionadas por el lugar. De lo contrario, probar otro navegador y un par de sitios no relacionados; si funcionan, la advertencia puede reflejar una sonda de conectividad de Windows fallida en lugar de un apagón. [\[1\]](https://learn.microsoft.com/en-us/windows-server/networking/ncsi/ncsi-troubleshooting-guide)

En un PC de trabajo o escuela, enviar el resultado a TI. No deshabilitar la sonda o bypass controles de seguridad para limpiar un icono. En un PC personal que falla en varias redes conocidas, utilizar Obtener ayuda y el solucionador de problemas de red de Windows. Guardar reinicio de red para el último. La ruta de Windows 11 es Configuración → Red e Internet → Configuración de red avanzada → Reinicio de red. Reinstala adaptadores de red y restaura sus valores predeterminados. Tenga la contraseña Wi-Fi a mano, y comprueba lo que necesita para reconectar una VPN o reconstruir un interruptor virtual antes de proceder. No reinicia tu router. [\[1\]](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows)

Guías relacionadas: Encuentre la dirección IP de tu router · Solución de problemas Wi-Fi en Android o iPhone. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/) [\[2\]](https://routeriphub.com/es/howto/wifi-connected-no-internet-android-iphone/)

## FAQs

### ¿Por qué mi teléfono tiene Internet cuando mi PC Windows 11 no?

Si los datos móviles están apagados y tu teléfono puede cargar dos sitios web en el mismo Wi-Fi, la conexión a Internet del router está funcionando para ese teléfono. En el PC, comprueba su dirección Wi-Fi y la puerta de enlace primero. Si están bien, comprueba qué adaptador usaron Windows y si el DNS resuelve.

### ¿Una dirección 169.254 significa que mi proveedor de Internet está caído?

En una red que utiliza DHCP, una dirección de 169.254 IPv4 generalmente apunta a una concesión DHCP IPv4 faltante en la red local. Un router casero todavía puede dar direcciones locales durante un corte de ISP, y algunas redes todavía pueden llevar tráfico IPv6 a pesar de un problema IPv4. Reúnete con Wi-Fi cerca del router principal y compara la puerta de enlace y dirección predeterminada del PC con otro dispositivo conectado.

### ¿Se cambiará a 1.1.1.1 arreglar Wi-Fi sin internet?

Puede ayudar cuando el PC puede llegar a una IP de Internet, pero su resueltor DNS configurado falla. Compare las respuestas de ambos solucionadores primero. Un servidor DNS diferente no le dará al PC una puerta de enlace que falta, restaurar una conexión de banda ancha perdida, o completar un hotel Wi-Fi de inicio de sesión.

## En resumen

Verifica el portal local antes de probar una IP pública. Una prueba TCP exitosa seguida de fallos de búsqueda repetidos hace que el DNS sea un buen próximo control. Un punto final fallido por sí solo no es suficiente para llamarlo un corte. Si dos dispositivos y una conexión por cable fallan, comprueba el estado de WAN y dele a su proveedor esos resultados.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes Microsoft Support, Microsoft Learn, and Cloudflare documentation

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

- [¿Qué significa “No internet, asegurado”?](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/#quick-diagnostic-table)
- [1. Comprueba si el PC puede llegar a tu router](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/#check-gateway)
- [2. Probar una dirección de Internet sin DNS](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/#check-internet-route)
- [3. Comparar DNS sin cambiar ninguna configuración](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/#check-dns)
- [Si cada dispositivo está desconectado, intenta Ethernet antes de llamar al ISP](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/#all-devices-offline)
- [Si los sitios web funcionan pero Windows todavía dice “No Internet”](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/#status-only)
- [FAQs](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/#faqs)
- [En resumen](https://routeriphub.com/es/howto/wifi-connected-no-internet-windows/#bottom-line)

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

- [Install a WiFi Extender →](https://routeriphub.com/es/howto/install-wifi-extender/)
- [Change Tenda WiFi Password →](https://routeriphub.com/es/howto/change-tenda-wifi-password-without-previous-password/)
- [Change Wi-Fi Password →](https://routeriphub.com/es/howto/change-wifi-password/)
