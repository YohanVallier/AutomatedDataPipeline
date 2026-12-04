<a id="top"></a>
<div align="center">

# 📊 AutomatedDataPipeline
### Sales & Inventory Consolidation · Consolidação de vendas e estoque

<p>
  <a href="#english"><kbd>🇺🇸 English Version</kbd></a>
  &nbsp;&nbsp;
  <a href="#portugues"><kbd>🇧🇷 Versão em Português</kbd></a>
</p>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3200&pause=1000&color=A855F7&center=true&vCenter=true&width=760&lines=Merge+spreadsheets+into+one+Excel+report;Normalize+columns+and+formats;Flag+critical+stock+automatically;Run+locally+from+the+terminal" alt="Project Typing Banner" />

<p>
  <kbd>🐍 Python 3.10+</kbd>&nbsp;
  <kbd>📊 Excel merge pipeline</kbd>&nbsp;
  <kbd>🧪 pytest + ruff + mypy</kbd>&nbsp;
  <kbd>📄 MIT License</kbd>
</p>

<p>
  <img src="https://skillicons.dev/icons?i=python,pandas,openpyxl,git,github&theme=dark" alt="Tech Stack" />
</p>

</div>

---

<a id="english"></a>
## 🇺🇸 English Documentation

> **A repeatable spreadsheet pipeline that turns messy inputs into one readable Excel report.**

`AutomatedDataPipeline` consolidates sales and stock spreadsheets from multiple branches into a single Excel output. It normalizes column names, parses Brazilian number and date formats, detects CSV encoding and separators, and writes a report with totals and critical stock alerts.

<p align="center">
  <a href="#en-overview">Overview</a> ·
  <a href="#en-features">Features</a> ·
  <a href="#en-stack">Stack</a> ·
  <a href="#en-architecture">Architecture</a> ·
  <a href="#en-setup">Setup</a> ·
  <a href="#en-usage">Usage</a> ·
  <a href="#en-testing">Testing</a> ·
  <a href="#en-security">Security</a> ·
  <a href="#en-license">License</a>
</p>

<a id="en-overview"></a>
### 🎯 Overview

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>What it solves</h4>
      <ul>
        <li>Combines many `.xlsx` and `.csv` files into one output workbook.</li>
        <li>Normalizes headers and accepts common alternate column names.</li>
        <li>Flags low inventory so the operator can react before stock runs out.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>Who it's for</h4>
      <ul>
        <li>Anyone manually merging branch spreadsheets every week or month.</li>
        <li>Teams that need a scriptable report generator without a web app.</li>
        <li>People who want exit codes that can be consumed by another scheduler.</li>
      </ul>
    </td>
  </tr>
</table>

<a id="en-features"></a>
### ✨ Key Features

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>Data handling</h4>
      <ul>
        <li>Reads `.xlsx` and `.csv` files from an input folder.</li>
        <li>Understands Brazilian currency and date formats.</li>
        <li>Detects CSV encoding and delimiter automatically.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>Output behavior</h4>
      <ul>
        <li>Writes `Consolidated`, `SalesByBranch`, and `CriticalStock` sheets.</li>
        <li>Supports strict or continue-on-error execution.</li>
        <li>Exposes exit codes for success, no data, hard errors, and interruption.</li>
      </ul>
    </td>
  </tr>
</table>

<details>
<summary><strong>Accepted column aliases</strong></summary>

| Internal column | Accepted aliases after normalization |
| --- | --- |
| `data` | `data`, `data_venda`, `data_da_venda`, `dt`, `date` |
| `filial` | `filial`, `loja`, `unidade`, `branch`, `store` |
| `produto` | `produto`, `descricao`, `descricao_produto`, `item`, `product` |
| `quantidade` | `quantidade`, `qtd`, `qtde`, `qty`, `quantity` |
| `valor` | `valor`, `preco`, `preco_unitario`, `total`, `valor_total`, `value`, `price` |
| `estoque` | `estoque`, `estoque_atual`, `saldo`, `stock` |

</details>

<a id="en-stack"></a>
### 🧰 Technology Stack

| Area | What is used |
| --- | --- |
| Runtime | Python 3.10+ |
| Data processing | pandas |
| Excel output | openpyxl |
| Environment config | python-dotenv |
| Quality | pytest, ruff, mypy |

<a id="en-architecture"></a>
### 🏗️ Architecture & Flows

```mermaid
flowchart LR
  A[Input folder\nXLSX and CSV files] --> B[Normalize headers\nand detect formats]
  B --> C[Clean records\nand validate columns]
  C --> D[Aggregate totals\nand low-stock rows]
  D --> E[Write Excel workbook\nand execution log]
  E --> F[Exit codes\nfor scripts and schedulers]
```

