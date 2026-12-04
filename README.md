<a id="top"></a>

<div align="center">

# 🧩 AutomatedDataPipeline · VALLIER.FLUX

### Sales & stock spreadsheets into one Excel report · Planilhas de vendas e estoque em um Excel

<p>
  <a href="#english"><kbd>🇺🇸 English Version</kbd></a>
  &nbsp;&nbsp;
  <a href="#portugues"><kbd>🇧🇷 Versão em Português</kbd></a>
</p>

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3200&pause=1000&color=A855F7&center=true&vCenter=true&width=760&lines=Planilhas+desencontradas+%E2%86%92+um+Excel+%C3%BAnico;Normaliza+colunas%2C+tipos+e+nulos;Total+por+filial+e+estoque+cr%C3%ADtico;Roda+na+sua+m%C3%A1quina%2C+sem+enviar+dados" alt="Project Typing Banner" />

<p>
  <kbd>🧪 Projeto demonstrável em desenvolvimento</kbd>&nbsp;<kbd>🐍 Python 3.10+</kbd>&nbsp;<kbd>✅ 14 testes</kbd>&nbsp;<kbd>📄 MIT License</kbd>
</p>

<p>
  <img src="https://skillicons.dev/icons?i=py,githubactions,git&theme=dark" alt="Tech Stack" />
</p>

</div>

---

<a id="english"></a>

## 🇺🇸 English Documentation

> **One folder in, one Excel report out.**

Branches send spreadsheets in different shapes: column names vary, numbers arrive in Brazilian format, dates switch between `DD/MM/YYYY` and `YYYY-MM-DD`. AutomatedDataPipeline reads every `.xlsx` and `.csv` from one folder, normalizes them and writes a single workbook with consolidated rows, sales per branch and low-stock items. Everything runs locally.

> [!NOTE]
> A **demonstrable project still in development**, with no real client so far and no business metric.

<p align="center">
  <kbd><a href="#en-overview">🎯 Overview</a></kbd>
  <kbd><a href="#en-features">✨ Features</a></kbd>
  <kbd><a href="#en-architecture">🏗️ Architecture</a></kbd>
  <kbd><a href="#en-install">🚀 Install</a></kbd>
  <kbd><a href="#en-usage">💻 Usage</a></kbd>
  <kbd><a href="#en-quality">🧪 Quality</a></kbd>
  <kbd><a href="#en-limits">🛡️ Limits</a></kbd>
  <kbd><a href="#en-license">📄 License</a></kbd>
</p>

<a id="en-overview"></a>
<a id="en-overview"></a>
### 🎯 Overview

<table>
<tr>
<td width="50%" valign="top">
<h4>Problem</h4>
<ul>
<li>Every branch has its own layout and column names.</li>
<li>Numbers use <code>R$ 1.234,56</code>; dates come in two formats.</li>
<li>Someone copies rows by hand to build the monthly report.</li>
</ul>
</td>
<td width="50%" valign="top">
<h4>Who it is for</h4>
<ul>
<li>Small retail and operations receiving sales and stock files from several sources.</li>
<li>Anyone who needs a repeatable monthly report without a database.</li>
<li>Teams that cannot send data to external services.</li>
</ul>
</td>
</tr>
</table>

<a id="en-key-features"></a>
<a id="en-key-features"></a>
### ✨ Key Features

<table>
<tr>
<td width="50%" valign="top">
<h4>Input handling</h4>
<ul>
<li>Reads <code>.xlsx</code> and <code>.csv</code> directly in the input folder (no subfolders).</li>
<li>CSV in <code>utf-8</code>, <code>utf-8-sig</code> or <code>latin-1</code>, with separator detection.</li>
<li>Headers normalized to accented-free <code>snake_case</code> with alias mapping.</li>
</ul>
</td>
<td width="50%" valign="top">
<h4>Processing & output</h4>
<ul>
<li>Brazilian numbers and two date formats converted to real types.</li>
<li>Configurable null handling; rows without date or branch are dropped.</li>
<li>Workbook with <code>Consolidated</code>, <code>SalesByBranch</code> and <code>CriticalStock</code>.</li>
</ul>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<h4>Reliability</h4>
<ul>
<li>A broken file is logged and skipped with <code>CONTINUE_ON_ERROR=true</code>.</li>
<li>Predictable exit codes (<code>0</code>, <code>1</code>, <code>2</code>, <code>130</code>).</li>
<li>Run log in <code>logs/execution.log</code>.</li>
</ul>
</td>
<td width="50%" valign="top">
<h4>Operation</h4>
<ul>
<li>Configured through <code>.env</code> — no code change for thresholds and sheet names.</li>
<li>Installed as the <code>sales_stock_merger</code> package with the <code>merger</code> command.</li>
<li>Continuous integration on Python 3.10, 3.11 and 3.12.</li>
</ul>
</td>
</tr>
</table>

