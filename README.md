<a id="top"></a>
<a id="english"></a>

<div align="center">

<h1>AutomatedDataPipeline</h1>

<p>
  <strong>Fault-tolerant local Python ETL pipeline for consolidating multi-branch sales and inventory spreadsheets into auditable multi-sheet Excel reports.</strong>
</p>

<p>
  <a href="#english"><kbd>&nbsp;🇺🇸 English&nbsp;</kbd></a>
  &nbsp;
  <a href="#portugues"><kbd>&nbsp;🇧🇷 Português (Brasil)&nbsp;</kbd></a>
</p>

<p>
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=8B5CF6&center=true&vCenter=true&width=780&lines=Vectorized+Python+ETL+for+Sales+%26+Stock;Fault-Tolerant+CSV+%26+Excel+Consolidation;Multi-Sheet+Reports+with+Audit+Logs+%26+CI" alt="AutomatedDataPipeline animated headline" />
</p>

<p>
  <kbd>&nbsp;Python 3.10+&nbsp;</kbd>
  <kbd>&nbsp;Pandas 2.0+&nbsp;</kbd>
  <kbd>&nbsp;OpenPyXL&nbsp;</kbd>
  <kbd>&nbsp;Pytest&nbsp;</kbd>
  <kbd>&nbsp;Ruff&nbsp;</kbd>
  <kbd>&nbsp;Mypy&nbsp;</kbd>
  <kbd>&nbsp;GitHub Actions&nbsp;</kbd>
  <kbd>&nbsp;MIT License&nbsp;</kbd>
</p>

<p>
  <a href="#en-installation"><kbd>&nbsp;Quick Start&nbsp;</kbd></a>
  &nbsp;
  <a href="#en-architecture"><kbd>&nbsp;Architecture&nbsp;</kbd></a>
  &nbsp;
  <a href="#en-usage"><kbd>&nbsp;CLI &amp; Exit Codes&nbsp;</kbd></a>
  &nbsp;
  <a href="#en-testing"><kbd>&nbsp;Tests &amp; CI&nbsp;</kbd></a>
  &nbsp;
  <a href="CHANGELOG.md"><kbd>&nbsp;Changelog&nbsp;</kbd></a>
</p>

</div>

---

## Table of Contents

