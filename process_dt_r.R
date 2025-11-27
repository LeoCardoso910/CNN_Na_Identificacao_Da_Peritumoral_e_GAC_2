
load(dados_leo.Rdata)

library(readr)

tabela_dados_clinicos <- data.frame(dados_clinico)
tabela_expressao <- data.frame(expressao)


print(tabela_dados_clinicos)


readr::write_csv(tabela_dados_clinicos, file="dados_clinicos.csv")

readr::write_csv(tabela_expressao, file="expressao.csv")

