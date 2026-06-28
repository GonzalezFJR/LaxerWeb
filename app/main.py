"""Laxer — landing + política de privacidad.

App mínima de FastAPI + Jinja2 que sirve dos páginas:
  * /            landing sencilla de Laxer
  * /privacidad  política de privacidad (requisito de Google Play / App Store)

Pensada para correr tras nginx en laxer.allandestars.com (proxy a 127.0.0.1:8010).
"""
from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, PlainTextResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE = Path(__file__).resolve().parent
app = FastAPI(title="Laxer", docs_url=None, redoc_url=None, openapi_url=None)
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")
templates = Jinja2Templates(directory=str(BASE / "templates"))

# Fecha de última actualización de la política (se muestra en la página).
PRIVACY_UPDATED = "28 de junio de 2026"
CONTACT_EMAIL = "info@allandestars.com"


@app.get("/", response_class=HTMLResponse)
def landing(request: Request):
    return templates.TemplateResponse("landing.html", {"request": request})


@app.get("/privacidad", response_class=HTMLResponse)
def privacy(request: Request):
    return templates.TemplateResponse(
        "privacy.html",
        {"request": request, "updated": PRIVACY_UPDATED, "email": CONTACT_EMAIL},
    )


# Alias en inglés por comodidad (formularios de las tiendas suelen esperar /privacy).
@app.get("/privacy", response_class=HTMLResponse)
def privacy_alias(request: Request):
    return privacy(request)


@app.get("/healthz", response_class=PlainTextResponse)
def healthz():
    return "ok"
