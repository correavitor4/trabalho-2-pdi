import numpy as np

def realce(image: np.array, mask: np.array) -> np.array:
    """
    Aplica realce a uma imagem utilizando uma máscara.

    :param image: Imagem de entrada (2D numpy array).
    :param mask: Máscara de realce (2D numpy array).
    :return: Imagem realçada.
    """
    
    if mask.shape[0] % 2 == 0 or mask.shape[1] % 2 == 0:
        raise ValueError("O tamanho da máscara deve ser ímpar em ambas as dimensões.")
    
    border_limit = mask.shape[0] // 2

    image_height, image_width = image.shape

    res = np.zeros_like(image, dtype=np.int32)

    for i in range(border_limit, image_height - border_limit):
        for j in range(border_limit, image_width - border_limit):
            # Extrai a região do kernel
            kernel_region = image[i - border_limit:i + border_limit + 1, j - border_limit:j + border_limit + 1]
            # Calcula o produto ponto e atribui ao pixel correspondente
            res[i, j] = np.sum(kernel_region * mask)
    
    return res.astype(image.dtype)