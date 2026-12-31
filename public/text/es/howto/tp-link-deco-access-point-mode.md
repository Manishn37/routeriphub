# Cómo configurar TP-Link Deco como punto de acceso

Canonical HTML: https://routeriphub.com/es/howto/tp-link-deco-access-point-mode/

Wi-Fi y redes mesh 7 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


Respuesta rápida

Utilice TP-Link Deco en modo Punto de acceso si tu router existente seguirá administrando la red doméstica. Conecta el Deco principal a ese router por Ethernet, confirme que el router asigna direcciones IP, y luego elija Más → Avanzado → Modo de operación → Punto de acceso. Guardar y dejar que Deco reinicia.

[Imagen: En el modo Punto de acceso, el router existente gestiona la red y el principal Deco proporciona cobertura de malla.]

En el modo Punto de acceso, el router existente gestiona la red y el principal Deco proporciona cobertura de malla.

## ¿Qué caja debería ser el router?

Mira en qué se conecta el principal Deco. Una pasarela de proveedores puede actuar como módem y un router en una caja. Si esa puerta de enlace y Deco traducen las direcciones IPv4 de tus dispositivos domésticos, el tráfico pasa a través de dos capas de traducción de direcciones de red, o NAT doble.

La navegación por la web puede funcionar perfectamente de esta manera. Los problemas son más notables con algunos juegos o servicios que necesitan conexiones entrantes. Cambiar modos únicamente para mejorar la débil Wi-Fi en un dormitorio es poco probable que ayude.

| ¿Qué está conectado con el Deco principal? | Configuración recomendada |
| --- | --- |
| Un gateway o router que ya asigna direcciones y gestiona su hogar | Mantenlo enrutando y coloca Deco en modo Punto de Acceso. |
| Un módem independiente o terminal de fibra sin router detrás de él | Mantenga Deco en modo Router si es el único router. |
| Una puerta de enlace del proveedor ya en modo puente | Deja el enrutamiento Deco a menos que otro router asuma ese papel. |
| Necesita los controles parentales de Deco o el reenvío de puertos | Considere mantener Deco como el router. Pregúntele primero al proveedor sobre las opciones de puente compatibles. |