- [Overview](#en-overview)
- [Features & Engineering Highlights](#en-features)
- [Tech Stack](#en-stack)
- [Architecture & Execution Flows](#en-architecture)
- [Project Structure](#en-structure)
- [Prerequisites, Installation & Configuration](#en-installation)
- [Usage, CLI & Examples](#en-usage)
- [Testing, Code Quality & CI/CD](#en-testing)
- [Security, Limitations & Roadmap](#en-roadmap)
- [License](#en-license)

---

<a id="en-overview"></a>
## Overview

**AutomatedDataPipeline** is a modular, local CLI data pipeline built in Python to automate the ingestion, cleaning, normalization, and consolidation of heterogeneous `.xlsx` and `.csv` sales and inventory files from multiple branches into a single formatted Excel workbook.

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Problem Solved</h3>
      <ul>
        <li>Eliminates repetitive manual consolidation of branch spreadsheets with inconsistent headers, encodings, date formats, and currency formatting.</li>
        <li>Prevents a single corrupted or malformed file from crashing the entire batch run through configurable fault tolerance.</li>
        <li>Produces standardized management summaries (<strong>Sales by Branch</strong> and <strong>Critical Stock</strong>) alongside the full unified dataset.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>Target Audience</h3>
      <ul>
        <li>Operations, retail, and back-office teams consolidating recurring branch sales and stock reports locally.</li>
        <li>Data analysts and Python developers looking for a clean, typed, test-backed ETL architecture without heavy orchestration infrastructure.</li>
        <li>Technical reviewers evaluating modular Python packaging, vectorized Pandas transformations, logging, and CI automation.</li>
      </ul>
    </td>
  </tr>
</table>

> [!NOTE]
> The repository is published as **AutomatedDataPipeline**, while the internal Python package and CLI entry point defined in `pyproject.toml` are currently named `my-project` (`src/my_project/`). All commands and import paths in this documentation reflect the exact identifiers present in the codebase.

---

<a id="en-features"></a>
## Features & Engineering Highlights

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Vectorized ETL Core</h3>
      <ul>
        <li>100% vectorized Pandas transformations — <code>iterrows()</code> is never used.</li>
        <li>Normalizes column names to accent-free <code>snake_case</code>, maps bilingual/regional aliases (e.g., <code>QTD</code>, <code>TOTAL</code>, <code>Loja</code>, <code>Price</code>), and collapses duplicate aliased columns by keeping the first occurrence.</li>
        <li>Handles both Brazilian (<code>R$ 1.234,56</code>, <code>DD/MM/YYYY</code>) and international (<code>1,234.56</code>, <code>YYYY-MM-DD</code>) numeric and date formats, masking common null tokens (<code>n/a</code>, <code>null</code>, <code>-</code>, <code>--</code>, etc.).</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>Fault-Tolerant Ingestion</h3>
      <ul>
        <li>Automatically scans <code>INPUT_DIR</code> for <code>.xlsx</code> and <code>.csv</code> files in deterministic alphabetical order.</li>
        <li>Reads CSVs with automatic separator detection (<code>sep=None</code>, Python engine) and sequential encoding fallback (<code>utf-8</code> → <code>utf-8-sig</code> → <code>latin-1</code>).</li>
        <li>Logs corrupted, unreadable, or empty files and continues processing remaining files when <code>CONTINUE_ON_ERROR=true</code>.</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Multi-Sheet Excel Reporting</h3>
      <ul>
        <li>Exports three structured worksheets via <code>openpyxl</code>: <code>Consolidated</code>, <code>SalesByBranch</code>, and <code>CriticalStock</code> (all names configurable via environment variables).</li>
        <li>Automatically calculates and adjusts column widths per worksheet (capped at 60 characters) for immediate readability.</li>
        <li>Configurable critical stock threshold and null-handling rules (drop critical nulls, fill numeric and text defaults).</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>Observability &amp; Engineering Standards</h3>
      <ul>
        <li>Idempotent logging setup writing simultaneously to console (<code>stderr</code>) and a rotating audit file (<code>logs/execution.log</code>, 5 MB × 3 backups, UTF-8).</li>
        <li>Immutable <code>@dataclass(frozen=True)</code> configuration loaded from <code>.env</code> and environment variables via <code>python-dotenv</code>.</li>
        <li>Full static type annotations (<code>mypy</code> with <code>disallow_untyped_defs</code>), linting (<code>ruff</code>), Google-style docstrings, and automated CI across Python 3.10–3.12.</li>
      </ul>
    </td>
  </tr>
</table>

---

<a id="en-stack"></a>
## Tech Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=py,git,github,githubactions&theme=dark" alt="Core technologies: Python, Git, GitHub, GitHub Actions" />
</p>

<p align="center">
  <kbd>&nbsp;Pandas >=2.0.0&nbsp;</kbd>
  <kbd>&nbsp;OpenPyXL >=3.1.0&nbsp;</kbd>
  <kbd>&nbsp;python-dotenv >=1.0.0&nbsp;</kbd>
  <kbd>&nbsp;Pytest >=7.4.0&nbsp;</kbd>
  <kbd>&nbsp;pytest-cov >=4.1.0&nbsp;</kbd>
  <kbd>&nbsp;Ruff&nbsp;</kbd>
  <kbd>&nbsp;Mypy&nbsp;</kbd>
</p>

| Layer | Technology | Responsibility |
| :--- | :--- | :--- |
| **Language & Runtime** | Python `>=3.10` (`3.10`, `3.11`, `3.12`) | Core runtime, `src/` layout packaging (`setuptools`), CLI entry point |
| **Data Processing** | `pandas>=2.0.0` | Vectorized normalization, type coercion, null handling, concatenation, and aggregations |
| **Excel I/O** | `openpyxl>=3.1.0` | Reading `.xlsx` workbooks and exporting multi-sheet reports with auto-fitted column widths |
| **Configuration** | `python-dotenv>=1.0.0` + `dataclasses` | Loading `.env` files into an immutable `Settings` dataclass with typed parsers |
| **Audit Logging** | Python `logging` (`RotatingFileHandler`) | Dual console + rotating file logging (`5 MB`, 3 backups, UTF-8) |
| **Testing & Coverage** | `pytest>=7.4.0`, `pytest-cov>=4.1.0` | Isolated unit/orchestration tests with `tmp_path` fixtures and branch coverage |
| **Quality & CI/CD** | `ruff`, `mypy`, GitHub Actions | Linting, strict function typing checks, and multi-version test matrix on push/PR |

---

<a id="en-architecture"></a>
## Architecture & Execution Flows

### Layered Module Architecture

```mermaid
flowchart LR
    ENV[".env / Environment Variables"] --> CFG["config/settings.py<br/>Immutable Settings Dataclass"]
    CFG --> MAIN["src/my_project/main.py<br/>Pipeline Orchestrator & CLI"]

    MAIN --> LOG["services/logging_service.py<br/>Console + Rotating File Log"]
    MAIN --> FS["services/file_service.py<br/>Scan, Read CSV/XLSX, Export Excel"]
    MAIN --> CORE["core/data_processing.py<br/>Normalize, Consolidate, Summarize"]
    UTILS["utils/helpers.py<br/>Shared Utilities"] -.-> CORE

    IN[("input_data/<br/>*.xlsx & *.csv")] --> FS
    FS --> OUT[("output_data/<br/>consolidated_report.xlsx")]
    LOG --> LOGFILE[("logs/<br/>execution.log")]
```

### End-to-End Fault-Tolerant Pipeline Flow

```mermaid
flowchart TD
    A["Start CLI: my-project / main()"] --> B["Load Settings & Setup Logging"]
    B --> C{"input_data/ exists?"}
    C -- "No" --> ERR2["Log Error & Exit 2"]
    C -- "Yes" --> D["Scan .xlsx & .csv files"]
    D --> E{"Any files found?"}
    E -- "No" --> ERR1["Log Warning & Exit 1"]
    E -- "Yes" --> F["Loop over files"]

    F --> G["Read File (as str) & Normalize DataFrame"]
    G --> H{"File succeeded?"}
    H -- "Yes" --> I["Append normalized frame"]
    H -- "No" --> J{"CONTINUE_ON_ERROR=true?"}
    J -- "No" --> ERR2
    J -- "Yes" --> K["Log failure & skip file"]

    I --> L{"More files?"}
    K --> L
    L -- "Yes" --> F
    L -- "No" --> M{"At least 1 valid frame?"}
    M -- "No" --> ERR1
    M -- "Yes" --> N["consolidate_frames()"]
    N --> O["Build SalesByBranch & CriticalStock Summaries"]
    O --> P["export_report() with Auto-Fit Columns"]
    P --> Q["Log Audit Summary & Exit 0"]
```

<details>
<summary><strong>Click to view Pipeline Execution &amp; Exit-Code State Machine</strong></summary>

```mermaid
stateDiagram-v2
    [*] --> Initializing
    Initializing --> Scanning: Settings and logging ready
    Initializing --> Exit2: Missing input_dir or I/O error
    Scanning --> Exit1: No supported files found
    Scanning --> ProcessingFiles: Files discovered
    ProcessingFiles --> ProcessingFiles: Next file or skip on error
    ProcessingFiles --> Exit2: File failed in strict mode
    ProcessingFiles --> Exit1: Zero valid frames collected
    ProcessingFiles --> Consolidating: At least one valid frame
    Consolidating --> Exporting: Summaries generated
    Consolidating --> Exit2: Missing required columns
    Exporting --> Exit0: Excel report written
    Exporting --> Exit2: Export failure
    ProcessingFiles --> Exit130: KeyboardInterrupt
    Consolidating --> Exit130: KeyboardInterrupt
    Exporting --> Exit130: KeyboardInterrupt
    Exit0 --> [*]
    Exit1 --> [*]
    Exit2 --> [*]
    Exit130 --> [*]
```

</details>

### Modular Breakdown

- **`config/settings.py`**: Parses environment variables (with Brazilian/English boolean tokens and comma-safe floats) into a frozen `Settings` dataclass exposing helper `Path` properties (`input_path`, `output_path`, `log_path`, `output_file`, `log_file`).
- **`src/my_project/main.py`**: Coordinates directory validation, per-file exception handling (`_process_single_file`), consolidation, summary generation, Excel export, and process exit codes.
- **`src/my_project/core/data_processing.py`**: Implements `normalize_dataframe`, `consolidate_frames`, `build_sales_by_branch_summary`, and `build_critical_stock_summary`.
- **`src/my_project/services/file_service.py`**: Handles filesystem scanning (`find_input_files`), multi-encoding CSV and Excel ingestion (`read_data_file`), and multi-sheet Excel export (`export_report`).
- **`src/my_project/services/logging_service.py`**: Configures the `my_project` logger idempotently via `setup_logging` and provides `get_logger` for child modules.
- **`src/my_project/utils/helpers.py`**: Provides dependency-light helpers (`ensure_directory`, `slugify`, `safe_divide`, `format_currency`, `chunked`, `flatten`).

---

<a id="en-structure"></a>
## Project Structure

<details>
<summary><strong>Click to expand the complete repository file tree</strong></summary>

```text
AutomatedDataPipeline/
├── .github/
│   └── workflows/
│       └── tests.yml               # CI workflow: ruff, mypy, pytest (Python 3.10–3.12)
├── config/
│   └── settings.py                 # Immutable Settings dataclass & .env loader
├── data/
│   ├── processed/
│   │   └── .gitkeep
│   └── raw/
│       └── .gitkeep
├── docs/
│   └── .gitkeep
├── logs/
│   └── .gitkeep                    # Default directory for execution.log
├── scripts/
│   └── .gitkeep
├── src/
│   └── my_project/
│       ├── __init__.py             # Package version and metadata
│       ├── main.py                 # CLI entry point & pipeline orchestrator
│       ├── core/
│       │   ├── __init__.py
│       │   └── data_processing.py  # Vectorized normalization, consolidation & summaries
│       ├── services/
│       │   ├── __init__.py
│       │   ├── file_service.py     # Directory scan, CSV/XLSX readers & Excel exporter
│       │   └── logging_service.py  # Rotating file + stderr logging setup
│       └── utils/
│           ├── __init__.py
│           └── helpers.py          # Shared utility helpers
├── tests/
│   ├── conftest.py                 # Reusable pytest fixtures
│   └── test_main.py                # End-to-end orchestration & fault-tolerance tests
├── .env.example                    # Template with all 15 environment variables
├── .gitattributes                  # LF line-ending normalization
├── .gitignore                      # Ignores venvs, caches, logs, input/output data
├── CHANGELOG.md                    # Keep a Changelog history & planned roadmap
├── LICENSE                         # MIT License
├── pyproject.toml                  # Build metadata, CLI script, pytest/mypy/ruff config
└── requirements.txt                # Runtime & test dependencies
```

</details>

---

<a id="en-installation"></a>
## Prerequisites, Installation & Configuration

### Prerequisites

- **Python `3.10` or higher** (`3.10`, `3.11`, or `3.12` verified in CI)
- **Git** and **pip**

### Installation

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Standard Local Setup</h3>
      <p>Clone the repository, create a virtual environment, and install the package in editable mode:</p>
      <pre><code>git clone https://github.com/YohanVallier/AutomatedDataPipeline.git
cd AutomatedDataPipeline
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install --upgrade pip
pip install -e .</code></pre>
    </td>
    <td width="50%" valign="top">
      <h3>Development Setup (Tests, Lint &amp; Typing)</h3>
      <p>Install the package with development extras plus <code>ruff</code> and <code>mypy</code> to match CI:</p>
      <pre><code>git clone https://github.com/YohanVallier/AutomatedDataPipeline.git
cd AutomatedDataPipeline
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install --upgrade pip
pip install -e ".[dev]"
pip install ruff mypy</code></pre>
    </td>
  </tr>
</table>

### Configuration

Copy the environment template and adjust values as needed (all variables are optional; sensible defaults apply when unset):

```bash
cp .env.example .env
mkdir -p input_data
```

> [!TIP]
> Boolean variables accept case-insensitive tokens in both English and Portuguese (`true`/`false`, `1`/`0`, `yes`/`no`, `on`/`off`, `sim`/`nao`/`não`). Numeric variables accept either `.` or `,` as decimal separators.

<details>
<summary><strong>Click to view all 15 supported environment variables</strong></summary>

| Variable | Default | Description |
| :--- | :--- | :--- |
| `INPUT_DIR` | `input_data` | Directory scanned for incoming `.xlsx` and `.csv` files. |
| `OUTPUT_DIR` | `output_data` | Directory where the consolidated Excel workbook is written. |
| `OUTPUT_FILENAME` | `consolidated_report.xlsx` | Filename of the generated Excel report. |
| `LOG_DIR` | `logs` | Directory where the rotating audit log is stored. |
| `LOG_FILENAME` | `execution.log` | Name of the audit log file. |
| `LOG_LEVEL` | `INFO` | Logging verbosity (`DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`). |
| `NULL_NUMERIC_FILL_VALUE` | `0` (`0.0`) | Replacement value for nulls in numeric columns (`quantidade`, `valor`, `estoque`). |
| `NULL_TEXT_FILL_VALUE` | `UNKNOWN` | Replacement value for nulls in text columns (`filial`, `produto`). |
| `DROP_CRITICAL_NULLS` | `true` | Drops rows where critical columns (`data` or `filial`) are null. |
| `CRITICAL_STOCK_THRESHOLD` | `10` (`10.0`) | Strict threshold (`estoque < threshold`) used to flag critical stock items. |
| `SHEET_CONSOLIDATED` | `Consolidated` | Worksheet name for the unified normalized dataset. |
| `SHEET_SALES_BY_BRANCH` | `SalesByBranch` | Worksheet name for total sales and quantities grouped by branch. |
| `SHEET_CRITICAL_STOCK` | `CriticalStock` | Worksheet name for products below the critical stock threshold. |
| `CONTINUE_ON_ERROR` | `true` | When `true`, logs per-file failures and continues; when `false`, aborts immediately. |
| `ENVIRONMENT` | `development` | Runtime environment label (`development`, `staging`, `production`). |

</details>

---

<a id="en-usage"></a>
## Usage, CLI & Examples

Place your branch `.xlsx` and/or `.csv` spreadsheets inside `input_data/` (or the path defined in `INPUT_DIR`) and run the pipeline:

```bash
# Using the installed CLI entry point
my-project

# Or directly as a Python module
python -m my_project.main
```

### Exit Codes

| Code | Meaning | Typical Cause |
| :---: | :--- | :--- |
| `0` | **Success** | Report generated successfully (may include logged warnings if individual files failed under `CONTINUE_ON_ERROR=true`). |
| `1` | **No Processable Data** | `INPUT_DIR` contains no `.xlsx`/`.csv` files, or every discovered file failed/was empty. |
| `2` | **Unrecoverable Error** | Missing `INPUT_DIR`, strict failure (`CONTINUE_ON_ERROR=false`), missing required summary columns, export I/O error, or unexpected exception. |
| `130` | **Interrupted** | Execution manually stopped via `Ctrl+C` (`KeyboardInterrupt`). |

<details>
<summary><strong>Click to view accepted column aliases, normalization rules &amp; output schema</strong></summary>

The pipeline normalizes header names (stripping accents, lowercasing, converting to `snake_case`), collapses duplicate aliased columns (keeping the first occurrence), masks null sentinel strings (`""`, `n/a`, `na`, `null`, `none`, `nan`, `-`, `--`), and maps the following aliases into canonical columns:

| Canonical Column | Accepted Aliases (Normalized) | Output Type | Role in Pipeline |
| :--- | :--- | :--- | :--- |
| `data` | `data`, `data_venda`, `data_da_venda`, `dt`, `date` | `datetime64[ns]` | Critical column (dropped if null when enabled) |
| `filial` | `filial`, `loja`, `unidade`, `branch`, `store` | `string` | Critical column & grouping key for `SalesByBranch` |
| `produto` | `produto`, `descricao`, `descricao_produto`, `item`, `product` | `string` | Product label in `Consolidated` and `CriticalStock` |
| `quantidade` | `quantidade`, `qtd`, `qtde`, `qty`, `quantity` | `float64` | Aggregated as `total_quantidade` in `SalesByBranch` |
| `valor` | `valor`, `preco`, `preco_unitario`, `total`, `valor_total`, `value`, `price` | `float64` | Aggregated as `total_vendas` (sorted descending) |
| `estoque` | `estoque`, `estoque_atual`, `saldo`, `stock` | `float64` | Filtered by `< CRITICAL_STOCK_THRESHOLD` (sorted ascending) |

**Generated Excel Workbook (`output_data/consolidated_report.xlsx`):**
- **`Consolidated`**: All valid rows merged from every input file with standardized dates, floats, and null handling.
- **`SalesByBranch`**: `filial`, `total_vendas`, `total_quantidade` (sorted by `total_vendas` descending).
- **`CriticalStock`**: `filial`, `produto`, `estoque` for rows where `estoque < CRITICAL_STOCK_THRESHOLD` (sorted by `estoque` ascending).

</details>

<details>
<summary><strong>Click to view programmatic Python usage example</strong></summary>

```python
from config.settings import Settings
from my_project.main import run_pipeline

custom_settings = Settings(
    input_dir="data/raw",
    output_dir="data/processed",
    output_filename="weekly_report.xlsx",
    critical_stock_threshold=15.0,
    continue_on_error=True,
)

exit_code = run_pipeline(custom_settings)
print(f"Pipeline finished with exit code: {exit_code}")
```

</details>

---

<a id="en-testing"></a>
## Testing, Code Quality & CI/CD

### Running Checks Locally

```bash
# Run the test suite with branch coverage (branch = true in pyproject.toml)
pytest --cov=src/my_project --cov-report=term-missing

# Lint source and test files (rules: E, F, I, N, W, UP, B, C4, SIM)
ruff check src tests

# Static type checking (disallow_untyped_defs & warn_return_any enabled)
mypy src/my_project
```

### Automated CI Pipeline (`.github/workflows/tests.yml`)

Triggered on `push` and `pull_request` to `main`, `master`, and `develop` (plus manual `workflow_dispatch`), with concurrency cancellation enabled and least-privilege `contents: read` permissions:

| Job | Python Matrix | Steps Executed | Artifacts |
| :--- | :---: | :--- | :--- |
| **`lint-and-type-check`** | `3.10`, `3.11`, `3.12` | `pip install -e ".[dev]"`, `ruff check src tests`, `mypy src/my_project` | — |
| **`test`** *(depends on lint)* | `3.10`, `3.11`, `3.12` | `pytest --cov=src/my_project --cov-report=term-missing --cov-report=xml` | `coverage.xml` (Python `3.12`, 7-day retention) |

The existing test suite (`tests/test_main.py` with shared fixtures in `tests/conftest.py`) includes **14 unit tests** covering valid CSV/XLSX normalization, missing/empty/corrupt files, strict vs. fault-tolerant modes, audit log creation, and CLI exit code mapping (`0`, `1`, `2`, `130`).

---

<a id="en-roadmap"></a>
## Security, Limitations & Roadmap

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Security &amp; Operational Hygiene</h3>
      <ul>
        <li><strong>Local-first processing:</strong> No external network calls or cloud uploads; spreadsheets stay strictly on local disk.</li>
        <li><strong>Version control isolation:</strong> <code>.gitignore</code> blocks <code>.env</code>, <code>*.xlsx</code>, <code>*.csv</code>, <code>input_data/</code>, <code>output_data/</code>, and <code>logs/*.log</code> to prevent accidental data leaks.</li>
        <li><strong>Defensive I/O &amp; CI permissions:</strong> Explicit exception handling for permissions/memory/parsing errors and <code>contents: read</code> in GitHub Actions.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>Current Limitations</h3>
      <ul>
        <li><strong>File formats:</strong> Supports <code>.xlsx</code> and <code>.csv</code> only; legacy binary <code>.xls</code> files are not supported yet.</li>
        <li><strong>Flat directory scan:</strong> <code>find_input_files()</code> scans only the top level of <code>INPUT_DIR</code> (non-recursive).</li>
        <li><strong>Fixed CSV encoding list:</strong> Tries <code>utf-8</code>, <code>utf-8-sig</code>, and <code>latin-1</code> in order instead of automatic charset detection.</li>
        <li><strong>Package naming &amp; test scope:</strong> Package metadata still uses <code>my-project</code> / <code>my_project</code>, and unit tests are currently concentrated in <code>tests/test_main.py</code>.</li>
      </ul>
    </td>
  </tr>
</table>

> [!WARNING]
> Never commit real `.env` files or spreadsheets containing sensitive business data. Keep operational files inside git-ignored directories (`input_data/`, `output_data/`, `data/raw/`, `data/processed/`).

### Planned Roadmap (from `CHANGELOG.md`)

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Input Compatibility</h3>
      <ul>
        <li>Add support for legacy Excel <code>.xls</code> files.</li>
        <li>Implement automatic encoding detection for CSV files.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>Reporting &amp; Distribution</h3>
      <ul>
        <li>Generate embedded summary charts inside the consolidated Excel report.</li>
        <li>Package the CLI as a standalone executable using PyInstaller.</li>
      </ul>
    </td>
  </tr>
</table>

---

<a id="en-license"></a>
## License

Distributed under the **MIT License**. See [LICENSE](LICENSE) for full terms.

<div align="center">
  <p>
    <a href="#top"><kbd>&nbsp;↑ Back to Top&nbsp;</kbd></a>
    &nbsp;
    <a href="#portugues"><kbd>&nbsp;🇧🇷 Ler em Português (Brasil)&nbsp;</kbd></a>
  </p>
</div>

---

<a id="portugues"></a>

<div align="center">

<h1>AutomatedDataPipeline</h1>

<p>
  <strong>Pipeline ETL local em Python, tolerante a falhas, para consolidar planilhas de vendas e estoque de múltiplas filiais em relatórios Excel auditáveis com múltiplas abas.</strong>
</p>

<p>
  <a href="#english"><kbd>&nbsp;🇺🇸 English&nbsp;</kbd></a>
  &nbsp;
  <a href="#portugues"><kbd>&nbsp;🇧🇷 Português (Brasil)&nbsp;</kbd></a>
</p>

<p>
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=8B5CF6&center=true&vCenter=true&width=780&lines=Pipeline+ETL+Vetorizado+para+Vendas+%26+Estoque;Consolidacao+Tolerante+a+Falhas+de+CSV+%26+Excel;Relatorios+Multi-Aba+com+Logs+e+CI+Automatizado" alt="Cabeçalho animado do AutomatedDataPipeline" />
</p>

<p>
  <kbd>&nbsp;Python 3.10+&nbsp;</kbd>
  <kbd>&nbsp;Pandas 2.0+&nbsp;</kbd>
  <kbd>&nbsp;OpenPyXL&nbsp;</kbd>
  <kbd>&nbsp;Pytest&nbsp;</kbd>
  <kbd>&nbsp;Ruff&nbsp;</kbd>
  <kbd>&nbsp;Mypy&nbsp;</kbd>
  <kbd>&nbsp;GitHub Actions&nbsp;</kbd>
  <kbd>&nbsp;Licença MIT&nbsp;</kbd>
</p>

<p>
  <a href="#pt-instalacao"><kbd>&nbsp;Início Rápido&nbsp;</kbd></a>
  &nbsp;
  <a href="#pt-arquitetura"><kbd>&nbsp;Arquitetura&nbsp;</kbd></a>
  &nbsp;
  <a href="#pt-uso"><kbd>&nbsp;CLI e Códigos de Saída&nbsp;</kbd></a>
  &nbsp;
  <a href="#pt-testes"><kbd>&nbsp;Testes e CI&nbsp;</kbd></a>
  &nbsp;
  <a href="CHANGELOG.md"><kbd>&nbsp;Changelog&nbsp;</kbd></a>
</p>

</div>

---

## Sumário

- [Visão Geral](#pt-visao-geral)
- [Funcionalidades e Diferenciais de Engenharia](#pt-funcionalidades)
- [Stack Tecnológica](#pt-stack)
- [Arquitetura e Fluxos de Execução](#pt-arquitetura)
- [Estrutura do Projeto](#pt-estrutura)
- [Pré-requisitos, Instalação e Configuração](#pt-instalacao)
- [Uso, CLI e Exemplos](#pt-uso)
- [Testes, Qualidade de Código e CI/CD](#pt-testes)
- [Segurança, Limitações e Roadmap](#pt-roadmap)
- [Licença](#pt-licenca)

---

<a id="pt-visao-geral"></a>
## Visão Geral

O **AutomatedDataPipeline** é um pipeline de dados modular em linha de comando (CLI), desenvolvido em Python para automatizar a ingestão, limpeza, normalização e consolidação de arquivos heterogêneos `.xlsx` e `.csv` de vendas e estoque de múltiplas filiais em uma única pasta de trabalho Excel formatada.

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Problema Resolvido</h3>
      <ul>
        <li>Elimina a consolidação manual repetitiva de planilhas de filiais com cabeçalhos divergentes, codificações distintas, datas mistas e valores monetários formatados.</li>
        <li>Evita que um único arquivo corrompido ou malformado interrompa todo o processamento em lote, por meio de tolerância a falhas configurável.</li>
        <li>Gera automaticamente visões gerenciais padronizadas (<strong>Vendas por Filial</strong> e <strong>Estoque Crítico</strong>) junto à base consolidada completa.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>Público-Alvo</h3>
      <ul>
        <li>Equipes de operações, varejo e back-office que consolidam relatórios recorrentes de vendas e estoque localmente.</li>
        <li>Analistas de dados e desenvolvedores Python que buscam uma arquitetura ETL limpa, tipada e testada sem infraestrutura pesada de orquestração.</li>
        <li>Avaliadores técnicos interessados em empacotamento moderno em Python, transformações vetorizadas com Pandas, auditoria por logs e CI automatizado.</li>
      </ul>
    </td>
  </tr>
</table>

> [!NOTE]
> O repositório é publicado como **AutomatedDataPipeline**, enquanto o pacote Python interno e o ponto de entrada CLI definidos no `pyproject.toml` utilizam atualmente o identificador `my-project` (`src/my_project/`). Todos os comandos e caminhos de importação desta documentação refletem fielmente os nomes reais do código-fonte.

---

<a id="pt-funcionalidades"></a>
## Funcionalidades e Diferenciais de Engenharia

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Núcleo ETL Vetorizado</h3>
      <ul>
        <li>Transformações 100% vetorizadas em Pandas — o método <code>iterrows()</code> nunca é utilizado.</li>
        <li>Normaliza cabeçalhos para <code>snake_case</code> sem acentos, mapeia aliases regionais e bilíngues (ex.: <code>QTD</code>, <code>TOTAL</code>, <code>Loja</code>, <code>Price</code>) e remove colunas duplicadas mantendo a primeira ocorrência.</li>
        <li>Trata automaticamente formatos brasileiros (<code>R$ 1.234,56</code>, <code>DD/MM/AAAA</code>) e internacionais (<code>1,234.56</code>, <code>AAAA-MM-DD</code>) de números e datas, mascarando tokens nulos comuns (<code>n/a</code>, <code>null</code>, <code>-</code>, <code>--</code>, etc.).</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>Ingestão Tolerante a Falhas</h3>
      <ul>
        <li>Varre automaticamente o diretório <code>INPUT_DIR</code> em busca de arquivos <code>.xlsx</code> e <code>.csv</code> em ordem alfabética determinística.</li>
        <li>Lê arquivos CSV com detecção automática de separador (<code>sep=None</code>, engine Python) e fallback sequencial de codificação (<code>utf-8</code> → <code>utf-8-sig</code> → <code>latin-1</code>).</li>
        <li>Registra arquivos corrompidos, ilegíveis ou vazios no log e segue processando os demais quando <code>CONTINUE_ON_ERROR=true</code>.</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>Relatório Excel Multi-Aba</h3>
      <ul>
        <li>Exporta três abas estruturadas via <code>openpyxl</code>: <code>Consolidated</code>, <code>SalesByBranch</code> e <code>CriticalStock</code> (todas renomeáveis via variáveis de ambiente).</li>
        <li>Calcula e ajusta automaticamente a largura das colunas em cada aba (limite de 60 caracteres) para leitura imediata.</li>
        <li>Regras configuráveis para limiar de estoque crítico e tratamento de nulos (descarte em colunas críticas e preenchimento padrão para números e textos).</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>Observabilidade e Boas Práticas</h3>
      <ul>
        <li>Configuração idempotente de logs gravando simultaneamente no console (<code>stderr</code>) e em arquivo rotativo de auditoria (<code>logs/execution.log</code>, 5 MB × 3 backups, UTF-8).</li>
        <li>Configuração imutável via <code>@dataclass(frozen=True)</code> carregada de <code>.env</code> e variáveis de ambiente com <code>python-dotenv</code>.</li>
        <li>Tipagem estática completa (<code>mypy</code> com <code>disallow_untyped_defs</code>), linting (<code>ruff</code>), docstrings no padrão Google e CI automatizado em Python 3.10–3.12.</li>
      </ul>
    </td>
  </tr>
</table>

---

<a id="pt-stack"></a>
## Stack Tecnológica

<p align="center">
  <img src="https://skillicons.dev/icons?i=py,git,github,githubactions&theme=dark" alt="Tecnologias principais: Python, Git, GitHub, GitHub Actions" />
</p>

<p align="center">
  <kbd>&nbsp;Pandas >=2.0.0&nbsp;</kbd>
  <kbd>&nbsp;OpenPyXL >=3.1.0&nbsp;</kbd>
  <kbd>&nbsp;python-dotenv >=1.0.0&nbsp;</kbd>
  <kbd>&nbsp;Pytest >=7.4.0&nbsp;</kbd>
  <kbd>&nbsp;pytest-cov >=4.1.0&nbsp;</kbd>
  <kbd>&nbsp;Ruff&nbsp;</kbd>
  <kbd>&nbsp;Mypy&nbsp;</kbd>
</p>

| Camada | Tecnologia | Responsabilidade |
| :--- | :--- | :--- |
| **Linguagem e Runtime** | Python `>=3.10` (`3.10`, `3.11`, `3.12`) | Runtime principal, empacotamento em layout `src/` (`setuptools`) e comando CLI |
| **Processamento de Dados** | `pandas>=2.0.0` | Normalização vetorizada, coerção de tipos, tratamento de nulos, concatenação e agregações |
| **Entrada/Saída Excel** | `openpyxl>=3.1.0` | Leitura de arquivos `.xlsx` e exportação de relatórios multi-aba com autoajuste de colunas |
| **Configuração** | `python-dotenv>=1.0.0` + `dataclasses` | Leitura de arquivos `.env` para dataclass imutável `Settings` com parsers tipados |
| **Logging de Auditoria** | Python `logging` (`RotatingFileHandler`) | Logging simultâneo em console e arquivo rotativo (`5 MB`, 3 backups, UTF-8) |
| **Testes e Cobertura** | `pytest>=7.4.0`, `pytest-cov>=4.1.0` | Testes unitários e de orquestração isolados com fixtures `tmp_path` e cobertura por branch |
| **Qualidade e CI/CD** | `ruff`, `mypy`, GitHub Actions | Linting, checagem estrita de tipos e matriz de testes multi-versão em push/PR |

---

<a id="pt-arquitetura"></a>
## Arquitetura e Fluxos de Execução

### Arquitetura Modular em Camadas

```mermaid
flowchart LR
    ENV[".env / Variáveis de Ambiente"] --> CFG["config/settings.py<br/>Dataclass Settings Imutável"]
    CFG --> MAIN["src/my_project/main.py<br/>Orquestrador do Pipeline e CLI"]

    MAIN --> LOG["services/logging_service.py<br/>Console + Log Rotativo"]
    MAIN --> FS["services/file_service.py<br/>Varredura, Leitura CSV/XLSX, Exportação Excel"]
    MAIN --> CORE["core/data_processing.py<br/>Normalização, Consolidação e Resumos"]
    UTILS["utils/helpers.py<br/>Utilitários Compartilhados"] -.-> CORE

    IN[("input_data/<br/>*.xlsx e *.csv")] --> FS
    FS --> OUT[("output_data/<br/>consolidated_report.xlsx")]
    LOG --> LOGFILE[("logs/<br/>execution.log")]
```

### Fluxo de Execução Ponta a Ponta (Tolerante a Falhas)

```mermaid
flowchart TD
    A["Iniciar CLI: my-project / main()"] --> B["Carregar Settings e Configurar Logging"]
    B --> C{"input_data/ existe?"}
    C -- "Não" --> ERR2["Registrar Erro e Sair com Código 2"]
    C -- "Sim" --> D["Varrer arquivos .xlsx e .csv"]
    D --> E{"Algum arquivo encontrado?"}
    E -- "Não" --> ERR1["Registrar Aviso e Sair com Código 1"]
    E -- "Sim" --> F["Iterar sobre os arquivos"]

    F --> G["Ler Arquivo (como str) e Normalizar DataFrame"]
    G --> H{"Arquivo processado?"}
    H -- "Sim" --> I["Adicionar DataFrame normalizado"]
    H -- "Não" --> J{"CONTINUE_ON_ERROR=true?"}
    J -- "Não" --> ERR2
    J -- "Sim" --> K["Registrar falha e pular arquivo"]

    I --> L{"Mais arquivos?"}
    K --> L
    L -- "Sim" --> F
    L -- "Não" --> M{"Ao menos 1 frame válido?"}
    M -- "Não" --> ERR1
    M -- "Sim" --> N["consolidate_frames()"]
    N --> O["Gerar Resumos SalesByBranch e CriticalStock"]
    O --> P["export_report() com Autoajuste de Colunas"]
    P --> Q["Registrar Auditoria Final e Sair com Código 0"]
```

<details>
<summary><strong>Clique para ver a Máquina de Estados e Códigos de Saída do Pipeline</strong></summary>

```mermaid
stateDiagram-v2
    [*] --> Inicializando
    Inicializando --> Varrendo: Settings e logging prontos
    Inicializando --> Saida2: Diretorio ausente ou erro de I/O
    Varrendo --> Saida1: Nenhum arquivo suportado encontrado
    Varrendo --> ProcessandoArquivos: Arquivos encontrados
    ProcessandoArquivos --> ProcessandoArquivos: Proximo arquivo ou pular falha
    ProcessandoArquivos --> Saida2: Falha em modo estrito
    ProcessandoArquivos --> Saida1: Nenhum frame valido coletado
    ProcessandoArquivos --> Consolidando: Ao menos um frame valido
    Consolidando --> Exportando: Resumos gerados
    Consolidando --> Saida2: Colunas obrigatorias ausentes
    Exportando --> Saida0: Relatorio Excel gravado
    Exportando --> Saida2: Falha na exportacao
    ProcessandoArquivos --> Saida130: KeyboardInterrupt
    Consolidando --> Saida130: KeyboardInterrupt
    Exportando --> Saida130: KeyboardInterrupt
    Saida0 --> [*]
    Saida1 --> [*]
    Saida2 --> [*]
    Saida130 --> [*]
```

</details>

### Resumo Modular

- **`config/settings.py`**: Faz o parsing de variáveis de ambiente (aceitando tokens booleanos em português/inglês e decimais com vírgula ou ponto) em uma dataclass congelada `Settings` com propriedades `Path` (`input_path`, `output_path`, `log_path`, `output_file`, `log_file`).
- **`src/my_project/main.py`**: Coordena validação de diretórios, isolamento de falhas por arquivo (`_process_single_file`), consolidação, geração de resumos, exportação Excel e códigos de saída do processo.
- **`src/my_project/core/data_processing.py`**: Implementa `normalize_dataframe`, `consolidate_frames`, `build_sales_by_branch_summary` e `build_critical_stock_summary`.
- **`src/my_project/services/file_service.py`**: Gerencia varredura de arquivos (`find_input_files`), leitura de CSV multi-encoding e Excel (`read_data_file`), e exportação multi-aba (`export_report`).
- **`src/my_project/services/logging_service.py`**: Configura o logger `my_project` de forma idempotente via `setup_logging` e expõe `get_logger` para módulos filhos.
- **`src/my_project/utils/helpers.py`**: Reúne utilitários leves sem dependências externas (`ensure_directory`, `slugify`, `safe_divide`, `format_currency`, `chunked`, `flatten`).

---

<a id="pt-estrutura"></a>
## Estrutura do Projeto

<details>
<summary><strong>Clique para expandir a árvore completa de diretórios do repositório</strong></summary>

```text
AutomatedDataPipeline/
├── .github/
│   └── workflows/
│       └── tests.yml               # Workflow CI: ruff, mypy, pytest (Python 3.10–3.12)
├── config/
│   └── settings.py                 # Dataclass Settings imutável e loader de .env
├── data/
│   ├── processed/
│   │   └── .gitkeep
│   └── raw/
│       └── .gitkeep
├── docs/
│   └── .gitkeep
├── logs/
│   └── .gitkeep                    # Diretório padrão para execution.log
├── scripts/
│   └── .gitkeep
├── src/
│   └── my_project/
│       ├── __init__.py             # Versão e metadados do pacote
│       ├── main.py                 # Ponto de entrada CLI e orquestrador do pipeline
│       ├── core/
│       │   ├── __init__.py
│       │   └── data_processing.py  # Normalização vetorizada, consolidação e resumos
│       ├── services/
│       │   ├── __init__.py
│       │   ├── file_service.py     # Varredura, leitura CSV/XLSX e exportação Excel
│       │   └── logging_service.py  # Logging rotativo em arquivo + stderr
│       └── utils/
│           ├── __init__.py
│           └── helpers.py          # Funções auxiliares compartilhadas
├── tests/
│   ├── conftest.py                 # Fixtures reutilizáveis do pytest
│   └── test_main.py                # Testes de orquestração ponta a ponta e tolerância a falhas
├── .env.example                    # Modelo com todas as 15 variáveis de ambiente
├── .gitattributes                  # Normalização de quebras de linha LF
├── .gitignore                      # Ignora venvs, caches, logs e arquivos de entrada/saída
├── CHANGELOG.md                    # Histórico (Keep a Changelog) e itens planejados
├── LICENSE                         # Licença MIT
├── pyproject.toml                  # Metadados de build, script CLI, config pytest/mypy/ruff
└── requirements.txt                # Dependências de execução e testes
```

</details>

---

<a id="pt-instalacao"></a>
## Pré-requisitos, Instalação e Configuração

### Pré-requisitos

- **Python `3.10` ou superior** (`3.10`, `3.11` e `3.12` validados no CI)
- **Git** e **pip**

### Instalação

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Instalação Local Padrão</h3>
      <p>Clone o repositório, crie um ambiente virtual e instale o pacote em modo editável:</p>
      <pre><code>git clone https://github.com/YohanVallier/AutomatedDataPipeline.git
cd AutomatedDataPipeline
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install --upgrade pip
pip install -e .</code></pre>
    </td>
    <td width="50%" valign="top">
      <h3>Ambiente de Desenvolvimento (Testes, Lint e Tipagem)</h3>
      <p>Instale as dependências extras de desenvolvimento junto com <code>ruff</code> e <code>mypy</code> para espelhar o CI:</p>
      <pre><code>git clone https://github.com/YohanVallier/AutomatedDataPipeline.git
cd AutomatedDataPipeline
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install --upgrade pip
pip install -e ".[dev]"
pip install ruff mypy</code></pre>
    </td>
  </tr>
</table>

### Configuração

Copie o arquivo modelo de variáveis de ambiente e ajuste os valores conforme necessário (todas as variáveis são opcionais; padrões seguros são aplicados quando omitidas):

```bash
cp .env.example .env
mkdir -p input_data
```

> [!TIP]
> Variáveis booleanas aceitam valores sem diferenciação de maiúsculas/minúsculas em português e inglês (`true`/`false`, `1`/`0`, `yes`/`no`, `on`/`off`, `sim`/`nao`/`não`). Variáveis numéricas aceitam tanto `.` quanto `,` como separador decimal.

<details>
<summary><strong>Clique para visualizar todas as 15 variáveis de ambiente suportadas</strong></summary>

| Variável | Padrão | Descrição |
| :--- | :--- | :--- |
| `INPUT_DIR` | `input_data` | Diretório monitorado para arquivos `.xlsx` e `.csv` de entrada. |
| `OUTPUT_DIR` | `output_data` | Diretório onde o relatório Excel consolidado será salvo. |
| `OUTPUT_FILENAME` | `consolidated_report.xlsx` | Nome do arquivo Excel gerado. |
| `LOG_DIR` | `logs` | Diretório onde o arquivo de log rotativo é gravado. |
| `LOG_FILENAME` | `execution.log` | Nome do arquivo de log de auditoria. |
| `LOG_LEVEL` | `INFO` | Nível de detalhamento do log (`DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`). |
| `NULL_NUMERIC_FILL_VALUE` | `0` (`0.0`) | Valor de preenchimento para nulos em colunas numéricas (`quantidade`, `valor`, `estoque`). |
| `NULL_TEXT_FILL_VALUE` | `UNKNOWN` | Valor de preenchimento para nulos em colunas de texto (`filial`, `produto`). |
| `DROP_CRITICAL_NULLS` | `true` | Descarta linhas com valores nulos em colunas críticas (`data` ou `filial`). |
| `CRITICAL_STOCK_THRESHOLD` | `10` (`10.0`) | Limiar estrito (`estoque < limiar`) para sinalizar itens com estoque crítico. |
| `SHEET_CONSOLIDATED` | `Consolidated` | Nome da aba com os dados unificados e normalizados. |
| `SHEET_SALES_BY_BRANCH` | `SalesByBranch` | Nome da aba com o total de vendas e quantidade agrupados por filial. |
| `SHEET_CRITICAL_STOCK` | `CriticalStock` | Nome da aba com produtos abaixo do limiar de estoque crítico. |
| `CONTINUE_ON_ERROR` | `true` | Quando `true`, registra falhas individuais e continua; quando `false`, aborta imediatamente. |
| `ENVIRONMENT` | `development` | Identificador do ambiente de execução (`development`, `staging`, `production`). |

</details>

---

<a id="pt-uso"></a>
## Uso, CLI e Exemplos

Coloque as planilhas `.xlsx` e/ou `.csv` das filiais em `input_data/` (ou no caminho definido em `INPUT_DIR`) e execute o pipeline:

```bash
# Usando o comando CLI instalado
my-project

# Ou diretamente como módulo Python
python -m my_project.main
```

### Códigos de Saída (Exit Codes)

| Código | Significado | Causa Típica |
| :---: | :--- | :--- |
| `0` | **Sucesso** | Relatório gerado com êxito (pode conter avisos no log caso algum arquivo tenha falhado com `CONTINUE_ON_ERROR=true`). |
| `1` | **Sem Dados Processáveis** | `INPUT_DIR` não possui arquivos `.xlsx`/`.csv`, ou todos os arquivos encontrados estavam vazios/corrompidos. |
| `2` | **Erro Irrecuperável** | `INPUT_DIR` inexistente, falha em modo estrito (`CONTINUE_ON_ERROR=false`), colunas obrigatórias ausentes nos resumos, erro de escrita ou exceção inesperada. |
| `130` | **Interrompido** | Execução interrompida manualmente via `Ctrl+C` (`KeyboardInterrupt`). |

<details>
<summary><strong>Clique para ver aliases de colunas, regras de normalização e esquema do relatório</strong></summary>

O pipeline normaliza os cabeçalhos (remove acentos, converte para minúsculas e aplica `snake_case`), remove colunas duplicadas resultantes de aliases (mantendo a primeira ocorrência), mascara strings sentinela de nulo (`""`, `n/a`, `na`, `null`, `none`, `nan`, `-`, `--`) e mapeia os aliases abaixo para colunas canônicas:

| Coluna Canônica | Aliases Aceitos (Normalizados) | Tipo de Saída | Papel no Pipeline |
| :--- | :--- | :--- | :--- |
| `data` | `data`, `data_venda`, `data_da_venda`, `dt`, `date` | `datetime64[ns]` | Coluna crítica (linha descartada se nula quando habilitado) |
| `filial` | `filial`, `loja`, `unidade`, `branch`, `store` | `string` | Coluna crítica e chave de agrupamento em `SalesByBranch` |
| `produto` | `produto`, `descricao`, `descricao_produto`, `item`, `product` | `string` | Identificação do produto em `Consolidated` e `CriticalStock` |
| `quantidade` | `quantidade`, `qtd`, `qtde`, `qty`, `quantity` | `float64` | Agregada como `total_quantidade` em `SalesByBranch` |
| `valor` | `valor`, `preco`, `preco_unitario`, `total`, `valor_total`, `value`, `price` | `float64` | Agregada como `total_vendas` (ordenada de forma decrescente) |
| `estoque` | `estoque`, `estoque_atual`, `saldo`, `stock` | `float64` | Filtrada por `< CRITICAL_STOCK_THRESHOLD` (ordenada crescente) |

**Pasta de Trabalho Excel Gerada (`output_data/consolidated_report.xlsx`):**
- **`Consolidated`**: Todos os registros válidos consolidados com datas, valores numéricos e nulos padronizados.
- **`SalesByBranch`**: `filial`, `total_vendas`, `total_quantidade` (ordenado por `total_vendas` decrescente).
- **`CriticalStock`**: `filial`, `produto`, `estoque` para registros com `estoque < CRITICAL_STOCK_THRESHOLD` (ordenado por `estoque` crescente).

</details>

<details>
<summary><strong>Clique para ver um exemplo de uso programático em Python</strong></summary>

```python
from config.settings import Settings
from my_project.main import run_pipeline

configuracao = Settings(
    input_dir="data/raw",
    output_dir="data/processed",
    output_filename="relatorio_semanal.xlsx",
    critical_stock_threshold=15.0,
    continue_on_error=True,
)

exit_code = run_pipeline(configuracao)
print(f"Pipeline finalizado com código de saída: {exit_code}")
```

</details>

---

<a id="pt-testes"></a>
## Testes, Qualidade de Código e CI/CD

### Executando Verificações Localmente

```bash
# Executar a suíte de testes com cobertura por branch (branch = true no pyproject.toml)
pytest --cov=src/my_project --cov-report=term-missing

# Verificar lint no código-fonte e nos testes (regras: E, F, I, N, W, UP, B, C4, SIM)
ruff check src tests

# Verificar tipagem estática (disallow_untyped_defs e warn_return_any habilitados)
mypy src/my_project
```

### Pipeline de CI Automatizado (`.github/workflows/tests.yml`)

Disparado em `push` e `pull_request` nas branches `main`, `master` e `develop` (além de disparo manual via `workflow_dispatch`), com cancelamento de execuções concorrentes e permissão mínima `contents: read`:

| Job | Matriz Python | Etapas Executadas | Artefatos |
| :--- | :---: | :--- | :--- |
| **`lint-and-type-check`** | `3.10`, `3.11`, `3.12` | `pip install -e ".[dev]"`, `ruff check src tests`, `mypy src/my_project` | — |
| **`test`** *(depende do lint)* | `3.10`, `3.11`, `3.12` | `pytest --cov=src/my_project --cov-report=term-missing --cov-report=xml` | `coverage.xml` (Python `3.12`, retenção de 7 dias) |

A suíte atual (`tests/test_main.py` com fixtures compartilhadas em `tests/conftest.py`) contém **14 testes unitários** cobrindo normalização de CSV/XLSX válidos, arquivos ausentes/vazios/corrompidos, modo estrito vs. tolerante a falhas, geração de log de auditoria e códigos de saída da CLI (`0`, `1`, `2`, `130`).

---

<a id="pt-roadmap"></a>
## Segurança, Limitações e Roadmap

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Segurança e Higiene Operacional</h3>
      <ul>
        <li><strong>Processamento 100% local:</strong> Sem chamadas externas de rede ou envio para nuvem; as planilhas permanecem exclusivamente em disco local.</li>
        <li><strong>Isolamento no Git:</strong> O <code>.gitignore</code> bloqueia <code>.env</code>, <code>*.xlsx</code>, <code>*.csv</code>, <code>input_data/</code>, <code>output_data/</code> e <code>logs/*.log</code> para evitar vazamento acidental de dados.</li>
        <li><strong>I/O defensivo e permissões no CI:</strong> Tratamento explícito de erros de permissão, memória e parsing, além de escopo mínimo <code>contents: read</code> no GitHub Actions.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>Limitações Atuais</h3>
      <ul>
        <li><strong>Formatos de entrada:</strong> Suporta apenas <code>.xlsx</code> e <code>.csv</code>; arquivos legados <code>.xls</code> ainda não são suportados.</li>
        <li><strong>Varredura não recursiva:</strong> <code>find_input_files()</code> lê apenas arquivos no primeiro nível de <code>INPUT_DIR</code>.</li>
        <li><strong>Lista fixa de encodings CSV:</strong> Testa <code>utf-8</code>, <code>utf-8-sig</code> e <code>latin-1</code> em ordem fixa, sem detecção automática de charset.</li>
        <li><strong>Nomenclatura e cobertura modular:</strong> Os metadados em <code>pyproject.toml</code> ainda usam <code>my-project</code> / <code>my_project</code>, e os testes atuais concentram-se em <code>tests/test_main.py</code>.</li>
      </ul>
    </td>
  </tr>
</table>

> [!WARNING]
> Nunca faça commit de arquivos `.env` reais ou planilhas contendo dados comerciais sensíveis. Mantenha os arquivos operacionais nos diretórios ignorados pelo Git (`input_data/`, `output_data/`, `data/raw/`, `data/processed/`).

### Roadmap Planejado (conforme `CHANGELOG.md`)

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>Compatibilidade de Entrada</h3>
      <ul>
        <li>Adicionar suporte a arquivos Excel legados no formato <code>.xls</code>.</li>
        <li>Implementar detecção automática de encoding para arquivos CSV.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3>Relatórios e Distribuição</h3>
      <ul>
        <li>Gerar gráficos de resumo incorporados ao relatório Excel consolidado.</li>
        <li>Empacotar a CLI em executável standalone com PyInstaller.</li>
      </ul>
    </td>
  </tr>
</table>

---

<a id="pt-licenca"></a>
## Licença

Distribuído sob a **Licença MIT**. Consulte o arquivo [LICENSE](LICENSE) para os termos completos.

<div align="center">
  <p>
    <a href="#top"><kbd>&nbsp;↑ Voltar ao Topo&nbsp;</kbd></a>
    &nbsp;
    <a href="#english"><kbd>&nbsp;🇺🇸 Read in English&nbsp;</kbd></a>
  </p>
</div>