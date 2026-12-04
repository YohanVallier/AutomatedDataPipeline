# AutomatedDataPipeline

Consolida planilhas de vendas e estoque de várias filiais em um único relatório Excel, com total por filial e alerta de estoque crítico.

Se o seu processo é alguém abrindo um `.xlsx` de cada loja, colando linha por linha e torcendo para o número fechar, este projeto é o padrão que eu uso como ponto de partida para resolver isso em código.

## O que já funciona hoje

- Lê `.xlsx` e `.csv` de uma pasta de entrada e monta um único arquivo Excel de saída.
- Padroniza cabeçalhos (sem acento, em `snake_case`) e reconhece nomes alternativos de coluna.

  | Coluna interna | Nomes aceitos depois da normalização |
  | --- | --- |
  | `data` | `data`, `data_venda`, `data_da_venda`, `dt`, `date` |
  | `filial` | `filial`, `loja`, `unidade`, `branch`, `store` |
  | `produto` | `produto`, `descricao`, `descricao_produto`, `item`, `product` |
  | `quantidade` | `quantidade`, `qtd`, `qtde`, `qty`, `quantity` |
  | `valor` | `valor`, `preco`, `preco_unitario`, `total`, `valor_total`, `value`, `price` |
  | `estoque` | `estoque`, `estoque_atual`, `saldo`, `stock` |

- Entende número no formato brasileiro (`R$ 1.234,56`) e data em `DD/MM/AAAA` ou `AAAA-MM-DD`.
- Detecta o encoding do CSV (`utf-8`, `utf-8-sig`, `latin-1`) e o separador.
- Grava três abas:

  | Aba | Conteúdo |
  | --- | --- |
  | `Consolidated` | Linhas válidas de todos os arquivos |
  | `SalesByBranch` | `filial`, `total_vendas`, `total_quantidade` |
  | `CriticalStock` | `filial`, `produto`, `estoque` abaixo de `CRITICAL_STOCK_THRESHOLD` (padrão `10`) |

- Com `CONTINUE_ON_ERROR=true`, registra o arquivo corrompido no log e segue; com `false`, para.
- Códigos de saída definidos, para uso em script ou agendador:

  | Código | Significado |
  | --- | --- |
  | `0` | Relatório gerado. Pode haver aviso no log se algum arquivo falhou com `CONTINUE_ON_ERROR=true`. |
  | `1` | Nada para processar: pasta vazia ou todos os arquivos vazios ou corrompidos. |
  | `2` | Erro que impede o relatório: pasta inexistente, modo estrito, coluna obrigatória ausente ou falha ao gravar. |
  | `130` | Interrompido com Ctrl+C. |

## Stack

Python, pandas, openpyxl, python-dotenv, pytest, ruff, mypy e GitHub Actions.

## Como rodar

```bash
git clone https://github.com/YohanVallier/AutomatedDataPipeline.git
cd AutomatedDataPipeline
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pip install ruff mypy
cp .env.example .env
mkdir -p input_data
```

Coloque as planilhas em `input_data/` e execute:

```bash
merger
# ou, sem o console script:
python -m sales_stock_merger.main
```

O Excel sai em `output_data/consolidated_report.xlsx` e o log em `logs/execution.log`, ambos configuráveis no `.env`. Principais variáveis: `INPUT_DIR`, `OUTPUT_DIR`, `OUTPUT_FILENAME`, `CONTINUE_ON_ERROR`, `CRITICAL_STOCK_THRESHOLD`, `DROP_CRITICAL_NULLS`. A lista completa está no `.env.example`.

Para rodar os testes e a checagem de qualidade:

```bash
pytest --cov=src/sales_stock_merger --cov-report=term-missing
ruff check src tests
mypy src/sales_stock_merger
```

## Como isso se aplica ao seu caso

Os mesmos blocos servem para outros relatórios recorrentes:

| Se o seu caso é | O que muda |
| --- | --- |
| Consolidar vendas por loja, filial ou vendedor | Ajustar a regra de agrupamento e os nomes de coluna aceitos |
| Juntar notas de fornecedores em um único arquivo | Trocar o mapa de colunas e a saída desejada |
| Acompanhar estoque abaixo do mínimo | Definir o limite de estoque e o que entra no alerta |
| Rodar todo dia às 7h | Chamar o `merger` por agendador do sistema (cron, Agendador de Tarefas ou n8n) e tratar o código de saída |

O que já existe no código é a parte difícil: encoding, separador, locale brasileiro, arquivo quebrado e validação de coluna. A adaptação ao seu negócio é escopo, não reescrita.

## Limites e estado atual

- Projeto demonstrável em desenvolvimento, sem cliente real até o momento.
- Sem métrica de negócio: não há volume de dados de empresa nem tempo economizado para citar.
- Roda local, em uma pasta; não tem interface web, login nem banco de dados.
- Não lê `.xls` antigo e não entra em subpastas.
- Não integra ERP, sistema fiscal ou emissão de nota; não agenda execução por conta própria.
- A execução periódica depende de um agendador externo.

## Contato

- E-mail: yohanvallier01@gmail.com
- WhatsApp: https://wa.me/5521965156704
- LinkedIn: https://www.linkedin.com/in/yohan-vallier-895a342b7
- Site: https://yohanvallier.github.io/VALLIERFLUX/

Licença: MIT (`LICENSE`).
