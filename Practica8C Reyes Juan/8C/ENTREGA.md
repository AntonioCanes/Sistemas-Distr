# Práctica 8C — Descripción de funcionamiento y configuración

## Texto de funcionamiento para la entrega

Se desarrolló un servidor REST en Python que expone las operaciones `Pagar(numero_tarjeta, monto, nombre, codigo_CVV)` y `Comprar(id_producto, precio, numero_productos, total)` mediante solicitudes HTTP POST con cuerpos JSON. Cada operación devuelve un booleano JSON: `true` si se aprueba y `false` si se rechaza. El cliente de escritorio, construido con Tkinter, permite capturar los parámetros, enviar las solicitudes y mostrar los mensajes exigidos por la práctica junto con un historial de resultados.

La operación Pagar valida la tarjeta ficticia 123456789, el titular Juan Perez y el CVV 456. Si el saldo es suficiente, descuenta el monto y devuelve `true`. La operación Comprar comprueba que exista el producto 101 con precio unitario de 250, que la cantidad sea positiva, que el total coincida con precio por cantidad y que haya existencias suficientes. Cuando se aprueba, descuenta las unidades y devuelve `true`. Los rechazos conservan el estado. Los importes se manejan con precisión decimal y las modificaciones de saldo e inventario están protegidas frente a solicitudes simultáneas.

Para reproducir los dos resultados, la simulación se inicia con saldo de 1500 y cinco unidades del producto. Así, `Pagar(123456789, 1000, "Juan Perez", 456)` produce `true` y “TRANSACCIÓN EXITOSA”; `Comprar(101, 250, 4, 1000)` produce `true` y “COMPRA EXITOSA”. Al repetir las mismas llamadas, el saldo de 500 y la unidad restante causan `false`, con los mensajes “FALLÓ LA TRANSACCIÓN” y “FALLÓ LA COMPRA”. Estos datos iniciales son una decisión de implementación, ya que la guía no fija saldo ni inventario.

Para configurar el proyecto se requiere Python 3.6.9 o superior y Tkinter. Primero se ejecuta `python3 servidor.py` y después, en otra terminal del escritorio, `python3 cliente.py`. El servidor escucha en `http://127.0.0.1:8080`; el puerto puede cambiarse con `--puerto` y la URL se configura en el formulario del cliente. No se requieren dependencias de pip ni base de datos. Los datos permanecen en memoria y se restauran al reiniciar el servidor. En Windows se puede utilizar `py -3` en lugar de `python3`.

## Obtener las capturas reales

1. Abre dos terminales en la carpeta del proyecto. Inicia el servidor desde cero en la primera y el cliente en la segunda. No ejecutes `verificar.py` ni curl sobre esa misma instancia antes de las capturas.
2. Coloca la ventana del cliente y la terminal del servidor una junto a la otra. Mantén visibles el título del cliente, la URL, los ocho valores de los formularios y el historial. En la terminal debe verse la dirección del servicio.
3. En el cliente pulsa **Pagar** una vez y espera su respuesta. Después pulsa **Comprar** una vez. Comprueba que aparezcan “TRANSACCIÓN EXITOSA” y “COMPRA EXITOSA”, ambos booleanos `true` en el historial y ambas operaciones con `true` en el servidor.
4. Usa la herramienta de captura de tu sistema y guarda una captura real como `evidencias/01-exitos-cliente-servidor.png`. Si las dos ventanas no caben con texto legible, usa capturas separadas del cliente y servidor.
5. Sin reiniciar el servidor, vuelve a pulsar **Pagar** y **Comprar**, esperando cada respuesta. Deben aparecer “FALLÓ LA TRANSACCIÓN” y “FALLÓ LA COMPRA”, con `false` en el historial y en la terminal del servidor.
6. Guarda `evidencias/02-rechazos-cliente-servidor.png`. Revisa que ninguna ventana tape los resultados. En Windows puedes usar Win+Mayús+S; en macOS, Cmd+Mayús+4; en Linux, la herramienta de capturas de tu escritorio.
7. Si ya consumiste saldo o inventario por accidente, reinicia el servidor y vuelve a abrir el cliente para tener un historial limpio. Repite desde el paso 2.

No se suministran capturas simuladas. Los registros de texto incluidos son evidencia de pruebas HTTP automatizadas; se incluyen dos capturas del cliente gráfico. Para documentar también el servidor, sigue los pasos anteriores.

## Repositorio de GitHub y entrega

El código completo está preparado para subirlo a un repositorio. No se ha creado ni publicado un repositorio remoto como parte de este paquete.

1. Crea en GitHub un repositorio llamado, por ejemplo, `practica-8c-web-services`, con la visibilidad que requiera tu clase. Verifica que el docente pueda acceder.
2. Sube todos los archivos del proyecto y las capturas reales. Puedes usar **Add file → Upload files** en GitHub o Git desde la carpeta del proyecto.
3. Si usas Git, ejecuta `git init`, `git add .`, `git commit -m "Completa práctica 8C"` y `git branch -M main`. Agrega como remoto la URL exacta que te muestre GitHub con `git remote add origin URL_DEL_REPOSITORIO` y después `git push -u origin main`.
4. Abre el repositorio en GitHub y comprueba que estén el servidor, el cliente, README, esta descripción y las capturas. Copia la URL real del repositorio para la entrega; no entregues el texto `URL_DEL_REPOSITORIO`.
5. Adjunta las capturas y esta descripción en la plataforma de tu clase, junto con la URL del repositorio. Si la plataforma exige un único informe, pega el texto de funcionamiento e inserta las imágenes reales con sus pies de figura.

Pendientes personales antes de enviar: agregar nombre, matrícula y grupo si los pide tu curso; tomar las capturas reales; publicar y verificar el enlace de GitHub; enviar en la plataforma antes del vencimiento de hoy, 18 de diciembre de 2026.