<a id="en-technology-stack"></a>
<a id="en-technology-stack"></a>
### 🧰 Technology Stack

| Layer | Technology |
| --- | --- |
| Runtime | Python 3.10+ |
| Data | pandas |
| Excel output | openpyxl |
| Configuration | python-dotenv |
| Tests | pytest, pytest-cov |
| Quality | ruff, mypy |
| CI | GitHub Actions |

<a id="en-architecture-flows"></a>
<a id="en-architecture-flows"></a>
### 🏗️ Architecture & Flows

```mermaid
flowchart LR
    A[input_data folder<br/>.xlsx + .csv] --> B[File service<br/>encoding + separator]
    B --> C[Data processing<br/>columns · types · nulls]
    C --> D[Consolidation<br/>single table]
    D --> E1[Consolidated sheet]
    D --> E2[SalesByBranch sheet]
    D --> E3[CriticalStock sheet]
    E1 & E2 & E3 --> F[(output_data<br/>consolidated_report.xlsx)]
    C -. isolated failure .-> L[(logs/execution.log)]
```

```mermaid
stateDiagram-v2
    [*] --> Scan: main
    Scan --> NoData: empty folder
    Scan --> Read: files found
    Read --> Read: next file
    Read --> Consolidate: at least one file OK
    Read --> NoData: all files failed
    Consolidate --> Export
    Export --> [*]: exit 0
    NoData --> [*]: exit 1
```

<a id="en-prerequisites-installation-configuration"></a>
<a id="en-prerequisites-installation-configuration"></a>
### 🚀 Prerequisites, Installation & Configuration

<details>
<summary><strong>Installation</strong></summary>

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
</details>

<details>
<summary><strong>Configuration — main variables</strong></summary>

| Variable | Purpose |
| --- | --- |
| `INPUT_DIR` | Folder scanned for `.xlsx` and `.csv` (default `input_data`) |
| `OUTPUT_DIR` | Folder for the workbook (default `output_data`) |
| `OUTPUT_FILENAME` | Workbook name (default `consolidated_report.xlsx`) |
| `CONTINUE_ON_ERROR` | Keep going when a file fails (default `true`) |
| `CRITICAL_STOCK_THRESHOLD` | Stock below this value is critical (default `10`) |
| `DROP_CRITICAL_NULLS` | Drop rows without date or branch (default `true`) |
| `LOG_DIR` / `LOG_FILENAME` / `LOG_LEVEL` | Run log location and verbosity |

Full list in `.env.example`; defaults in `config/settings.py`.
</details>

<a id="en-usage-commands-examples"></a>
<a id="en-usage-commands-examples"></a>
### 💻 Usage, Commands & Examples

```bash
merger
# equivalent without the console script:
python -m sales_stock_merger.main
```

<details>
<summary><strong>Exit codes</strong></summary>

| Code | Meaning |
| --- | --- |
| `0` | Report generated (a logged warning may exist if a file failed) |
| `1` | Nothing to process: empty folder or every file empty/corrupted |
| `2` | Error blocks the report: missing folder, strict mode, missing required column or write failure |
| `130` | Interrupted with Ctrl+C |
</details>

<details>
<summary><strong>Recognized columns and output sheets</strong></summary>

| Internal column | Accepted names after normalization |
| --- | --- |
| `data` | `data`, `data_venda`, `data_da_venda`, `dt`, `date` |
| `filial` | `filial`, `loja`, `unidade`, `branch`, `store` |
| `produto` | `produto`, `descricao`, `descricao_produto`, `item`, `product` |
| `quantidade` | `quantidade`, `qtd`, `qtde`, `qty`, `quantity` |
| `valor` | `valor`, `preco`, `preco_unitario`, `total`, `valor_total`, `value`, `price` |
| `estoque` | `estoque`, `estoque_atual`, `saldo`, `stock` |

- `Consolidated`: valid rows with normalized columns.
- `SalesByBranch`: `filial`, `total_vendas`, `total_quantidade`.
- `CriticalStock`: `filial`, `produto`, `estoque` below `CRITICAL_STOCK_THRESHOLD`.
</details>

<a id="en-testing-quality"></a>
<a id="en-testing-quality"></a>
### 🧪 Testing & Quality

