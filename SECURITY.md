# Política de Seguridad

## Versiones soportadas
Solo la rama principal recibe parches de seguridad y actualizaciones automáticas mediante **Dependabot** y **LASC Security Guardian**.

## Reportar una vulnerabilidad
Por favor **no** abras un Issue público si encuentras una vulnerabilidad crítica o una credencial expuesta.

- **Contacto directo:** `lasc.sentinel@gmail.com`
- **Mantenedor:** `lascsentinel-commits`
- **Controles automatizados en este repositorio:** Gitleaks, Runtime/EOL Gate (Node.js/Python/Docker), OSV-Scanner, Trivy (vuln + misconfig/IaC), análisis estático según stack (Bandit/Ruff/npm audit/Hadolint/ShellCheck) y alertas nativas de Dependabot.
