# 🐧 AutoPostula · Edición Linux Base Debian / Ubuntu

> **💻 Sistema Operativo Compatible:** **Linux Base Debian** (Debian 12+, Ubuntu 22.04/24.04+, Xubuntu, Linux Mint, Kali Linux) con entorno gráfico X11/Wayland.  
> **🪟 ¿Buscas la versión para Windows 11?** El repositorio dedicado de **Windows 11** está en: [lascsentinel-commits/AutoPostula](https://github.com/lascsentinel-commits/AutoPostula). Ambas ediciones comparten funcionalidades y la guía técnica en [`GUIA_PORTABILIDAD_WINDOWS_LINUX.md`](./GUIA_PORTABILIDAD_WINDOWS_LINUX.md).

Sistema de postulación asistida con IA sobre pantalla real para ofertas de **Prácticas Profesionales y Empleos Técnicos** en los principales portales laborales de Chile (**FirstJob, Trabajando.cl, Computrabajo, Laborum, ChileTrabajos, DuocLaboral, LinkedIn, Prácticas Chile**).

### ✨ Capacidades Destacadas (Edición Linux Debian)
- 👁️ **Visualización en Vivo (Brave CDP puerto `9222`):** Ves cada pestaña abierta y cada respuesta escrita en pantalla real sin bloqueos de Cloudflare.
- 🧠 **Memoria Activa de Respuestas en Tiempo Real (`/memoria`):** Cualquier edición que hagas en pantalla se guarda automáticamente tras ~1.2s incluso en pausa, con panel web CRUD en `http://localhost:8087/memoria` para crear, modificar o borrar preguntas y respuestas.
- 🔊 **Voz Neural Nativa `Di` (`edge-tts` + Cola FIFO en VLC):** Narración en vivo de cada pregunta y respuesta con prioridad `--final` (`bin/habla.sh` + `bin/play_vlc_managed.sh`).
- **🔍 Visor y Botón «Revisar Válidas (14 Portales)» (`web_dashboard.py` + widget):** Muestra un cuadro destacado y total en grande, separa **Válidas Disponibles**, **Postulados Confirmados**, **Pausadas / CAPTCHA / Login**, **Ofertas Cerradas** y **Otras en Cola IA**, con lista seleccionable, descripción completa, enlace directo para abrirla y postulación 1-a-1 (`POST /api/start-single-offer`).
- **⏱️ Ventanita Flotante de Control (`v4.9` con watchdog de latido 10s):**
  - `[ ⏸️ Pausar Bot ]` / `[ ▶️ Reanudar Bot ]`
  - Selectores de espera dinámicos `[ 15s ]`, `[ 30s ]`, `[ 60s ]`, `[ 2m ]` y límite de pestañas (`- / +`)
  - `[ 🔊 Leer Preguntas y Respuestas: ON/OFF ]` + `[ 🔇 Lectura Auto Descripción ]`
  - `[ 🚀 Enviar Postulación Ahora ]`, `[ ⬅️ Link anterior ]`, `[ ⏭️ Siguiente oferta ]`
  - `[ 🕵️ Agente investigador ]`, `[ 🧠 Ver / Editar Memoria (Q&A) ]`, `[ 🔍 Revisar Válidas (14 Portales) ]` y `[ 🛑 Detener Bot por Completo ]`
- **⏱️ Espera Post-Envío de 35s + Aviso 5s Antes:** Tras confirmar postulación, anuncia *"Ya postulamos a {empresa}, esperaré 35 segundos para cerrar la pestaña"* y *"Cerrando"* 5s antes.
- **🛡️ Verificación Estricta y Portales Mapeados:** Detección de páginas 404/cerradas, login Google OAuth (`FirstJob`, `Workday`), actualización de CV PDF vía Jobi (`Laborum`), confirmación `/candidate/postapply` (`Computrabajo`), y respeto de CAPTCHAs sin automatizar (`DuocLaboral`, `Indeed`, `Turnstile`). Ver especificaciones en [`GUIA_PORTABILIDAD_WINDOWS_LINUX.md`](./GUIA_PORTABILIDAD_WINDOWS_LINUX.md).

---

## 🌐 Estado Real de los 14 Portales Soportados

Clasificación verificada según el motor actual (`modules/scrapers.py`, `modules/auto_applier.py` y `bucle_pantalla_interactivo.py`):

| Nivel de Automatización | Portales (14 en total) | Qué hace AutoPostula hoy |
| :--- | :--- | :--- |
| **🟢 100% Automática** *(6 portales, con sesión iniciada en Brave)* | 1. **FirstJob**<br>2. **Laborum Chile**<br>3. **Computrabajo**<br>4. **Trabajando.cl**<br>5. **Get on Board**<br>6. **ChileTrabajos** | Abre la oferta, responde preguntas con IA + memoria `/memoria`, adjunta/actualiza CV (`Jobi` en Laborum), envía la postulación y verifica confirmación real (`/candidate/postapply`, `¡Felicidades! Postulaste correctamente`, `Ver tu postulación`). |
| **🟡 Semi-manual / Asistida** *(5 portales)* | 7. **LinkedIn Jobs**<br>8. **DuocLaboral**<br>9. **Indeed Chile**<br>10. **Talent.com (ATS: Workday, Buk, AIRA, Pandape, Greenhouse, Lever)**<br>11. **Reqlut Chile** | Extrae las ofertas, abre la pestaña y autocompleta campos/respuestas cuando es posible, pero **pausa automáticamente** si aparece CAPTCHA/Turnstile (`DuocLaboral`, `Indeed`), verificación 2FA o formularios ATS externos que exigen crear cuenta o validar un paso humano. En Workday automatiza pasos 2..5. |
| **🔵 100% Manual** *(3 portales estatales)* | 12. **BNE (`bne.gob.cl`)**<br>13. **Prácticas Chile (Estado)**<br>14. **Empleos Públicos (Estado)** | El scraper los indexa y los muestra en el visor «Revisar Válidas (14 Portales)», pero la postulación es **100% manual** porque exigen autenticación estatal con **ClaveÚnica** (no se automatiza por seguridad). |

## ⚡ Instalación Rápida en Debian / Ubuntu (1 Comando)

```bash
git clone https://github.com/lascsentinel-commits/AutoPostula-Linux-Debian.git
cd AutoPostula-Linux-Debian
chmod +x instalar_debian.sh
./instalar_debian.sh
```

---

## 🪟 Nota sobre Windows 11

AutoPostula funciona de forma nativa en **Windows 11**:

### Opción A: 1-Clic con Script por Lotes (Recomendado)
1. Clona el repositorio en Windows:
   ```cmd
   git clone https://github.com/lascsentinel-commits/AutoPostula.git
   cd AutoPostula
   ```
2. Haz doble clic sobre **`iniciar_windows.bat`** (o ejecuta `.\iniciar_windows.ps1` en PowerShell).
3. El lanzador configurará el entorno virtual `venv`, instalará dependencias, levantará Brave o Chrome en el puerto 9222 y arrancará el bot.

### Opción B: WSL2 (Ubuntu en Windows 11)
Si prefieres Linux dentro de Windows 11, puedes usar WSL2 con WSLg:
```bash
wsl
cd AutoPostula
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python3 bucle_pantalla_interactivo.py
```

### Opción C: Contenedor Docker
```bash
docker compose up --build
```

---

## 🐧 Ejecución en Linux

### 1. Clonar el Repositorio
```bash
git clone https://github.com/lascsentinel-commits/AutoPostula.git
cd AutoPostula
```

### 2. Instalar Dependencias
```bash
pip install playwright google-genai
playwright install chromium
```

### 3. Configurar API Key de Gemini
Obtén tu clave gratuita en [Google AI Studio](https://aistudio.google.com/):
```bash
cp .env.example .env
# Edita .env y añade tu clave:
# GEMINI_API_KEY=tu_clave_de_gemini
```

---

## 🖥️ Cómo Ejecutar en Pantalla

### Paso 1: Abrir Brave con Depuración Remota (Puerto 9222)
Asegúrate de que Brave esté cerrado y lánzalo con el puerto de depuración:
```bash
brave --remote-debugging-port=9222 &
```
*(Inicia sesión manualmente en tus portales preferidos: FirstJob, Trabajando.cl, Computrabajo, etc.)*

### Paso 2: Lanzar el Bucle Interactivo con Pausa de Revisión
```bash
./bot_pantalla.sh --segundos 30
```
- El bot tomará las ofertas pendientes, abrirá cada una en una pestaña, rellenará las preguntas y te dará 30 segundos de revisión antes de enviar.
- Si necesitas más tiempo, haz clic en **`[ ⏸️ Pausar ]`** en el widget flotante inferior izquierdo.

---

## 📋 Adaptar para otro Alumno (Plantilla de Perfil)

Revisa el archivo **[`CUESTIONARIO_ALUMNO_PRACTICAS.md`](./CUESTIONARIO_ALUMNO_PRACTICAS.md)** y completa la plantilla **[`perfil_alumno_template.json`](./perfil_alumno_template.json)** con tus datos:
1. **Datos Personales:** Nombre, RUT, teléfono, comuna, correo de contacto.
2. **Situación Académica:** Carrera, institución, sede, año de carrera (ej. *4to año*), semestre.
3. **Condiciones de Práctica:** Horas cronológicas requeridas (ej. 360 hrs), seguro escolar Ley 16.744, carta de autorización al día.
4. **Competencias y Motivación:** Áreas de interés y stack tecnológico para personalizar las respuestas abiertas.

---

## 🌐 Portales Soportados
- **FirstJob** (`firstjob.me`)
- **Trabajando.cl** (`trabajando.cl`)
- **Computrabajo** (`computrabajo.cl`)
- **Laborum** (`laborum.cl`)
- **ChileTrabajos** (`chiletrabajos.cl`)
- **Prácticas Chile / Servicio Civil** (`practicaschile.cl`)

---

## 🛡️ Capa de Seguridad y Mantenimiento Automatizado

Este repositorio cuenta con auditoría continua en GitHub Actions (`.github/workflows/security-scan.yml`) usando **únicamente herramientas 100% gratuitas / open-source**:

- **Detección de secretos:** `gitleaks` CLI `v8.30.1` (licencia MIT, sin cuotas ni llaves comerciales).
- **Auditoría de dependencias (CVE):** `google/osv-scanner-action` `v2.7.1` (Apache-2.0) contra la base pública OSV.
- **Análisis estático y pruebas:** `Bandit`, `Ruff` (reglas de seguridad), `ShellCheck` (scripts `.sh`) y `Pytest` (`tests/`).
- **Actualizaciones semanales:** `.github/dependabot.yml` para acciones, contenedores y dependencias.

> **📌 Regla obligatoria de mantenimiento:** Cada vez que se agregue una funcionalidad, portal o mejora de seguridad, se **debe actualizar también este `README.md`** en el mismo cambio o Pull Request.

---

## 🤝 Cómo Contribuir (Humanos e IA)

¡Las mejoras de la comunidad y las propuestas asistidas por **IA** (Claude, Antigravity, Cursor, Copilot, ChatGPT) son bienvenidas mediante **Fork + Pull Request**!

- Lee la guía paso a paso en [`CONTRIBUTING.md`](./CONTRIBUTING.md).
- Nadie modifica la rama principal directamente: envía tu PR desde un Fork y el Owner lo revisará tras pasar los escáneres gratuitos de seguridad.

---

## 📜 Términos de Uso
El uso de este repositorio está sujeto a [`TERMS_OF_USE.md`](./TERMS_OF_USE.md).
