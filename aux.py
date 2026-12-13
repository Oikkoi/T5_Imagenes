import numpy as np
from scipy import io, ndimage
import matplotlib.pyplot as plt
import os


def cargar_mat(archivo: str = "tarea5.mat"):
    if not os.path.isfile(archivo):
        raise ValueError(f"No hay ningún archivo {archivo}")
    mat_dict = io.loadmat(archivo)
    mat_array = np.asarray(mat_dict["example"], dtype=np.float64)
    return mat_array


def visualizacion(
    vol: np.ndarray, corte_z: int, corte_y: int, mostrar: bool = False
) -> None:
    suave = ndimage.gaussian_filter(vol, sigma=1.0)
    gx = ndimage.sobel(suave, axis=0)
    gy = ndimage.sobel(suave, axis=1)
    gz = ndimage.sobel(suave, axis=2)
    grad = np.sqrt(gx**2 + gy**2 + gz**2)

    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    ax[0].imshow(vol[:, :, corte_z], cmap="gray")
    ax[0].set_title(f"Original XY (z={corte_z})")
    ax[1].imshow(grad[:, corte_y, :].T, cmap="hot", origin="lower")
    ax[1].set_title(f"Gradiente XZ (y={corte_y})")
    plt.tight_layout()

    dir_ruta = os.path.join(os.path.dirname(__file__), "Vertices")
    os.makedirs(dir_ruta, exist_ok=True)
    file_name = f"resultado_z{corte_z}_y{corte_y}.png"
    ruta = os.path.join(dir_ruta, file_name)

    plt.savefig(ruta, dpi=200, bbox_inches="tight")
    if mostrar:
        plt.show()
    else:
        plt.close(fig)


if __name__ == "__main__":
    vol = cargar_mat()
    print(vol.shape)
