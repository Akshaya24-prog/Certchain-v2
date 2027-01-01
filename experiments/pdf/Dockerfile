FROM mcr.microsoft.com/playwright/python:v1.51.0-noble

WORKDIR /app
COPY render_pdf.py /app/render_pdf.py

RUN pip install --no-cache-dir playwright==1.51.0 \
    && mkdir -p /out
CMD ["python", "/app/render_pdf.py"]
