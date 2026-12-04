# AutomatedDataPipeline

Junta planilhas de vendas e estoque de várias filiais em um único Excel.

**Status:** em desenvolvimento, para eu aprender.  
**Quem faz:** Yohan Vallier, desenvolvedor full stack iniciante (front-end e back-end). O código foi escrito com o Cursor.  
**Cliente:** nenhum. Não há planilha de uma empresa real nem resultado comercial neste repositório.

Esta é a frente principal do meu estudo. O problema é pequeno e concreto: alguém recebe `.xlsx` e `.csv` com cabeçalhos diferentes e precisa de um relatório só.

## O que o programa faz

Roda no seu computador. Não envia arquivo para a internet.

1. Lê os `.xlsx` e `.csv` que estão direto na pasta de entrada (não entra em subpastas).
2. Aceita CSV em `utf-8`, `utf-8-sig` ou `latin-1`, e tenta descobrir o separador.
3. Padroniza cabeçalhos (sem acento, em `snake_case`) e reconhece nomes como `QTD`, `Loja`, `Price`, `estoque`.
4. Entende número no formato brasileiro (`R$ 1.234,56`) e data `DD/MM/AAAA` ou `AAAA-MM-DD`.
5. Se um arquivo estiver vazio ou corrompido e `CONTINUE_ON_ERROR=true`, registra o erro e segue. Se for `false`, para.
6. Grava um Excel com três abas: dados unidos, total por filial e estoque abaixo de um limite.

O nome da pasta no GitHub é `AutomatedDataPipeline`. O pacote Python, hoje, ainda se chama `my-project` (`src/my_project/`). Os comandos abaixo usam esse nome, que é o que está no `pyproject.toml`.

## Como rodar

Python 3.10 ou mais novo.

```bash
git clone https://github.com/YohanVallier/AutomatedDataPipeline.git
cd AutomatedDataPipeline
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -e .
cp .env.example .env
mkdir -p input_data
```

Coloque as planilhas em `input_data/` e execute:

```bash
my-project
```

Ou:

```bash
python -m my_project.main
```

O Excel sai em `output_data/consolidated_report.xlsx`, salvo se o `.env` mudar o caminho. O log fica em `logs/execution.log`.

Para o ambiente de teste, igual ao CI:

```bash
pip install -e ".[dev]"
pip install ruff mypy
pytest --cov=src/my_project --cov-report=term-missing
ruff check src tests
mypy src/my_project
```

## Códigos de saída

| Código | Significado |
| --- | --- |
| `0` | Relatório gerado. Pode haver aviso no log se algum arquivo falhou com `CONTINUE_ON_ERROR=true`. |
| `1` | Nada para processar: pasta vazia ou todos os arquivos vazios ou corrompidos. |
| `2` | Erro que impede o relatório: pasta inexistente, modo estrito, coluna obrigatória ausente ou falha ao gravar. |
| `130` | Interrompido com Ctrl+C. |

## Colunas que o código reconhece

| Coluna interna | Nomes aceitos depois da normalização |
| --- | --- |
| `data` | `data`, `data_venda`, `data_da_venda`, `dt`, `date` |
| `filial` | `filial`, `loja`, `unidade`, `branch`, `store` |
| `produto` | `produto`, `descricao`, `descricao_produto`, `item`, `product` |
| `quantidade` | `quantidade`, `qtd`, `qtde`, `qty`, `quantity` |
| `valor` | `valor`, `preco`, `preco_unitario`, `total`, `valor_total`, `value`, `price` |
| `estoque` | `estoque`, `estoque_atual`, `saldo`, `stock` |

Abas padrão:

- `Consolidated`: linhas válidas.
- `SalesByBranch`: `filial`, `total_vendas`, `total_quantidade`.
- `CriticalStock`: `filial`, `produto`, `estoque` quando o estoque é menor que `CRITICAL_STOCK_THRESHOLD` (padrão `10`).

A lista de variáveis está no `.env.example`. As principais: `INPUT_DIR`, `OUTPUT_DIR`, `OUTPUT_FILENAME`, `CONTINUE_ON_ERROR`, `CRITICAL_STOCK_THRESHOLD`, `DROP_CRITICAL_NULLS`.

## Limites que eu já conheço

- Não lê `.xls` antigo.
- Não olha arquivos dentro de subpastas.
- O nome interno `my-project` / `my_project` ainda não foi alinhado ao nome do repositório.
- Eu ainda estou aprendendo a alterar esse fluxo sozinho. Rodar o comando de exemplo não significa que eu entregue a consolidação da planilha de outra pessoa.

## Onde isto entra no estudo

Esta é a frente que eu quero conseguir explicar com calma: receber planilhas desencontradas e devolver um Excel com totais. A segunda frente é a automação em Python que faz esse trabalho repetido. [DataForge](https://github.com/YohanVallier/DataForge) é o outro repositório dessa prática.

Um trabalho pago desse tipo só faria sentido depois de três coisas que eu ainda não tenho: um escopo escrito (quais colunas, qual prazo, quais arquivos de exemplo), eu conseguir ajustar o código quando a planilha vier diferente, e um combinado claro de que os dados ficam na máquina de quem contratou. Até lá, isto é estudo.

Licença: MIT (`LICENSE`).

## Mapa do meu estudo

| Repositório | Função agora |
| --- | --- |
| [AutomatedDataPipeline](https://github.com/YohanVallier/AutomatedDataPipeline) | Este repositório. Frente principal |
| [DataForge](https://github.com/YohanVallier/DataForge) | Frente principal: praticar limpeza, ETL e um modelo simples |
| [BeaconOps](https://github.com/YohanVallier/BeaconOps) | Exploração: verificar se uma API responde |
| [Fábrica n8n de dados](https://github.com/YohanVallier/n8n-multi-agent-software-factory-data-science) | Exploração. O JSON publicado não executa |
| [Fábrica n8n full stack](https://github.com/YohanVallier/n8n-multi-agent-fullstack-factory) | Desenho de fluxo multiagente full stack. O JSON publicado não executa |
| [VALLIERFLUX](https://github.com/YohanVallier/VALLIERFLUX) | Site de estudo |
| [freelance_hunter](https://github.com/YohanVallier/freelance_hunter) | Ferramenta pessoal: guardar só o que eu declarar |
| [linux-terminal-vim-setup](https://github.com/YohanVallier/linux-terminal-vim-setup) | Ambiente de terminal para estudar no Ubuntu |

## English summary

Local Python study project. It reads `.xlsx` and `.csv` sales and stock files from one folder and writes one Excel workbook with three sheets. Built by Yohan Vallier, a beginner, with Cursor. No client data and no commercial result. The installed command is still `my-project` (`python -m my_project.main`). See the Portuguese sections for exit codes and column names.
