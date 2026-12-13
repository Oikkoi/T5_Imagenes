import numpy as np
import matplotlib.pyplot as plt
from aux import cargar_mat, visualizacion
from scipy.ndimage import gaussian_filter, maximum_filter, binary_erosion
from scipy.signal import fftconvolve
import os


def crear_kernel(N: int, sigma1: float, sigma2: float) -> np.array:
    # Crear cubo
    eje = np.arange(-N//2 + 1, N//2+1)
    dx, dy, dz = np.meshgrid(eje, eje, eje, indexing="ij")
    # crear matriz de radio y de radio del cono
    radio = np.sqrt(dx ** 2 + dy ** 2)
    r_cono = np.abs(dz) / np.sqrt(2)
    d = np.abs(radio - r_cono)
    # crear gaussianos
    g1 = np.exp(-d**2 / (2 * sigma1**2))  # pared cono
    g2 = np.exp(-d**2 / (2 * sigma2**2))  # vecindad generatriz
    # mascara booleana para que solo afecte cerca
    M = (d <= 3 * sigma2)
    # factor alfa
    alfa = (np.sum(M * g1)) / (np.sum(M * g2))
    # Kernel
    K = M * (g1 - alfa * g2)
    return K


def unsharp_masking(vol: np.array, sigma: float, percentil: int):
    mascara_interior = binary_erosion(vol != 0, iterations=10)
    gauss = gaussian_filter(vol, sigma=sigma)
    alta_frecuencia = np.abs(vol - gauss) * mascara_interior
    umbral = np.percentile(alta_frecuencia, percentil)
    alta_frecuencia[alta_frecuencia < umbral] = 0.0
    return alta_frecuencia


def acumulador(vol_procesado: np.array, kernel):
    return fftconvolve(vol_procesado, kernel, mode="same")


def detectar_vertices(acum: np.array, radio_exclusion: int) -> list[tuple[int, int, int]]:
    n_picos = 5  # Por si se prueba con más artefactos
    vecindad = 2*radio_exclusion + 1
    max_local = maximum_filter(acum, size=vecindad)
    es_peak = (acum == max_local) & (acum > 0)

    coords = np.argwhere(es_peak)
    valores = acum[es_peak]
    indices_ordenados = np.argsort(valores)[::-1]
    mejores_coords = coords[indices_ordenados[:n_picos]]

    vertices = []
    for x, y, z in mejores_coords:
        vertices.append((int(x), int(y), int(z)))
    return vertices


if __name__ == "__main__":
    # variables
    sigma_procesado = 1
    percentil_procesado = 85

    N_kernel = 51
    sigma_gauss1 = 1
    sigma_gauss2 = 2

    radio_ex = 15

    vol = cargar_mat()
    vol_procesado = unsharp_masking(
        vol, sigma=sigma_procesado, percentil=percentil_procesado)
    kernel = crear_kernel(N=N_kernel, sigma1=sigma_gauss1, sigma2=sigma_gauss2)
    acum = acumulador(vol_procesado, kernel)
    vertices = detectar_vertices(acum, radio_ex)

    carpeta_salida = os.path.join(os.path.dirname(__file__), "Vertices")
    os.makedirs(carpeta_salida, exist_ok=True)
    archivo = os.path.join(carpeta_salida, "puntos.txt")

    carpeta_salida = os.path.join(os.path.dirname(__file__), "Vertices")
    os.makedirs(carpeta_salida, exist_ok=True)
    archivo = os.path.join(carpeta_salida, "puntos.txt")

    with open(archivo, "w", encoding="utf-8") as file:
        for idx, (x0, y0, z0) in enumerate(vertices, start=1):
            linea = f"Vértice {idx}: ({x0}, {y0}, {z0})"
            print(linea)
            print(linea, file=file)

    for x0, y0, z0 in vertices:
        visualizacion(vol, corte_z=z0, corte_y=y0, mostrar=False)

    print(f"Resultados añadidos a {carpeta_salida}")
