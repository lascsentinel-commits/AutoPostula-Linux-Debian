"""Pruebas de regresión de seguridad para AutoPostula."""

from pathlib import Path
import threading
import requests

REPO_DIR = Path(__file__).resolve().parent.parent


def test_scrapers_verify_ssl_enabled_by_default():
    src = (REPO_DIR / "modules" / "scrapers.py").read_text(encoding="utf-8")
    assert "verify=False" not in src
    assert "cambia-este-token" not in src


def test_no_unvalidated_urlopen_or_hardcoded_tmp():
    for rel in ("auto_tab_runner.py", "bucle_pantalla_interactivo.py", "copilot_interactive_loop.py", "run_interactive_daemon.py"):
        src = (REPO_DIR / rel).read_text(encoding="utf-8")
        assert "urllib.request.urlopen" not in src
        assert '"/tmp/test_fill.js"' not in src


def test_docker_and_compose_hardened():
    dockerfile = (REPO_DIR / "Dockerfile").read_text(encoding="utf-8")
    compose = (REPO_DIR / "docker-compose.yml").read_text(encoding="utf-8")
    assert "USER appuser" in dockerfile
    assert "no-new-privileges:true" in compose
    assert 'network_mode: "host"' not in compose


def test_web_dashboard_serves_security_headers_and_parameterized_queries(tmp_path, monkeypatch):
    import database
    import web_dashboard

    db_file = tmp_path / "ap_test.db"
    monkeypatch.setattr(database, "DB_PATH", str(db_file))
    database.init_db()
    rows = database.obtener_postulaciones("'; DROP TABLE postulaciones;--", "Todos")
    assert rows == []

    from http.server import ThreadingHTTPServer

    server = ThreadingHTTPServer(("127.0.0.1", 0), web_dashboard.AutoPostulaHandler)
    port = server.server_address[1]
    t = threading.Thread(target=server.serve_forever, daemon=True)
    t.start()
    try:
        resp = requests.get(f"http://127.0.0.1:{port}/", timeout=5)
        assert resp.status_code == 200
        assert resp.headers.get("X-Content-Type-Options") == "nosniff"
        assert resp.headers.get("X-Frame-Options") == "SAMEORIGIN"
        assert resp.headers.get("Referrer-Policy") == "no-referrer"
    finally:
        server.shutdown()
        server.server_close()
