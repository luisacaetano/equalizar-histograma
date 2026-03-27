# -*- coding:utf-8 -*-
"""
Equalização de Histograma para Imagem Colorida
Atividade de Visão Computacional
Autor: Luisa Caetano

Para equalizar um histograma de imagem COLORIDA, não podemos equalizar cada canal RGB separadamente,
pois isso alteraria as cores da imagem. A solução é:
1. Converter para um espaço de cor com luminância separada (YCrCb)
2. Equalizar APENAS o canal Y (luminância)
3. Converter de volta para BGR

Usamos as funções PMF e CDF:
- PMF (Probability Mass Function): probabilidade de ocorrência de cada tom
- CDF (Cumulative Distribution Function): soma acumulada das probabilidades
"""

import cv2
import numpy as np
from matplotlib import pyplot as plt

# Carrega a imagem colorida
img = cv2.imread('galo.jpg')
cv2.imshow("Imagem Original", img)
cv2.waitKey(0)

# ============================================
# HISTOGRAMA DA IMAGEM ORIGINAL (RGB)
# ============================================
# Separa os canais BGR
canais = cv2.split(img)
cores = ("b", "g", "r")
nomes = ("Azul", "Verde", "Vermelho")

plt.figure()
plt.title("Histograma Original - Canais RGB")
plt.xlabel("Intensidade")
plt.ylabel("Número de Pixels")

for (canal, cor) in zip(canais, cores):
    hist = cv2.calcHist([canal], [0], None, [256], [0, 256])
    plt.plot(hist, color=cor)
    plt.xlim([0, 256])
plt.legend(nomes)
plt.show()

# ============================================
# EQUALIZAÇÃO DA IMAGEM COLORIDA
# ============================================
print("Aguarde... processando equalização")

# Converte de BGR para YCrCb
# Y = Luminância (brilho)
# Cr, Cb = Crominância (informação de cor)
img_ycrcb = cv2.cvtColor(img, cv2.COLOR_BGR2YCrCb)

# Separa os canais
y, cr, cb = cv2.split(img_ycrcb)

# Mostra canal Y original
cv2.imshow("Canal Y (Luminancia) - Original", y)
cv2.waitKey(0)

# ============================================
# EQUALIZAÇÃO MANUAL DO CANAL Y (usando PMF e CDF)
# ============================================
# Pega dimensões
qtdLinhas = len(y)
qtdColunas = len(y[0])
totalPixels = qtdLinhas * qtdColunas

# Gera histograma do canal Y
hist, bins = np.histogram(y.flatten(), 256, [0, 256])

# CDF - Função Distribuição Acumulada (soma acumulada do histograma)
cdf = hist.cumsum()

# Mostra histograma do canal Y não equalizado
plt.figure()
plt.title("Canal Y - Antes da Equalização")
plt.xlabel("Intensidade")
plt.ylabel("Número de Pixels")
plt.plot(cdf * hist.max() / cdf.max(), color='b', label='CDF')
plt.hist(y.flatten(), 256, [0, 256], color='r', alpha=0.7, label='Histograma')
plt.xlim([0, 256])
plt.legend()
plt.show()

# ============================================
# APLICA EQUALIZAÇÃO
# ============================================
# Normaliza CDF e aplica equalização
# Fórmula: novo_valor = (CDF - CDF_min) * 255 / (CDF_max - CDF_min)
cdf_m = np.ma.masked_equal(cdf, 0)  # Mascara valores zero
cdf_m = (cdf_m - cdf_m.min()) * 255 / (cdf_m.max() - cdf_m.min())
cdf_equalizado = np.ma.filled(cdf_m, 0).astype('uint8')

# Aplica a transformação no canal Y
y_equalizado = cdf_equalizado[y]

# Mostra canal Y equalizado
cv2.imshow("Canal Y (Luminancia) - Equalizado", y_equalizado)
cv2.waitKey(0)

# ============================================
# RECONSTRUÇÃO DA IMAGEM COLORIDA
# ============================================
# Junta os canais: Y equalizado + Cr + Cb originais
img_ycrcb_eq = cv2.merge((y_equalizado, cr, cb))

# Converte de volta para BGR
img_equalizada = cv2.cvtColor(img_ycrcb_eq, cv2.COLOR_YCrCb2BGR)

# Mostra imagem equalizada
cv2.imshow("Imagem Equalizada", img_equalizada)
cv2.waitKey(0)

# ============================================
# HISTOGRAMA DO CANAL Y EQUALIZADO
# ============================================
hist_eq, bins_eq = np.histogram(y_equalizado.flatten(), 256, [0, 256])
cdf_eq = hist_eq.cumsum()
cdf_normalizado = cdf_eq * hist_eq.max() / cdf_eq.max()

plt.figure()
plt.title("Canal Y - Após Equalização")
plt.xlabel("Intensidade")
plt.ylabel("Número de Pixels")
plt.plot(cdf_normalizado, color='b', label='CDF normalizado')
plt.hist(y_equalizado.flatten(), 256, [0, 256], color='r', alpha=0.7, label='Histograma equalizado')
plt.xlim([0, 256])
plt.legend()
plt.show()

# ============================================
# HISTOGRAMA RGB DA IMAGEM EQUALIZADA
# ============================================
canais_eq = cv2.split(img_equalizada)

plt.figure()
plt.title("Histograma Equalizado - Canais RGB")
plt.xlabel("Intensidade")
plt.ylabel("Número de Pixels")

for (canal, cor) in zip(canais_eq, cores):
    hist = cv2.calcHist([canal], [0], None, [256], [0, 256])
    plt.plot(hist, color=cor)
    plt.xlim([0, 256])
plt.legend(nomes)
plt.show()

# ============================================
# COMPARAÇÃO LADO A LADO
# ============================================
# Coloca imagens uma do lado da outra
comparacao = np.hstack((img, img_equalizada))
cv2.imshow("Comparacao: Original (esq) vs Equalizada (dir)", comparacao)
cv2.waitKey(0)

# ============================================
# SALVA IMAGEM EQUALIZADA
# ============================================
cv2.imwrite("galo_equalizado.jpg", img_equalizada)
print("Imagem equalizada salva como: galo_equalizado.jpg")

# Fecha todas as janelas
cv2.destroyAllWindows()

print("\nProcessamento concluído!")
print("\nExplicação do algoritmo:")
print("=" * 50)
print("""
1. Carregamos a imagem colorida (BGR)
2. Convertemos para espaço de cor YCrCb
   - Y = Luminância (brilho)
   - Cr, Cb = Crominância (cor)
3. Calculamos o histograma do canal Y
4. Calculamos a CDF (soma acumulada)
5. Normalizamos a CDF para [0, 255]
6. Aplicamos a transformação no canal Y
7. Juntamos Y equalizado + Cr + Cb
8. Convertemos de volta para BGR

Por que não equalizar RGB diretamente?
- Equalizar cada canal separadamente alteraria
  a proporção entre R, G e B, distorcendo as cores.
- Equalizando apenas Y, preservamos as cores (Cr, Cb)
  e melhoramos apenas o contraste/brilho.
""")
