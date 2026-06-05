# Equalização de Histograma para Imagem Colorida

Projeto de Visão Computacional que implementa equalização de histograma em imagens coloridas, preservando as cores originais.

## Conceito

Para equalizar uma imagem colorida **sem distorcer as cores**, não podemos equalizar cada canal RGB separadamente. A solução é:

1. Converter para espaço de cor **YCrCb** (luminância + crominância)
2. Equalizar **apenas o canal Y** (luminância/brilho)
3. Converter de volta para BGR

### Por que não equalizar RGB diretamente?

Equalizar cada canal R, G e B separadamente alteraria a proporção entre eles, distorcendo as cores da imagem. Equalizando apenas Y, preservamos as cores (Cr, Cb) e melhoramos apenas o contraste.

## Funções utilizadas

- **PMF** (Probability Mass Function): probabilidade de ocorrência de cada tom
- **CDF** (Cumulative Distribution Function): soma acumulada das probabilidades

## Requisitos

```bash
pip install opencv-python numpy matplotlib
```

## Uso

```bash
python equalizar_histograma.py
```

O script irá:
1. Exibir a imagem original
2. Mostrar histogramas RGB
3. Exibir canal Y antes e depois da equalização
4. Mostrar comparação lado a lado
5. Salvar imagem equalizada

## Exemplo

| Original | Equalizada |
|----------|------------|
| Baixo contraste | Contraste melhorado |

## Algoritmo

```
1. Carregar imagem BGR
2. Converter BGR → YCrCb
3. Calcular histograma do canal Y
4. Calcular CDF (soma acumulada)
5. Normalizar CDF para [0, 255]
6. Aplicar transformação no canal Y
7. Juntar Y equalizado + Cr + Cb
8. Converter YCrCb → BGR
```

## Autor

Luisa Caetano - Atividade de Visão Computacional