No ponga ambas cajas en modo puente o punto de acceso. Mantenga una caja a cargo de enrutamiento y asignación de direcciones. Si no está seguro de qué dispositivo hace eso hoy, marque la configuración de la puerta de enlace del proveedor o pregunte al proveedor antes de cambiar cualquiera de los dos cuadros. Para otras marcas de routers, consulte nuestra guía de puntos de acceso de dos rutas. [\[1\]](https://routeriphub.com/es/howto/two-routers-access-point-mode/)

## ¿Qué cambia cuando Deco se convierte en un punto de acceso?

Tu router existente se convierte en el lugar para administrar direcciones IP y reglas de Internet. Deco continúa proporcionando malla Wi-Fi. La comparación de funciones de TP-Link lista los controles que dependen del modo de operación. [\[1\]](https://www.tp-link.com/uk/support/faq/2399/)

| Tarea | Dónde manejarlo después del interruptor |
| --- | --- |
| Cambiar el nombre o contraseña de Deco Wi-Fi | Aplicación Deco |
| Asignar una dirección fija a una impresora | Reservas DHCP de router existentes |
| Gestionar el transporte por puerto, los controles parentales o las prioridades de tráfico | router existente, si es compatible con esas características |
| Comprueba las unidades Deco, actualiza el firmware o gestione los ajustes de itinerancia compatibles | Aplicación Deco |

Anote cualquier reserva de direcciones o reglas de las que dependa. No se moverán automáticamente a un router diferente. Una impresora configurada con una dirección manual en la red antigua puede necesitar atención incluso si su contraseña Wi-Fi no ha cambiado.

[Imagen: Utilice un puerto LAN en el router existente para el enlace Ethernet principal de Deco; comprueba las etiquetas de puerto en su propio router.]

Utilice un puerto LAN en el router existente para el enlace Ethernet principal de Deco; comprueba las etiquetas de puerto en su propio router.

## Conecta el Deco principal y cambia el modo

Mantenga el cable desde tu router hasta el principal Deco conectado después de la configuración. El satélite puede utilizar Wi-Fi.

1. Utilice un puerto LAN en el router existente para el cable Ethernet al Deco principal. Deje ese cable en su lugar. El Deco principal no puede utilizar el Wi-Fi del router como tu conexión a Internet en esta configuración.
2. Confirme que el servidor DHCP del router existente está activado. Este es el servicio que entrega direcciones. Si está instalando un nuevo kit, complete la configuración inicial en la aplicación Deco primero.
3. Actualizar la aplicación y comprobar Más → Sistema → Actualizar Deco. Terminar cualquier actualización antes de cambiar de modo. Elija un momento en que un breve corte no interrumpirá una llamada.
4. Conecta tu teléfono a Deco Wi-Fi. Abre Más → Avanzado → Modo de operación, seleccione Punto de acceso, toque Guardar y confirme Reinicio.
5. Cuando las unidades se reconecten, reabra el modo Operación. Ahora debe mostrar el Punto de Acceso. Reúnase al Wi-Fi en un teléfono o portátil para que solicite ajustes de red nuevos.

La guía de configuración de TP-Link utiliza una X60. Las etiquetas pueden variar según el modelo. Los satélites pueden utilizar enlaces inalámbricos o Ethernet. En modo AP, un satélite cableado también puede conectarse a la LAN del router existente. Utilice una ruta por unidad cableada y evite bucles de cable. Vea nuestra guía de backhaul Deco Ethernet para comprobaciones de conexión. [\[1\]](https://www.tp-link.com/us/support/faq/1842/) [\[2\]](https://routeriphub.com/es/howto/tp-link-deco-ethernet-backhaul/)

## Verificar que Deco detuvo el enrutamiento

Encuentre la puerta de enlace predeterminada en un dispositivo que utilice Deco Wi-Fi. Compárela con la dirección LAN del router que mantuvo. A continuación, abre la lista de dispositivos del router y busque el teléfono o portátil que acaba de reconectar. [\[1\]](https://routeriphub.com/es/howto/find-router-ip/)

Aquí hay un ejemplo trabajado. Antes del cambio, el teléfono usó [192.168.68.1](https://routeriphub.com/es/ip/192-168-68-1/) como su puerta de enlace Deco. Después, el teléfono utiliza el router proveedor en [192.168.1.1](https://routeriphub.com/es/ip/192-168-1-1/). Deco mismo puede tener ahora una dirección asignada por ese router. Sus números pueden diferir, y el valor de la puerta de enlace identifica el router, no necesariamente su Deco.

| Después de reiniciar | Qué comprobar |
| --- | --- |
| El teléfono se une a Wi-Fi pero no recibe dirección utilizable | Confirme que DHCP está activo en el router existente y comprueba la alimentación de cable Deco. |
| Internet funciona pero la vieja dirección Deco no se abrirá | Encuentre la dirección actual del punto de acceso en la lista de clientes del router. En algunos modelos Deco, la gestión del navegador está limitada o no está disponible; utilice la aplicación. [\[1\]](https://routeriphub.com/es/howto/access-router-in-access-point-mode/) |
| Una impresora desaparece | Comprueba su nueva dirección y actualiza la entrada de impresora guardada en el ordenador si es necesario. |

[Imagen: Después de cambiar los modos, vuelva a conectar dispositivos y comprueba los servicios locales como la impresión.]

Después de cambiar los modos, vuelva a conectar dispositivos y comprueba los servicios locales como la impresión.

## Preguntas frecuentes

### ¿Por qué una consola sigue reportando doble NAT?

El modo AP elimina la capa de enrutamiento de Deco. Su proveedor puede seguir utilizando NAT de grado de operador, o otro router puede ser ascendente. Pregúntele al proveedor si su gateway recibe una dirección IPv4 pública. Las comprobaciones de la dirección WAN de TP-Link explican por qué algunas conexiones entrantes siguen fallando. Una dirección privada de WAN por sí sola no le dice qué capa posee. [\[1\]](https://www.tp-link.com/us/support/faq/785/)

### ¿Puedo conservar mi antiguo nombre de Wi-Fi?

Sí. Si deja el Wi-Fi del proveedor encendido con el mismo nombre, puede ser difícil saber qué sistema se unió tu teléfono. Mientras que comprueba la configuración, utilice nombres distintos o verifica que el teléfono aparece como un cliente conectado en la aplicación Deco.

### ¿Cómo puedo volver a cambiar?

Si necesita que Deco reanude el enrutamiento, vuelva al modo Operación, seleccione Router y revise el cableado antes de reconectar los satélites. En modo router, mantenga satélites cableados aguas abajo del Deco principal. Los diagramas Ethernet de TP-Link muestran la diferencia. Confirme que el router previsto está suministrando su dirección de gateway. [\[1\]](https://www.tp-link.com/us/support/faq/1794/)

## Cómo comprobamos esta guía

Comprobamos el cambio de modo, las diferencias de características y los diseños Ethernet en las guías de configuración de TP-Link. Los valores de la dirección son un ejemplo trabajado, no una prueba de dispositivo. No realizamos pruebas de hardware prácticas.

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes TP-Link support documentation

Actualizado 30 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

[Consultar todas las soluciones de TP-Link Deco por síntoma (en inglés)](https://routeriphub.com/howto/tp-link-deco-troubleshooting/)

### Índice de contenidos

- [¿Qué caja debería ser el router?](https://routeriphub.com/es/howto/tp-link-deco-access-point-mode/#which-box-should-be-the-router)
- [¿Qué cambia cuando Deco se convierte en un punto de acceso?](https://routeriphub.com/es/howto/tp-link-deco-access-point-mode/#what-changes-when-deco-becomes-an-access-point)
- [Conecta el Deco principal y cambia el modo](https://routeriphub.com/es/howto/tp-link-deco-access-point-mode/#connect-the-main-deco-and-change-the-mode)
- [Verificar que Deco detuvo el enrutamiento](https://routeriphub.com/es/howto/tp-link-deco-access-point-mode/#verify-that-deco-stopped-routing)
- [Preguntas frecuentes](https://routeriphub.com/es/howto/tp-link-deco-access-point-mode/#frequently-asked-questions)
- [Cómo comprobamos esta guía](https://routeriphub.com/es/howto/tp-link-deco-access-point-mode/#how-we-checked-this-guide)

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

- [Qué hacer si tu TP-Link Deco se reinicia solo →](https://routeriphub.com/es/howto/tp-link-deco-keeps-restarting/)
- [Cómo conectar dispositivos inteligentes de 2,4 GHz a TP-Link Deco →](https://routeriphub.com/es/howto/connect-2-4-ghz-smart-devices-tp-link-deco/)
- [Cómo mejorar la velocidad de tu TP-Link Deco →](https://routeriphub.com/es/howto/tp-link-deco-slow-speed/)
