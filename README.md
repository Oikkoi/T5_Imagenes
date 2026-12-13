# T5

## Convenciones usadas:
Los ejes (X, Y, Z) son respectivamente los ejes (0, 1, 2) entregados por `(tarea5.mat)["example"]` al cargarlos. Durante todo el código se tratan como zero-based 
## Ejecución:
Para obtener los resultados (y figuras usadas en el informe) puede ejecutarse `main.py` desde la terminal (ubicada en `T5_Imagenes/`) con 
```bash
python main.py
```
o ejecutando desde el IDE de su preferencia

En particular, la imagen encontrada en la portada fue producida ejecutando 
```bash
python aux.py
```
de la misma forma que `main.py`
### Requisitos de ejecución:
Para la correcta ejecución de `main.py`, se asume la existencia del archivo `tarea5.mat` dentro de `T5_Imagenes/`
## Dependencias:
Para instalar las dependencias del código, ejecutar
```bash
pip install -r requirements.txt
```
Para el desarrollo y testeo del código se usó Python 3.14.10
## Resultados:
Los resultados se guardan en la carpeta `T5_Imagenes/Vertices/` que se crea durante la ejecución de `main.py`. Los resultados se guardan en 6 archivos:
* `puntos.txt`: Contiene la posición de los 5 vértices, en formato (x0, y0, z0)
* 5 imágenes de nombre: `resultado_z{z0}_y{y0}.png`, donde z0 e y0 son los pares (z0, y0) de los 5 vértices. La imagen contiene dos cortes del volumen QSM: El izquierdo es un corte horizontal (muestra el plano XY en z=z0) del volumen, el derecho es un corte vertical (muestra el plano XZ en y=y0) de la magnitud del gradiente del volumen