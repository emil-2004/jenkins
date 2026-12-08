# Atelier Vera — Flask Clothing Brand Application

A simple, minimalist Python Flask web application for a clothing brand (**Atelier Vera**).

## Features

- **Home (`/`)**: Editorial hero and featured pieces.
- **Shop (`/shop`)**: Product catalog with category filtering (`outerwear`, `knitwear`, `essentials`, `accessories`).
- **Product Detail (`/product/<slug>`)**: Garment details, size selector, and add-to-bag form.
- **Shopping Bag (`/bag`)**: Session-backed bag with item removal and subtotal calculation.
- **About (`/about`)**: Brand story and materials ethos.
- **Health Check (`/health`)**: JSON health endpoint (`{"status": "ok", "brand": "Atelier Vera"}`).

## Getting Started

1. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   # Windows PowerShell:
   .\venv\Scripts\Activate.ps1
   # macOS/Linux:
   source venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the development server:

   ```bash
   python app.py
   ```

   Open `http://127.0.0.1:5000` in your browser.

## Running Tests

```bash
pytest
```
