# Compatibilidad con Python 3.6.9

En Linux con Python 3.6.9 y Tk 8.6 se probaron los botones Pagar y Comprar dos veces con el servidor local. Los cuatro resultados coincidieron con la guía. También pasaron los cuatro casos de verificar.py y las 12 pruebas de integración. Consulta [el registro](python-3.6.9.txt).

## Verificación anterior


Fecha: 18 de diciembre de 2026. Entorno: Linux, Python 3.14.10, Tk 9.0.

- `pruebas-automatizadas.txt`: 12 pruebas de integración aprobadas, con conexiones HTTP reales sobre loopback y un estado nuevo por prueba.
- `casos-guia.txt`: ejecución de `verificar.py` contra un servidor local nuevo; los cuatro resultados fueron `true`, `true`, `false`, `false`.
- `servidor-verificacion.txt`: registro del servidor correspondiente a esos cuatro casos. El puerto se asignó dinámicamente durante la prueba; el proyecto manual utiliza 8080 de forma predeterminada.
- `cliente-escritorio.txt`: se abrió una ventana Tkinter real y se ejercitaron los formularios con los datos iniciales, la llamada HTTP en segundo plano y la actualización del historial. Los cuatro mensajes coincidieron con la guía.

Los registros proceden de ejecuciones reales. Se capturó el cliente naranja durante una prueba en un puerto temporal. Falta la captura de la terminal del servidor y la publicación en GitHub. Sigue `ENTREGA.md` para obtener las imágenes reales y completar esos elementos de la entrega.