```bash
pip install -e ".[dev]"
pip install ruff mypy
ruff check src tests
mypy src/sales_stock_merger
pytest --cov=src/sales_stock_merger --cov-report=term-missing
```

The suite has 14 tests, and the GitHub Actions workflow runs lint, typing and tests on Python 3.10, 3.11 and 3.12.

<a id="en-security-limitations"></a>
<a id="en-security-limitations"></a>
### 🛡️ Security & Limitations

<table>
<tr>
<td width="50%" valign="top">
<h4>Security</h4>
<ul>
<li>Runs fully offline; no file leaves the machine.</li>
<li>No credentials, database or network access in the pipeline.</li>
<li>Input and output stay inside the configured folders.</li>
</ul>
</td>
<td width="50%" valign="top">
<h4>Limitations</h4>
<ul>
<li>No legacy <code>.xls</code> support.</li>
<li>No subfolders.</li>
<li>Ambiguous dates are read as <code>DD/MM/YYYY</code>.</li>
<li>No database, scheduler or history between runs.</li>
</ul>
</td>
</tr>
</table>

> [!WARNING]
> Demonstrable project in development, no real client so far, no business metric.

<a id="en-roadmap"></a>
<a id="en-roadmap"></a>
### 🗺️ Roadmap

<table>
<tr>
<td width="33%" valign="top"><h4>Next</h4><ul><li>Legacy <code>.xls</code> support</li><li>Automatic scheduling</li></ul></td>
<td width="33%" valign="top"><h4>Later</h4><ul><li>Summary charts in the workbook</li><li>Per-branch file templates</li></ul></td>
<td width="33%" valign="top"><h4>Open</h4><ul><li>Standalone executable</li></ul></td>
</tr>
</table>

<a id="en-license"></a>
<a id="en-license"></a>
### 📄 License

MIT — see [`LICENSE`](LICENSE).

<p align="center">
  <a href="mailto:yohanvallier01@gmail.com">✉️ yohanvallier01@gmail.com</a> ·
  <a href="https://www.linkedin.com/in/yohan-vallier-895a342b7">💼 LinkedIn</a> ·
  <a href="https://yohanvallier.github.io/VALLIERFLUX/">🌐 Site</a>
</p>