<a id="en-setup"></a>
### 🚀 Prerequisites, Installation & Configuration

<details>
<summary><strong>Local setup</strong></summary>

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

Put your spreadsheets in `input_data/` before running the pipeline.

</details>

<details>
<summary><strong>Key environment variables</strong></summary>

| Variable | Purpose |
| --- | --- |
| `INPUT_DIR` | Input folder for spreadsheets. |
| `OUTPUT_DIR` | Folder where the Excel report is written. |
| `OUTPUT_FILENAME` | Name of the generated workbook. |
| `CONTINUE_ON_ERROR` | Continue after a broken file when set to `true`. |
| `CRITICAL_STOCK_THRESHOLD` | Stock level that triggers the critical sheet. |
| `DROP_CRITICAL_NULLS` | Controls whether null critical-stock rows are dropped. |

</details>

<a id="en-usage"></a>
### 💻 Usage, Commands & Examples

```bash
merger
# or, without the console script:
python -m sales_stock_merger.main
```

The report is written to `output_data/consolidated_report.xlsx` and the log goes to `logs/execution.log` by default. The exact paths can be changed in `.env`.

<details>
<summary><strong>Exit code reference</strong></summary>

| Code | Meaning |
| --- | --- |
| `0` | Report generated successfully, even if a warning was logged for a skipped file. |
| `1` | Nothing to process: empty folder or all files empty or corrupted. |
| `2` | Hard failure: missing folder, strict mode, missing required column, or write error. |
| `130` | Interrupted with Ctrl+C. |

</details>

<a id="en-testing"></a>
### 🧪 Testing & Quality

```bash
pytest --cov=src/sales_stock_merger --cov-report=term-missing
ruff check src tests
mypy src/sales_stock_merger
```

`pytest` exercises the pipeline, `ruff` checks style, and `mypy` keeps the package typed enough for refactors.

<a id="en-security"></a>
### 🛡️ Security & Limitations

> [!NOTE]
> This project works on local files only. It does not expose a web API, does not read legacy `.xls` files, and does not recurse into subfolders.

- No built-in scheduler ships in this repository; periodic execution depends on an external scheduler.
- The project does not integrate ERP, fiscal, or invoicing systems.
- The repository has no open-source license beyond the declared MIT license.

<a id="en-license"></a>
### 📄 License

MIT License (`LICENSE`).

