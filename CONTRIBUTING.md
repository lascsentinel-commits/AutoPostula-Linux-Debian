# 🤝 Guía para Contribuir a `AutoPostula-Linux-Debian` (Humanos e Inteligencia Artificial)

¡Gracias por ayudar a mejorar **`AutoPostula-Linux-Debian`**! Este repositorio es **público** y acepta mejoras de desarrolladores y de **agentes de IA** (Antigravity, Claude Code, Cursor, GitHub Copilot, ChatGPT) mediante el flujo estándar **Fork + Pull Request**.

---

## 🔒 ¿Cómo funciona la seguridad de los Pull Requests?

- **Nunca escribes directamente sobre `master`:** cualquier aporte entra como propuesta en un **Pull Request (PR)**.
- Al abrir el PR se ejecutan controles automáticos gratuitos (`gitleaks` CLI MIT, `osv-scanner`, `bandit`/`ruff` si aplica) y **solo el Owner del repositorio puede aprobar y fusionar (`Merge`)** tus cambios.

---

## 🚀 Paso a paso (para Humanos)

1. Haz clic en **Fork** arriba a la derecha en GitHub para crear una copia en tu cuenta.
2. Clona tu Fork y crea una rama descriptiva:
   ```bash
   git clone https://github.com/<tu-usuario>/AutoPostula-Linux-Debian.git
   cd AutoPostula-Linux-Debian
   git checkout -b feat/mejora-ejemplo
   ```
3. Realiza cambios acotados, claros y probados.
4. **Regla obligatoria:** si añades o cambias una funcionalidad, portal, script o medida de seguridad, **actualiza también `README.md`** dentro del mismo PR.
5. Verifica que no subas secretos (`.env`, API keys, tokens, bases `.db` con datos personales) ni herramientas de pago o con cuota restrictiva.
6. Sube tu rama y abre un **Pull Request** hacia `lascsentinel-commits/AutoPostula-Linux-Debian` (rama `master`) explicando qué mejora y cómo se probó.

---

## 🤖 Prompt / Instrucciones Listas para tu IA

Si estás usando un agente de IA en tu editor o terminal, dale esta instrucción exacta:

```text
Lee README.md y CONTRIBUTING.md de AutoPostula-Linux-Debian.
Implementa únicamente la mejora solicitada sin romper compatibilidad ni añadir dependencias de pago o con cuotas limitadas.
No incluyas secretos, credenciales ni bases de datos locales en el commit.
Actualiza README.md si cambias o agregas funcionalidades o controles de seguridad.
Ejecuta las pruebas y linters locales disponibles y deja lista la rama para abrir un Pull Request hacia master.
```

---

## ✅ Verificaciones locales recomendadas antes de abrir el PR

```bash
python3 -m pytest -q
bandit -r . -x ./.git,./.venv,./tests,./node_modules
ruff check --select S113,S310,S324,S501,S506,S602,S608,S701,B006,B018 .
gitleaks detect --source . --no-banner --redact
```