<p align="center">[⬆️ Back to top](#top) · [🇧🇷 Ir para a versão em Português](#portugues)</p>

---

<a id="portugues"></a>

## 🇧🇷 Documentação em Português

> **Uma pasta na entrada, um relatório Excel na saída.**

Filial manda planilha de cada jeito: nome de coluna diferente, número no formato brasileiro, data ora `DD/MM/AAAA`, ora `AAAA-MM-DD`. O AutomatedDataPipeline lê os `.xlsx` e `.csv` de uma pasta, normaliza tudo e gera um único Excel com os dados unidos, o total por filial e os produtos com estoque baixo. Tudo roda na máquina local.

> [!NOTE]
> **Projeto demonstrável em desenvolvimento**, sem cliente real até o momento e sem métrica de negócio.

<p align="center">
  <kbd><a href="#pt-overview">🎯 Visão Geral</a></kbd>
  <kbd><a href="#pt-features">✨ Funcionalidades</a></kbd>
  <kbd><a href="#pt-architecture">🏗️ Arquitetura</a></kbd>
  <kbd><a href="#pt-install">🚀 Instalação</a></kbd>
  <kbd><a href="#pt-usage">💻 Uso</a></kbd>
  <kbd><a href="#pt-quality">🧪 Qualidade</a></kbd>
  <kbd><a href="#pt-limits">🛡️ Limites</a></kbd>
  <kbd><a href="#pt-license">📄 Licença</a></kbd>
</p>

<a id="pt-visão-geral"></a>
<a id="pt-visão-geral"></a>
### 🎯 Visão Geral

<table>
<tr>
<td width="50%" valign="top">
<h4>Problema</h4>
<ul>
<li>Cada filial tem layout e nome de coluna próprios.</li>
<li>Número em <code>R$ 1.234,56</code> e data em dois formatos.</li>
<li>Alguém copia linha por linha para montar o relatório do mês.</li>
</ul>
</td>
<td width="50%" valign="top">
<h4>Para quem é</h4>
<ul>
<li>Pequeno comércio e operação que recebem vendas e estoque de várias fontes.</li>
<li>Quem precisa de um relatório mensal repetível, sem banco de dados.</li>
<li>Times que não podem enviar dados para serviços externos.</li>
</ul>
</td>
</tr>
</table>

<a id="pt-principais-funcionalidades"></a>
<a id="pt-principais-funcionalidades"></a>
### ✨ Principais Funcionalidades

<table>
<tr>
<td width="50%" valign="top">
<h4>Entrada</h4>
<ul>
<li>Lê <code>.xlsx</code> e <code>.csv</code> direto na pasta de entrada (sem subpastas).</li>
<li>CSV em <code>utf-8</code>, <code>utf-8-sig</code> ou <code>latin-1</code>, com detecção de separador.</li>
<li>Cabeçalho normalizado em <code>snake_case</code> sem acento, com mapa de apelidos.</li>
</ul>
</td>
<td width="50%" valign="top">
<h4>Processamento e saída</h4>
<ul>
<li>Número brasileiro e dois formatos de data convertidos para tipo real.</li>
<li>Tratamento de nulos configurável; linha sem data ou filial é descartada.</li>
<li>Workbook com <code>Consolidated</code>, <code>SalesByBranch</code> e <code>CriticalStock</code>.</li>
</ul>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<h4>Confiabilidade</h4>
<ul>
<li>Arquivo quebrado é registrado e pulado com <code>CONTINUE_ON_ERROR=true</code>.</li>
<li>Códigos de saída previsíveis (<code>0</code>, <code>1</code>, <code>2</code>, <code>130</code>).</li>
<li>Log de execução em <code>logs/execution.log</code>.</li>
</ul>
</td>
<td width="50%" valign="top">
<h4>Operação</h4>
<ul>
<li>Configuração pelo <code>.env</code> — limite e nome de aba sem mexer no código.</li>
<li>Instalado como pacote <code>sales_stock_merger</code> com o comando <code>merger</code>.</li>
<li>Integração contínua em Python 3.10, 3.11 e 3.12.</li>
</ul>
</td>
</tr>
</table>

<a id="pt-stack-tecnológica"></a>
<a id="pt-stack-tecnológica"></a>
### 🧰 Stack Tecnológica

| Camada | Tecnologia |
| --- | --- |
| Runtime | Python 3.10+ |
| Dados | pandas |
| Excel | openpyxl |
| Configuração | python-dotenv |
| Testes | pytest, pytest-cov |
| Qualidade | ruff, mypy |
| CI | GitHub Actions |

<a id="pt-arquitetura-e-fluxos"></a>
<a id="pt-arquitetura-e-fluxos"></a>
### 🏗️ Arquitetura e Fluxos

```mermaid
flowchart LR
    A[Pasta input_data<br/>.xlsx + .csv] --> B[Serviço de arquivo<br/>encoding + separador]
    B --> C[Processamento<br/>colunas · tipos · nulos]
    C --> D[Consolidação<br/>tabela única]
    D --> E1[Aba Consolidated]
    D --> E2[Aba SalesByBranch]
    D --> E3[Aba CriticalStock]
    E1 & E2 & E3 --> F[(output_data<br/>consolidated_report.xlsx)]
    C -. falha isolada .-> L[(logs/execution.log)]
```

```mermaid
stateDiagram-v2
    [*] --> Varredura: main
    Varredura --> SemDados: pasta vazia
    Varredura --> Leitura: arquivos encontrados
    Leitura --> Leitura: próximo arquivo
    Leitura --> Consolidacao: ao menos um arquivo OK
    Leitura --> SemDados: todos falharam
    Consolidacao --> Exportacao
    Exportacao --> [*]: saída 0
    SemDados --> [*]: saída 1
```

<a id="pt-pré-requisitos-instalação-e-configuração"></a>
<a id="pt-pré-requisitos-instalação-e-configuração"></a>
### 🚀 Pré-requisitos, Instalação e Configuração

<details>
<summary><strong>Instalação</strong></summary>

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
</details>

<details>
<summary><strong>Configuração — variáveis principais</strong></summary>

| Variável | Para que serve |
| --- | --- |
| `INPUT_DIR` | Pasta varrida por `.xlsx` e `.csv` (padrão `input_data`) |
| `OUTPUT_DIR` | Pasta do workbook (padrão `output_data`) |
| `OUTPUT_FILENAME` | Nome do workbook (padrão `consolidated_report.xlsx`) |
| `CONTINUE_ON_ERROR` | Seguir quando um arquivo falha (padrão `true`) |
| `CRITICAL_STOCK_THRESHOLD` | Estoque abaixo deste valor é crítico (padrão `10`) |
| `DROP_CRITICAL_NULLS` | Descartar linha sem data ou filial (padrão `true`) |
| `LOG_DIR` / `LOG_FILENAME` / `LOG_LEVEL` | Local e verbosidade do log |

Lista completa no `.env.example`; padrões em `config/settings.py`.
</details>

<a id="pt-uso-comandos-e-exemplos"></a>
<a id="pt-uso-comandos-e-exemplos"></a>
### 💻 Uso, Comandos e Exemplos

```bash
merger
# equivalente sem o console script:
python -m sales_stock_merger.main
```

<details>
<summary><strong>Códigos de saída</strong></summary>

| Código | Significado |
| --- | --- |
| `0` | Relatório gerado (pode haver aviso no log se algum arquivo falhou) |
| `1` | Nada para processar: pasta vazia ou todos os arquivos vazios/corrompidos |
| `2` | Erro que impede o relatório: pasta inexistente, modo estrito, coluna obrigatória ausente ou falha ao gravar |
| `130` | Interrompido com Ctrl+C |
</details>

<details>
<summary><strong>Colunas reconhecidas e abas geradas</strong></summary>

| Coluna interna | Nomes aceitos depois da normalização |
| --- | --- |
| `data` | `data`, `data_venda`, `data_da_venda`, `dt`, `date` |
| `filial` | `filial`, `loja`, `unidade`, `branch`, `store` |
| `produto` | `produto`, `descricao`, `descricao_produto`, `item`, `product` |
| `quantidade` | `quantidade`, `qtd`, `qtde`, `qty`, `quantity` |
| `valor` | `valor`, `preco`, `preco_unitario`, `total`, `valor_total`, `value`, `price` |
| `estoque` | `estoque`, `estoque_atual`, `saldo`, `stock` |

- `Consolidated`: linhas válidas com colunas normalizadas.
- `SalesByBranch`: `filial`, `total_vendas`, `total_quantidade`.
- `CriticalStock`: `filial`, `produto`, `estoque` abaixo de `CRITICAL_STOCK_THRESHOLD`.
</details>

<a id="pt-testes-e-qualidade"></a>
<a id="pt-testes-e-qualidade"></a>
### 🧪 Testes e Qualidade

```bash
pip install -e ".[dev]"
pip install ruff mypy
ruff check src tests
mypy src/sales_stock_merger
pytest --cov=src/sales_stock_merger --cov-report=term-missing
```

A suíte tem 14 testes, e o workflow do GitHub Actions roda lint, tipagem e testes em Python 3.10, 3.11 e 3.12.

<a id="pt-segurança-e-limitações"></a>
<a id="pt-segurança-e-limitações"></a>
### 🛡️ Segurança e Limitações

<table>
<tr>
<td width="50%" valign="top">
<h4>Segurança</h4>
<ul>
<li>Roda 100% offline; nenhum arquivo sai da máquina.</li>
<li>Sem credencial, banco ou acesso de rede no pipeline.</li>
<li>Entrada e saída ficam nas pastas configuradas.</li>
</ul>
</td>
<td width="50%" valign="top">
<h4>Limitações</h4>
<ul>
<li>Sem suporte ao <code>.xls</code> antigo.</li>
<li>Não entra em subpastas.</li>
<li>Data ambígua é lida como <code>DD/MM/AAAA</code>.</li>
<li>Sem banco, agendamento ou histórico entre execuções.</li>
</ul>
</td>
</tr>
</table>

> [!WARNING]
> Projeto demonstrável em desenvolvimento, sem cliente real até o momento, sem métrica de negócio.

<a id="pt-roadmap"></a>
<a id="pt-roadmap"></a>
### 🗺️ Roadmap

<table>
<tr>
<td width="33%" valign="top"><h4>A seguir</h4><ul><li>Suporte ao <code>.xls</code></li><li>Agendamento automático</li></ul></td>
<td width="33%" valign="top"><h4>Depois</h4><ul><li>Gráficos resumo no workbook</li><li>Modelos de arquivo por filial</li></ul></td>
<td width="33%" valign="top"><h4>Aberto</h4><ul><li>Executável standalone</li></ul></td>
</tr>
</table>

<a id="pt-licença"></a>
<a id="pt-licença"></a>
### 📄 Licença

MIT — veja [`LICENSE`](LICENSE).

<p align="center">
  <a href="mailto:yohanvallier01@gmail.com">✉️ yohanvallier01@gmail.com</a> ·
  <a href="https://wa.me/5521965156704">💬 WhatsApp</a> ·
  <a href="https://www.linkedin.com/in/yohan-vallier-895a342b7">💼 LinkedIn</a> ·
  <a href="https://yohanvallier.github.io/VALLIERFLUX/">🌐 Site</a>
</p>

<p align="center">[⬆️ Voltar ao topo](#top) · [🇺🇸 Switch to English](#english)</p>
