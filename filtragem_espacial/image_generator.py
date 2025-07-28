import numpy as np
import matplotlib.pyplot as plt

# Cria uma imagem preta (0 = preto, 255 = branco)
imagem = np.zeros((256, 256), dtype=np.uint8)

# Adiciona um quadrado branco no centro só para ver algum contraste
imagem[64:192, 64:192] = 255

# Gera ruído do tipo 'sal e pimenta'
def sal_e_pimenta(img, quantidade=0.05):
    saida = np.copy(img)
    num_pixels = int(quantidade * img.size)
    # 'Sal' (brancos)
    coords = [np.random.randint(0, i - 1, num_pixels) for i in img.shape]
    saida[coords] = 255
    # 'Pimenta' (pretos)
    coords = [np.random.randint(0, i - 1, num_pixels) for i in img.shape]
    saida[coords] = 0
    return saida

imagem_com_ruido = sal_e_pimenta(imagem, quantidade=0.10)

plt.figure(figsize=(10,5))
plt.subplot(1,2,1)
plt.title('Original')
plt.imshow(imagem, cmap='gray')
plt.axis('off')

plt.subplot(1,2,2)
plt.title('Com Ruído (sal e pimenta)')
plt.imshow(imagem_com_ruido, cmap='gray')
plt.axis('off')
plt.show()
