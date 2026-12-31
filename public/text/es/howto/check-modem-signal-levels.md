# Cómo comprobar los niveles de señal del módem

Canonical HTML: https://routeriphub.com/es/howto/check-modem-signal-levels/

Wi-Fi y redes mesh 6 min de lectura • [Todas las guías](https://routeriphub.com/es/howto/)


[Imagen: Cómo comprobar los niveles de señal del módem]

Abre [192.168.100.1](https://routeriphub.com/es/ip/192-168-100-1/) desde tu red doméstica si el módem de cable utiliza esa dirección. Busque **Conexión** o Conexión de cable. Ahorre la potencia de corriente descendente, la relación señal-ruido y la potencia de corriente ascendente antes de reiniciar cualquier cosa. Compare cada lectura con los límites de tu módem exacto.

## Encontrar la tabla de señales

[Imagen: Cómo comprobar los niveles de señal del módem]

1. Comprueba el modelo en la caja conectada al cable coaxial. Comience en la red principal de la casa si tu módem admite el acceso a través de un router.
2. Escriba la dirección del manual del módem en el navegador. En un NETGEAR CM1000 o ARRIS SB8200, comience con `http://192.168.100.1`.
3. Verifica el modelo antes de introducir credenciales. Si ve una página inesperada o una advertencia de certificado, confirme primero el método de conexión con el fabricante.
4. En el CM1000, seleccione **Conexión** de cable desde la pantalla de inicio BASIC. En el SB8200, busque Conexión. ARRIS documenta que la pantalla de inicio de sesión no está disponible en el firmware anterior a 1.01.009.47; la página Conexión se abre en su lugar. [\[1\]](https://kb.netgear.com/30007/)

Una tabla con identificadores de canal y frecuencias es la pantalla que desea. Si sólo ve nombres de Wi-Fi o una lista de teléfonos, es posible que haya abierto la configuración del router en su lugar. [\[1\]](https://routeriphub.com/es/howto/access-my-router-settings-page/)

ARRIS recomienda una conexión Ethernet directa al SB8200 cuando se comprueban los niveles de señal. Si el módem está detrás de un router separado y la página no se abre, siga los pasos de acceso al módem de cable antes de perturbar la conexión del hogar. [\[1\]](https://routeriphub.com/es/howto/access-cable-modem-behind-router/)

## Lo que las lecturas te dicen

| Campo | Unidad | Qué grabar |
| --- | --- | --- |
| Energía de corriente descendente | dBmV | El nivel que llega al módem para cada canal, incluyendo cualquier signo menos |
| SNR, o relación señal-ruido | dB | La calidad de la señal en ese mismo canal |
| Energía de corriente ascendente | dBmV | El nivel que el módem transmite hacia el proveedor |
| Bloquear estado | Bloqueado o desbloqueado | ¿Qué canales están en uso y qué cambios durante un corte? |

Mantenga las columnas de modulación y frecuencia en su captura de pantalla. Una lectura SNR por sí sola puede ser imposible de juzgar. Si el módem lista DOCSIS 3.1 OFDM u OFDMA por separado, retenga esas filas pero no aplique los límites convencionales de QAM a continuación.

## Cómo leer un ejemplo de ARRIS SB8200

[Imagen: Cómo comprobar los niveles de señal del módem]

La gráfica de señales ARRIS SB8200 enumera la potencia descendente de −15 a +15 dBmV. Para un canal de 256-QAM aguas abajo, comprueba la potencia y SNR juntos: el SNR mínimo listado es 30 dB por encima de −6 dBmV y 33 dB por debajo de −6 DBmV, dentro de ese rango de potencia. A exactamente 6 dBmV el rango del fabricante se superpone; pregunte al proveedor sobre una lectura bordeline. Para 64-QAM el gráfico da un SNR mínimo de 23,5 dB. [\[1\]](https://arris.my.salesforce-sites.com/consumers/articles/knowledge/SB8200-Cable-Signal-Levels)

Estas cifras son para los canales convencionales de QAM de la SB8200; el gráfico de soporte no especifica revisiones de hardware separadas. Verifica la guía para su propio modelo y tipo de canal. Los valores de la siguiente tabla son ejemplos trabajados, no mediciones de un dispositivo.

| Ejemplo de canal 256-QAM | RL mínimo de ARRIS | Cómo se compara |
| --- | --- | --- |
| Potencia +2 dBmV, SNR 31 dB | 30 dB | Dentro del intervalo indicado |
| Potencia −10 dBmV, SNR 31 dB | 33 dB | Debajo del mínimo indicado |

Ambas filas muestran 31 dB. Si sólo copia la columna SNR, no se sabe por qué el segundo canal merece atención. Lea cada canal a través de antes de buscar un patrón en la página.

### ¿Qué hay de la energía aguas arriba?

Cuenta primero los canales SC-QAM activos. ARRIS da estos rangos para el SB8200 en el mismo gráfico.

| Canales activos de SC-QAM | Energía de transmisión por canal |
| --- | --- |
| Uno | 45–61 dBmV |
| Dos | 45–54 dBmV |
| Tres o más | 45–51 dBmV |

Por ejemplo, 53 dBmV se encuentra dentro del rango de dos canales y excede el rango de tres o más. Pregunte a su proveedor cómo interpretar una conexión SC-QAM y OFDMA mixtas. La tabla por sí sola no puede decirle qué canales debe tener su servicio.

## Capturar el próximo abandono

Guarda una captura de pantalla mientras la conexión funciona. Refresca la página del módem al menos dos veces para ver si las lecturas varían. Si el servicio cae, anota el tiempo y captura las mismas filas de nuevo. Coincide con la frecuencia y el ID del canal en caso de que el módem se haya reconectado en diferentes canales.

Si la página muestra contadores de errores, registre cuánto aumentan durante el mismo tiempo. Un total recogido durante semanas es difícil de comparar con uno recogido justo después de un reinicio.

Comprueba si un dispositivo con cable perdió servicio también. Si toda la casa se desconecta, comprueba el tiempo de funcionamiento del router y guarde cualquier entrada de registro de módem cerca del apagón. Oculte los números de serie, direcciones MAC y IPs públicas antes de compartir las capturas de pantalla públicamente. [\[1\]](https://routeriphub.com/es/howto/router-keeps-restarting/)

Si varias lecturas están fuera de los límites o canales documentados de su modelo desaparecen repetidamente, envíe las filas afectadas y marcas de tiempo de corte a su proveedor de cable. Una captura de pantalla no puede establecer dónde está la falla de línea. Evite un reset de fábrica solo para leer la tabla de señales; puede interrumpir el servicio y definir ajustes claros o historial de diagnóstico útil.

## Preguntas frecuentes

### ¿La señal del módem es la misma que la fuerza Wi-Fi?

El módem mide la conexión de cable desde el proveedor. Las barras Wi-Fi muestran la conexión inalámbrica entre el dispositivo y un punto de acceso cercano. Si la cocina de TV se tampones mientras un ordenador con cable fluye normalmente, prueba Wi-Fi cerca del televisor antes de cambiar las conexiones coaxiales.

### ¿Las buenas lecturas descartan una falla de cable?

Una lectura tomada después de la recuperación del servicio puede perderse un breve fallo. Dé a su proveedor el tiempo de interrupción y pregunte si sus registros muestran una pérdida de señal o una reconexión del módem. Si sólo una habitación distante tiene problemas, compare Wi-Fi cerca del router antes de asumir que la línea de cable es la falla.

### ¿Debo restablecer el módem cuando las lecturas están fuera del rango?

Primero registre la tabla de señales. Comprueba las instrucciones de soporte del modelo y busque un corte de servicio. Un reinicio puede restaurar la conexión, pero un reinicio de fábrica es un paso diferente y puede interrumpir el servicio o borrar los ajustes. Póngase en contacto con el proveedor de cable si las lecturas permanecen fuera del rango documentado.

*Referencia independiente RouterIPHub. Basado en la documentación de soporte de cable-modem de ARRIS SB8200 y NETGEAR comprobada el 27 de diciembre de 2026. Los ejemplos trabajados son hipotéticos; no se reclaman resultados de prueba o medición.*

*Las fotos son guías visuales generadas para los pasos documentados.*

VB

Propietario del sitio [Vikas Behl](https://routeriphub.com/authors/vikas-behl/) Más de 12 años de experiencia

Ingeniero sénior de soporte técnico y redes

Fuentes ARRIS and NETGEAR support documentation

Actualizado 27 dic 2026

### Directorios de puertas de enlace y subredes

Consulta las guías de acceso y diagnóstico de las principales subredes privadas RFC 1918:

[192.168.1.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-1/)[192.168.0.1 · Acceso al router →](https://routeriphub.com/es/ip/192-168-0-1/)[10.0.0.1 · Acceso al router →](https://routeriphub.com/es/ip/10-0-0-1/)[192.168.1.254 · Acceso al router →](https://routeriphub.com/es/ip/192-168-1-254/)[Directorio de IP de puertas de enlace →](https://routeriphub.com/es/ip/)

### Portales de fabricantes de routers

Consulta las credenciales de fábrica, las guías de configuración y los modelos por marca:

[Routers Netgear →](https://routeriphub.com/brands/netgear/)[Routers TP-Link →](https://routeriphub.com/brands/tp-link/)[Routers ASUS →](https://routeriphub.com/brands/asus/)[Routers Linksys →](https://routeriphub.com/brands/linksys/)[Routers Cisco →](https://routeriphub.com/brands/cisco/)[Routers D-Link →](https://routeriphub.com/brands/d-link/)[Todas las marcas →](https://routeriphub.com/brands/)

### Herramientas gratuitas de diagnóstico de redes

[Detectar puerta de enlace →](https://routeriphub.com/tools/detect-gateway/)[Calculadora de subredes →](https://routeriphub.com/tools/subnet-calculator/)[Generador de códigos QR para Wi-Fi →](https://routeriphub.com/tools/wifi-qr-code/)[Encontrar la IP del router →](https://routeriphub.com/es/howto/find-router-ip/)

### Índice de contenidos

- [Encontrar la tabla de señales](https://routeriphub.com/es/howto/check-modem-signal-levels/#find-the-signal-table)
- [Lo que las lecturas te dicen](https://routeriphub.com/es/howto/check-modem-signal-levels/#what-the-readings-tell-you)
- [Cómo leer un ejemplo de ARRIS SB8200](https://routeriphub.com/es/howto/check-modem-signal-levels/#how-to-read-an-arris-sb8200-example)
- [Capturar el próximo abandono](https://routeriphub.com/es/howto/check-modem-signal-levels/#capture-the-next-dropout)
- [Preguntas frecuentes](https://routeriphub.com/es/howto/check-modem-signal-levels/#frequently-asked-questions)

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

- [Qué hacer si Roku no se conecta al Wi-Fi del hotel →](https://routeriphub.com/es/howto/roku-wont-connect-hotel-wifi/)
- [Cómo recuperar el acceso a Internet con una eSIM de viaje conectada →](https://routeriphub.com/es/howto/travel-esim-connected-no-internet/)
- [Qué hacer si el punto de acceso de Android no da acceso a Internet →](https://routeriphub.com/es/howto/android-hotspot-connected-no-internet/)
