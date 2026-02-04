# 🔄 Workflow de Desarrollo con GitHub + Jira

## 🎯 Proceso Completo

Este documento explica cómo usar el plugin de GitHub para Atlassian en el día a día.

---

## 1️⃣ Configuración Inicial (Una sola vez)

### A) Conectar GitHub con Jira

1. Ve a tu repositorio en GitHub
2. Settings → Integrations → Jira
3. Conecta con: `https://viakes2026.atlassian.net`
4. Autoriza la aplicación

### B) Configurar Git Local

```bash
# Configurar branch principal
git config --global init.defaultBranch main

# Configurar usuario
git config user.name "Tu Nombre"
git config user.email "tu@email.com"

# Agregar remote (cuando tengas el repo en GitHub)
git remote add origin https://github.com/tu-usuario/rag-biblia.git
```

---

## 2️⃣ Workflow Diario

### Paso 1: Seleccionar Tarea en Jira

1. Ve al [Tablero Kanban](https://viakes2026.atlassian.net/jira/software/projects/KAN/boards/1)
2. Selecciona un issue de "Por hacer" (To Do)
3. **Asígnate el issue** (importante para que otros sepan que estás trabajando en ello)
4. Muévelo a "En progreso" (In Progress)

### Paso 2: Crear Branch con Convención

```bash
# Para nuevas funcionalidades
git checkout -b feature/KAN-XX-descripcion-corta

# Para corrección de bugs
git checkout -b bugfix/KAN-XX-descripcion-corta

# Para mejoras
git checkout -b enhancement/KAN-XX-descripcion-corta

# Ejemplos reales:
git checkout -b feature/KAN-1-filtro-libro
git checkout -b bugfix/KAN-5-fix-embeddings
git checkout -b enhancement/KAN-8-optimize-search
```

**⚠️ Importante**: El formato `KAN-XX` en el nombre del branch permite que GitHub lo vincule automáticamente con Jira.

### Paso 3: Desarrollar y Hacer Commits

```bash
# Hacer cambios en el código
vim rag_groq.py

# Agregar archivos
git add rag_groq.py

# Commit con referencia a Jira
git commit -m "KAN-1: Implementar filtro por libro bíblico"

# Más cambios y commits
git add pruebas_rag.py
git commit -m "KAN-1: Agregar tests para filtro de libro"
```

**Formato de Commits**:

```
KAN-XX: <tipo>: <descripción>

Tipos:
- feat: Nueva funcionalidad
- fix: Corrección de bug
- docs: Solo documentación
- style: Formato, sin cambios de lógica
- refactor: Refactorización
- test: Tests
- chore: Mantenimiento
```

**Ejemplos**:

```bash
git commit -m "KAN-1: feat: Agregar filtro por libro bíblico en búsqueda"
git commit -m "KAN-2: fix: Corregir error en parsing de versículos"
git commit -m "KAN-3: docs: Actualizar README con ejemplos de API"
git commit -m "KAN-4: test: Agregar tests para búsqueda semántica"
git commit -m "KAN-5: refactor: Optimizar cálculo de similitud coseno"
```

### Paso 4: Push a GitHub

```bash
# Primera vez
git push -u origin feature/KAN-1-filtro-libro

# Siguientes veces
git push
```

**Lo que sucede automáticamente**:
- Jira detecta el push
- Vincula el branch con el issue KAN-1
- Muestra los commits en el issue
- Actualiza el estado del desarrollo

### Paso 5: Crear Pull Request

En GitHub:

1. Ve a tu repositorio
2. Click en "Compare & pull request"
3. **Título**: `KAN-1: Implementar filtro por libro bíblico`
4. **Descripción**:

```markdown
## Descripción
Implementa funcionalidad para filtrar búsquedas por libro específico de la Biblia.

## Issue de Jira
[KAN-1](https://viakes2026.atlassian.net/browse/KAN-1)

## Cambios Realizados
- ✅ Agregar parámetro `libro` en función `buscar_relevante()`
- ✅ Actualizar UI web con selector de libros
- ✅ Agregar validación de nombres de libros
- ✅ Tests unitarios para el filtro

## Testing
- [x] Tests unitarios pasan
- [x] Tests de integración pasan
- [x] Probado manualmente en UI
- [x] Documentación actualizada

## Screenshots
(si aplica)
```

5. Asigna reviewers
6. Crea el PR

**Lo que sucede automáticamente**:
- El PR aparece en Jira (issue KAN-1)
- El issue se marca como "En revisión" (opcional)
- Los commits aparecen listados

### Paso 6: Code Review

**Como autor**:
- Responde a comentarios
- Haz cambios solicitados
- Push adicionales se agregan al PR

```bash
# Hacer correcciones
git add .
git commit -m "KAN-1: fix: Corregir validación de nombres de libros"
git push
```

**Como reviewer**:
- Revisa el código en GitHub
- Deja comentarios
- Aprueba o solicita cambios

### Paso 7: Merge

Una vez aprobado:

1. Click en "Merge pull request" en GitHub
2. Confirma el merge
3. Borra el branch (opcional)

**Lo que sucede automáticamente**:
- El issue KAN-1 se actualiza
- Los commits aparecen en `main`
- (Opcional) El issue se cierra automáticamente

### Paso 8: Actualizar Jira

1. Ve al issue KAN-1 en Jira
2. Muévelo a "Hecho" (Done)
3. Agrega comentario si es necesario

---

## 3️⃣ Comandos Especiales de Jira

Puedes controlar Jira desde los commits:

```bash
# Cerrar issue automáticamente
git commit -m "KAN-1: fix: Resolver bug de embeddings. Fixes KAN-1"

# Comentar en issue
git commit -m "KAN-2: WIP - 50% completado #comment Avance parcial"

# Transicionar issue
git commit -m "KAN-3: feat: Nueva API. #in-progress"
```

**Smart Commits** (si está habilitado):

```bash
# Formato: <issue-key> <command> <arguments>

# Ejemplos:
git commit -m "KAN-1 #time 2h 30m #comment Implementado filtro básico"
git commit -m "KAN-2 #close #comment Bug resuelto y testeado"
git commit -m "KAN-3 #in-review #comment Listo para revisión"
```

---

## 4️⃣ Flujo Visual

```
📋 Jira Board
    │
    ├─ [KAN-1] To Do → Asignar
    │
    ↓
🌿 Git Branch
    │
    ├─ git checkout -b feature/KAN-1-filtro-libro
    │
    ↓
💻 Desarrollo
    │
    ├─ git commit -m "KAN-1: feat: ..."
    ├─ git commit -m "KAN-1: test: ..."
    │
    ↓
🚀 Push
    │
    ├─ git push origin feature/KAN-1-filtro-libro
    │   (Jira detecta y vincula)
    │
    ↓
🔀 Pull Request
    │
    ├─ Crear PR en GitHub
    │   (Aparece en Jira)
    │
    ↓
👀 Code Review
    │
    ├─ Aprobar/Solicitar cambios
    │
    ↓
✅ Merge
    │
    ├─ Merge a main
    │   (Jira se actualiza)
    │
    ↓
🎉 Done
    │
    └─ Mover issue a "Hecho" en Jira
```

---

## 5️⃣ Buenas Prácticas

### ✅ DO (Hacer)

- **Siempre incluir ID de Jira** en commits y branches
- **Commits pequeños y frecuentes**
- **Descripción clara** en PRs
- **Tests antes de PR**
- **Actualizar documentación** en el mismo PR
- **Pedir review a al menos 1 persona**
- **Cerrar issues cuando esté mergeado**

### ❌ DON'T (No hacer)

- ❌ Commits sin referencia a Jira
- ❌ Branches sin convención de nombres
- ❌ PRs gigantes (>500 líneas)
- ❌ Mergear tu propio código sin review
- ❌ Dejar issues "In Progress" indefinidamente
- ❌ Push directo a `main` sin PR

---

## 6️⃣ Troubleshooting

### Problema: Jira no detecta mi commit

**Solución**:
1. Verifica el formato: `KAN-XX: descripción`
2. Asegúrate de que el issue existe
3. Espera 1-2 minutos (puede haber delay)
4. Revisa la integración en GitHub Settings

### Problema: PR no aparece en Jira

**Solución**:
1. Título del PR debe tener `KAN-XX`
2. Branch debe tener formato correcto
3. Verifica integración GitHub-Jira
4. Refresca la página de Jira

### Problema: No puedo hacer push

**Solución**:
```bash
# Configurar remote si no existe
git remote add origin https://github.com/tu-usuario/rag-biblia.git

# Verificar remote
git remote -v

# Force push (solo si es necesario)
git push -f origin feature/KAN-1-filtro-libro
```

---

## 7️⃣ Comandos de Referencia Rápida

```bash
# Ver estado
git status

# Ver branches
git branch -a

# Ver commits recientes
git log --oneline -10

# Ver información del issue en Jira (desde CLI)
# (requiere jira-cli instalado)
jira issue view KAN-1

# Cambiar de branch
git checkout main
git checkout feature/KAN-1-filtro-libro

# Actualizar desde main
git checkout main
git pull origin main
git checkout feature/KAN-1-filtro-libro
git merge main

# Borrar branch local
git branch -d feature/KAN-1-filtro-libro

# Borrar branch remoto
git push origin --delete feature/KAN-1-filtro-libro
```

---

## 8️⃣ Recursos Adicionales

- [Documentación GitHub + Jira](https://support.atlassian.com/jira-cloud-administration/docs/integrate-with-github/)
- [Smart Commits](https://support.atlassian.com/jira-software-cloud/docs/process-issues-with-smart-commits/)
- [Git Flow](https://www.atlassian.com/git/tutorials/comparing-workflows/gitflow-workflow)
- [Conventional Commits](https://www.conventionalcommits.org/)

---

**Proyecto:** Sistema RAG Bíblico  
**Jira:** [KAN](https://viakes2026.atlassian.net/browse/KAN)  
**Última actualización:** 2026-02-01
