# LaxerWeb

Landing + política de privacidad de **Laxer** (proyecto astronómico de Allande Stars).

App mínima de FastAPI + Jinja2 que sirve:

- `/` — landing sencilla de Laxer.
- `/privacidad` (alias `/privacy`) — política de privacidad (requisito de Google Play / App Store).
- `/healthz` — health check.

## Despliegue (EC2, junto a WebLumaria)

- Corre como servicio systemd `laxer-web.service` → `uvicorn app.main:app` en `127.0.0.1:8010`.
- nginx hace de proxy en `https://laxer.allandestars.com` (TLS por Certbot).

```bash
# actualizar en el servidor
git pull
sudo systemctl restart laxer-web.service
```

## Desarrollo local

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8010
```

El email de contacto y la fecha de la política se configuran en `app/main.py`.
