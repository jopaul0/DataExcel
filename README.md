# DataExcel: Ferramenta de Análise e Otimização de Processos

O DataExcel é um projeto desenvolvido como treino prático em Python, focado na manipulação e análise de dados tabulares (Excel e CSV) utilizando a biblioteca Pandas.

**Propósito:** Simular uma aplicação de consultoria de dados, identificando gargalos e ineficiências em relatórios de produção para otimização de processos internos.

## Funcionalidades

O script principal (`app.py`) permite que o usuário configure dinamicamente a análise a ser executada, oferecendo as seguintes funcionalidades:

* **Leitura Flexível:** Suporte para arquivos de entrada nos formatos CSV (`.csv`) e Excel (`.xlsx`).
* **Filtragem Dinâmica:** Permite isolar registros com base em uma coluna de status e uma lista de valores fornecida pelo usuário (Ex: filtrar por `Status_Final` = "FALHA, RETRABALHO").
* **Agrupamento e Agregação:** Executa o agrupamento de dados em uma coluna chave (Ex: `Equipamento`) e calcula:
    * A soma de uma coluna numérica (Ex: `Tempo_Gasto_Minutos`).
    * A contagem de ocorrências do agrupamento.
* **Exportação Automática:** Gera o relatório de saída com um timestamp no nome do arquivo para evitar sobrescrita, exportando para o formato nativo do arquivo de entrada (CSV ou Excel).

---

##  Estrutura do Projeto

O projeto é organizado seguindo o padrão modular:

| Arquivo/Diretório | Descrição |
| :--- | :--- |
| `src/app.py` | Classe principal (`Main`). Controla o fluxo de execução, leitura/escrita de arquivos, tratamento de erros e a interação com o usuário (inputs dinâmicos). |
| `src/filter.py` | Classe `Filter`. Contém a lógica de filtragem de um DataFrame com base nos status fornecidos, utilizando o método `.isin()` do Pandas. |
| `src/group.py` | Classe `Group`. Contém a lógica de agrupamento (`groupby`) e agregação, calculando soma e contagem. |
| `data/import/` | Diretório para onde os arquivos de entrada devem ser copiados antes da execução. |
| `data/export/` | Diretório onde o relatório final será salvo. |
| `LICENSE` | Licença MIT para o projeto. |

---

## Como Executar

### Pré-requisitos

Você precisará ter o Python instalado e a biblioteca `pandas`.

```bash
# Instalar a biblioteca Pandas (se ainda não estiver instalada)
pip install pandas
```

### Passos de Execução

1. Crie a estrutura de pastas: Certifique-se de que a estrutura data/import e data/export exista no seu diretório raiz.


2. Copie o arquivo de dados: Coloque seu arquivo de entrada (Ex: dados_producao.csv) dentro da pasta data/import.


3. Execute o script principal:
```bash
python src/app.py
```
4. O script solicitará interativamente as seguintes informações:
* Nome do arquivo (Ex: dados_producao.csv)
* Campo de status (Ex: Status_Final)
* Status separados por vírgula (Ex: FALHA, RETRABALHO)
* Campo de agrupamento (Ex: Equipamento)
* Campo de soma (Ex: Tempo_Gasto_Minutos)

5. O relatório final será gerado em data/export/ com um nome como resultado-AAAA-MM-DD_HH-MM-SS.xlsx.

---

## Licença

Este projeto está licenciado sob a Licença MIT.
