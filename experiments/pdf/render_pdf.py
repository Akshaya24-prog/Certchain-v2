from pathlib import Path
import time

from playwright.sync_api import sync_playwright


OUTPUT = Path("/out/certchain-pdf-spike.pdf")
CGROUP_PEAK = Path("/sys/fs/cgroup/memory.peak")
CGROUP_CURRENT = Path("/sys/fs/cgroup/memory.current")

HTML = """
<!doctype html>
<html>
  <head>
    <meta charset="utf-8">
    <style>
      @page { size: A4; margin: 0; }
      html, body { width: 210mm; height: 297mm; margin: 0; }
      body {
        box-sizing: border-box;
        border: 12mm solid #dbeafe;
        padding: 24mm;
        font-family: sans-serif;
        text-align: center;
      }
      h1 { margin-top: 65mm; color: #1e3a8a; }
      p { color: #334155; }
    </style>
  </head>
  <body>
    <h1>CertChain PDF Spike</h1>
    <p>Synthetic recipient: Example Person</p>
    <p>Synthetic event: Example Conference</p>
  </body>
</html>
"""


def mib(byte_count: int) -> float:
    return byte_count / (1024 * 1024)


def memory_peak() -> tuple[float, str]:
    if CGROUP_PEAK.exists():
        return mib(int(CGROUP_PEAK.read_text().strip())), "cgroup memory.peak"

    if not CGROUP_CURRENT.exists():
        raise RuntimeError("No cgroup memory peak or current counter is available")

    peak = 0
    for _ in range(30):
        peak = max(peak, int(CGROUP_CURRENT.read_text().strip()))
        time.sleep(0.1)
    return mib(peak), "cgroup memory.current sampling with browser open"


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_content(HTML)
        page.pdf(path=str(OUTPUT), print_background=True)

        peak_mib, method = memory_peak()
        print(f"PEAK_MIB={peak_mib:.2f}")
        print(f"MEMORY_METHOD={method}")
        browser.close()

    if not OUTPUT.exists() or OUTPUT.read_bytes()[:4] != b"%PDF":
        raise RuntimeError("PDF output was not created correctly")
    print(f"PDF_CREATED={OUTPUT}")


if __name__ == "__main__":
    main()
