# Scanned PDFs with Marker (accurate mode)

Distilled from what Hermes learned converting 2609.24974v1 with Marker 2.2.0 on this
laptop (November 2026). Only for PDFs with no real text layer, and only after Brian says
go. Pin and record the Marker version you use.

## Install on Windows

If installation fails because a pinned Pillow release lacks a Windows wheel for the
active Python (for example, Marker 2.2.0 pins Pillow 10.4.0, which fails on Python
3.14), use a separate Python 3.12 sandbox instead of compiling Pillow or changing
Hermes's runtime/dependency pins. `hermes pm environment --help` must be checked
before assuming it supports an interpreter-selection flag. If it does not, locate
the bundled `uv.exe` under the active Hermes tools directory and create a
caller-owned scratch venv:

```bash
"$UV" venv --python 3.12 "<scratch>/marker-converter/.venv"
"$UV" pip install --python "<scratch>/marker-converter/.venv/Scripts/python.exe" 'marker-pdf==2.2.0'
```

Resolve concrete native paths before running these commands; on Windows use
`C:/...` paths for native executables. This is an independent tool sandbox, not an
installation into Hermes or into a PM-owned environment. Pin and record the actual
converter version so comparisons are reproducible.

## HTML tables and images

For Markdown containing HTML tables, pass `html_tables_in_markdown: True` to the
Marker converter; do not select the all-HTML document renderer. Use the native
output saver for current Marker versions, whose `rendered.images` values are PIL
images rather than bytes (the older helper's byte-write image branch is unsuitable
for these values):

```python
from pathlib import Path
from marker.converters.pdf import PdfConverter
from marker.models import create_model_dict, shutdown_models
from marker.output import save_output

config = {
    "output_format": "markdown",
    "html_tables_in_markdown": True,
    "use_llm": False,
    "pdftext_workers": 1,
    "paginate_output": True,
}
models = create_model_dict()
try:
    converter = PdfConverter(artifact_dict=models, config=config)
    rendered = converter("input.pdf")
    Path("output").mkdir(parents=True, exist_ok=True)
    save_output(rendered, "output", "input-marker")
finally:
    shutdown_models(models)
```

Inspect the installed version's `mode` defaults rather than assuming every Marker
run uses the same models: Marker 2.2.0 selects CPU/MPS `fast` mode and GPU
`balanced` mode by default. Record the selected mode/device and whether external
LLM postprocessing was enabled. Do not silently label a CPU-fast run as a
higher-quality VLM/LLM run. Validate all source pages were processed, parse the
HTML tables and check local image links, and inspect representative figures as
well as tables: diagrams or equations can be misclassified as table blocks even
when the HTML is syntactically valid.

## Accurate mode on this laptop's CPU

Marker 2.2.0 has no literal `slow` mode. `accurate` (aliases `surya` / `vllm`)
uses full-page local Surya VLM OCR; `balanced` routes only complex regions to the
VLM. Keep the selected mode explicit in filenames and metadata. Accurate mode
can need a different runtime and models from the CPU-fast path; do not imply a
cached fast installation eliminates all first-use downloads for accurate mode.

For the tested Surya 0.23 CPU backend, obtain the official Windows x64 CPU
`llama-server` release, verify its published archive digest, and pre-download both
GGUF model and mmproj files at a pinned Hugging Face revision. Read the installed
Surya settings for the actual repository/filenames; do not guess or substitute a
checkpoint. Configure `LLAMA_CPP_BINARY`, `SURYA_INFERENCE_BACKEND=llamacpp`, and
`SURYA_GGUF_LOCAL_MODEL_PATH` / `SURYA_GGUF_LOCAL_MMPROJ_PATH`. Bind only to
`127.0.0.1`. For a memory-constrained CPU, one parallel slot and a 24,576-token
context avoid multiplying KV memory and accommodate the documented worst-case
full-page token budget; record these choices and thread counts. Use
`create_model_dict(load_indra=False)` for the accurate-only path when supported.
Verify the local server is stopped afterward; a Windows cleanup warning is not
proof it is still running, so check the owned process before taking action.

Do not parse an entire mixed Markdown/LaTeX document as HTML to count its tables:
LaTeX such as `r_{<t}` can be mistaken for an opening tag and hide the next table.
Parse actual HTML table blocks independently (or use a Markdown-aware parser).
Then check semantic fidelity separately: compare merged column headers, row spans,
and representative cell-to-label associations against the rendered PDF. Valid
HTML and successful OCR requests do not prove faithful tables. In particular, an
extra blank column can detach averages from their header, and an off-by-one
`rowspan` can assign otherwise correct values to the wrong source/category.
Spot-check both complex horizontal headers and vertical grouping boundaries;
do not infer quality from tag counts or preserved numeric strings alone.
Never rewrite converter content merely to make a validator pass. When comparing
native and published content on Windows, use the same byte/newline treatment on
both sides: `read_text()` normalizes CRLF while `read_bytes().decode()` does not.
Allow only explicitly declared metadata/outer-whitespace and asset-link wrapping.

Snapshot existing files before a run and preserve them as found. If a file already
differs from a historical checksum, report the discrepancy instead of overwriting
it or silently treating the old expected hash as the current baseline.
