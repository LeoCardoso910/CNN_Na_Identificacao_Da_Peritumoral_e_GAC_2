# 🔬 Classificação de Tecido Peritumoral(PTT) e Adenocarcinoma Gástrico (GAC) utilizando Redes Neurais Convolucionais (CNN)

## Contexto e Motivação

Este projeto utiliza Redes Neurais Convolucionais para classificar imagens histopatológicas, com foco na diferenciação entre tecido **peritumoral** em amostras de **Adenocarcinoma Gástrico (GAC)**.

## 💾 Conjunto de Dados

O modelo foi treinado e validado usando o base de dados TCGA-STAD.

- **Fonte:** <https://www.cancer.gov/ccg/research/genome-sequencing/tcga>
- **Amostras:** 362
- **Conjunto de Validação:** 40%
- **Nota:** O dataset completo não está hospedado neste repositório devido ao seu tamanho.

## ⚙️ Pré-requisitos e Setup

Para rodar a análise, você precisará ter o Python 3 instalado. O projeto foi desenvolvido com Keras e TensorFlow usando o VScode.

## 📈 Resultados da Classificação

O modelo CNN atingiu os seguintes resultados no conjunto de teste:

- **Acurácia:** 98%
- **Loss (Perda):**0.0146

- **INTERPRETAÇÃO DA MATRIZ:**
  Verdadeiros Positivos (VP - Acertos na Classe Positiva): 12
  Verdadeiros Negativos (VN - Acertos na Classe Negativa): 129
  Falsos Positivos (FP - Erros Tipo I, Alarme Falso): 1
  Falsos Negativos (FN - Erros Tipo II, Omissão): 2

Precisão da Classe Positiva (VP / (VP+FP)): 0.9231
Recall da Classe Positiva (VP / (VP+FN)): 0.8571

Isso demonstra que a CNN é eficaz em identificar as regiões do câncer. Esse pequeno projeto foi criado como inicio de uma pesquisa maior. A identificação dessas regiões sem a precisão das informações(os genes que foram usados nos padrões) não é tão relevante.

Nota: alguns caminhos de pastas não estão corretos, caso você queira testar precisará atualizar da forma que achar melhor.
