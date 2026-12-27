# Phase 00 PDF Spike

## Experiment 3: make a PDF

Result: yes

- Environment: Docker Desktop Linux container
- Base image: `mcr.microsoft.com/playwright/python:v1.51.0-noble`
- Dependency: Python `playwright==1.51.0`
- Test: render one synthetic A4 page with Playwright Chromium
- Synthetic data: `Example Person`, `Example Conference`
- Container exit code: 0
- PDF output: [certchain-pdf-spike.pdf](../../experiments/pdf/output/certchain-pdf-spike.pdf)
- PDF header: `%PDF`
- PDF size: 15,616 bytes
- Cgroup peak: 147.39 MiB

The final memory figure was measured inside the container after PDF creation
and while Chromium remained open. The script first read
`/sys/fs/cgroup/memory.peak`; that file was available, so no fallback sampling
was needed. If `memory.peak` is unavailable, the script samples
`/sys/fs/cgroup/memory.current` while keeping Chromium open for three seconds.
The earlier 20.41 MiB value was a Docker `docker stats` sampling result and
is superseded by the cgroup high-water mark.

## Files added

- `experiments/pdf/Dockerfile`
- `experiments/pdf/render_pdf.py`
- `docs/handoffs/PHASE_00_PDF_SPIKE.md`

## Not run

- Experiment 1: server login to the online database
- Experiment 2: signed-in identity check