[⬆️ Back to top](#top) · [🇧🇷 Ir para a versão em Português](#portugues)

---

<a id="portugues"></a>
## 🇧🇷 Documentação em Português

> **Um pipeline repetível de planilhas que transforma entradas confusas em um relatório Excel legível.**

`AutomatedDataPipeline` consolida planilhas de vendas e estoque de várias filiais em uma única saída Excel. Ele normaliza nomes de colunas, interpreta formatos brasileiros de número e data, detecta encoding e separador do CSV e grava um relatório com totais e alertas de estoque crítico.

<p align="center">
  <a href="#pt-visao-geral">Visão Geral</a> ·
  <a href="#pt-funcionalidades">Funcionalidades</a> ·
  <a href="#pt-stack">Stack</a> ·
  <a href="#pt-arquitetura">Arquitetura</a> ·
  <a href="#pt-configuracao">Pré-requisitos e Configuração</a> ·
  <a href="#pt-uso">Uso</a> ·
  <a href="#pt-testes">Testes</a> ·
  <a href="#pt-seguranca">Segurança</a> ·
  <a href="#pt-licenca">Licença</a>
</p>

<a id="pt-visao-geral"></a>
### 🎯 Visão Geral

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>O que resolve</h4>
      <ul>
        <li>Combina vários arquivos `.xlsx` e `.csv` em um único workbook de saída.</li>
        <li>Normaliza cabeçalhos e aceita nomes alternativos de coluna comuns.</li>
        <li>Sinaliza estoque baixo para agir antes da ruptura.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>Para quem é</h4>
      <ul>
        <li>Quem ainda faz merge manual de planilhas de filial toda semana ou mês.</li>
        <li>Times que precisam de um gerador de relatórios scriptável, sem app web.</li>
        <li>Pessoas que querem códigos de saída para integrar com outro agendador.</li>
      </ul>
    </td>
  </tr>
</table>

<a id="pt-funcionalidades"></a>
### ✨ Principais Funcionalidades

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>Tratamento de dados</h4>
      <ul>
        <li>Lê arquivos `.xlsx` e `.csv` de uma pasta de entrada.</li>
        <li>Entende moeda e datas no formato brasileiro.</li>
        <li>Detecta automaticamente o encoding e o separador do CSV.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>Comportamento da saída</h4>
      <ul>
        <li>Gera as abas `Consolidated`, `SalesByBranch` e `CriticalStock`.</li>
        <li>Suporta execução estrita ou com continuação em erro.</li>
        <li>Expõe códigos de saída para sucesso, sem dados, erro e interrupção.</li>
      </ul>
    </td>
  </tr>
</table>

<details>
<summary><strong>Aliases aceitos para colunas</strong></summary>

| Coluna interna | Nomes aceitos depois da normalização |
| --- | --- |
| `data` | `data`, `data_venda`, `data_da_venda`, `dt`, `date` |
| `filial` | `filial`, `loja`, `unidade`, `branch`, `store` |
| `produto` | `produto`, `descricao`, `descricao_produto`, `item`, `product` |
| `quantidade` | `quantidade`, `qtd`, `qtde`, `qty`, `quantity` |
| `valor` | `valor`, `preco`, `preco_unitario`, `total`, `valor_total`, `value`, `price` |
| `estoque` | `estoque`, `estoque_atual`, `saldo`, `stock` |

</details>

<a id="pt-stack"></a>
### 🧰 Stack Tecnológica

| Área | O que é usado |
| --- | --- |
| Runtime | Python 3.10+ |
| Tratamento de dados | pandas |
| Saída Excel | openpyxl |
| Configuração de ambiente | python-dotenv |
| Qualidade | pytest, ruff, mypy |

<a id="pt-arquitetura"></a>
### 🏗️ Arquitetura e Fluxos

```mermaid
flowchart LR
  A[Pasta de entrada\narquivos XLSX e CSV] --> B[Normalizar cabeçalhos\ne detectar formatos]
  B --> C[Limpar registros\ne validar colunas]
  C --> D[Agregar totais\ne linhas de estoque crítico]
  D --> E[Gravar workbook Excel\ne log de execução]
  E --> F[Códigos de saída\npara scripts e agendadores]
```

<a id="pt-configuracao"></a>
### 🚀 Pré-requisitos, Instalação & Configuração

<details>
<summary><strong>Configuração local</strong></summary>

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

Coloque suas planilhas em `input_data/` antes de rodar o pipeline.

</details>

<details>
<summary><strong>Variáveis de ambiente principais</strong></summary>

| Variável | Finalidade |
| --- | --- |
| `INPUT_DIR` | Pasta de entrada das planilhas. |
| `OUTPUT_DIR` | Pasta onde o relatório Excel é gravado. |
| `OUTPUT_FILENAME` | Nome do workbook gerado. |
| `CONTINUE_ON_ERROR` | Continua após um arquivo quebrado quando está `true`. |
| `CRITICAL_STOCK_THRESHOLD` | Limite que dispara a aba crítica. |
| `DROP_CRITICAL_NULLS` | Controla se linhas nulas de estoque crítico são removidas. |

</details>

<a id="pt-uso"></a>
### 💻 Uso, Comandos & Exemplos

```bash
merger
# ou, sem o console script:
python -m sales_stock_merger.main
```

Por padrão, o relatório sai em `output_data/consolidated_report.xlsx` e o log em `logs/execution.log`. Esses caminhos podem ser alterados no `.env`.

<details>
<summary><strong>Referência de códigos de saída</strong></summary>

| Código | Significado |
| --- | --- |
| `0` | Relatório gerado com sucesso, mesmo que um aviso tenha sido logado para um arquivo ignorado. |
| `1` | Nada para processar: pasta vazia ou todos os arquivos vazios ou corrompidos. |
| `2` | Falha grave: pasta ausente, modo estrito, coluna obrigatória faltando ou erro ao gravar. |
| `130` | Interrompido com Ctrl+C. |

</details>

<a id="pt-testes"></a>
### 🧪 Testes e Qualidade

```bash
pytest --cov=src/sales_stock_merger --cov-report=term-missing
ruff check src tests
mypy src/sales_stock_merger
```

`pytest` exercita o pipeline, `ruff` confere estilo e `mypy` mantém o pacote tipado o suficiente para refatorações.

<a id="pt-seguranca"></a>
### 🛡️ Segurança & Limitações

> [!NOTE]
> Este projeto trabalha apenas com arquivos locais. Ele não expõe API web, não lê `.xls` antigo e não entra em subpastas.

- Não existe agendador embutido neste repositório; a execução periódica depende de um agendador externo.
- O projeto não integra ERP, sistema fiscal ou emissão de nota.
- O repositório não inclui licença além da MIT declarada.

<a id="pt-licenca"></a>
### 📄 Licença

Licença MIT (`LICENSE`).

[⬆️ Voltar ao topo](#top) · [🇺🇸 Switch to English](#english)
