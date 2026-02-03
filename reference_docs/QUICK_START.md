# 🚀 Quick Start - Integración GitHub + Atlassian

## ✅ Estado Actual

Tu proyecto está completamente configurado y listo para usar el plugin de GitHub con Atlassian.

---

## 📋 Checklist Rápido

### Paso 1: Subir a GitHub (5 minutos)

```bash
# 1. Crear repositorio en GitHub.com
#    - Ir a https://github.com/new
#    - Nombre: rag-biblia (o el que prefieras)
#    - Descripción: Sistema RAG para consultas bíblicas con Groq LLM
#    - NO inicializar con README (ya lo tienes)

# 2. Conectar tu repositorio local
git remote add origin https://github.com/TU_USUARIO/rag-biblia.git
git push -u origin main

# 3. Verificar
git remote -v
```

### Paso 2: Instalar Plugin en Jira (10 minutos)

```
1. Ir a: https://viakes2026.atlassian.net/plugins/servlet/upm
2. Click "Find new apps"
3. Buscar "GitHub for Jira"
4. Click "Install"
5. Esperar 1-2 minutos
6. Autorizar cuando te lo pida
```

### Paso 3: Conectar GitHub con Jira (5 minutos)

```
1. Jira → Settings ⚙️ → Apps → GitHub
2. Click "Get started"
3. Click "Add GitHub organization"
4. Autorizar en GitHub
5. Seleccionar repositorio "rag-biblia"
6. Click "Install & Authorize"
```

### Paso 4: Probar Integración (2 minutos)

```bash
# Crear branch de prueba
git checkout -b test/KAN-1-test-integration

# Hacer cambio mínimo
echo "# Test" >> TEST_INTEGRATION.md
git add TEST_INTEGRATION.md

# Commit con formato correcto
git commit -m "KAN-1: test: Verificar integración GitHub-Jira"

# Push
git push origin test/KAN-1-test-integration

# Ir a Jira y verificar:
# https://viakes2026.atlassian.net/browse/KAN-1
# Deberías ver el commit y branch en el panel "Development"
```

### Paso 5: Configurar Secrets en GitHub (2 minutos)

```
1. GitHub → Repo → Settings → Secrets and variables → Actions
2. Click "New repository secret"
3. Name: GROQ_API_KEY
4. Value: tu_api_key_aqui
5. Click "Add secret"
```

---

## 🎯 Primer Issue a Desarrollar

Recomiendo empezar con **KAN-3: Filtro por libro bíblico** (3 story points)

### Workflow Completo:

```bash
# 1. En Jira: Mover KAN-3 a "In Progress"

# 2. Crear branch
git checkout main
git pull origin main
git checkout -b feature/KAN-3-filtro-libro

# 3. Desarrollar (ejemplo simplificado)
# Editar rag_groq.py y agregar parámetro 'libro'

# 4. Hacer commits
git add rag_groq.py
git commit -m "KAN-3: feat: Agregar parámetro libro en búsqueda"

git add pruebas_rag.py
git commit -m "KAN-3: test: Agregar tests para filtro de libro"

git add README.md
git commit -m "KAN-3: docs: Actualizar README con ejemplo de filtro"

# 5. Push
git push origin feature/KAN-3-filtro-libro

# 6. Crear Pull Request en GitHub
#    - Título: "KAN-3: Implementar filtro por libro bíblico"
#    - Usar template automático
#    - Asignar reviewer

# 7. Esperar aprobación y mergear

# 8. En Jira: Mover KAN-3 a "Done"
```

---

## 📚 Documentos por Rol

### Para ti (Desarrollador Principal):
- ✅ **README.md** - Visión general
- ✅ **ARCHITECTURE.md** - Arquitectura técnica
- ✅ **CONTRIBUTING.md** - Workflow de desarrollo
- ✅ **DEPLOYMENT.md** - Deployment

### Para nuevos contribuidores:
- ✅ **README.md** - Comenzar aquí
- ✅ **CONTRIBUTING.md** - Cómo contribuir
- ✅ **JIRA_WORKFLOW.md** - Workflow diario

### Para DevOps/Deploy:
- ✅ **DEPLOYMENT.md** - Todas las opciones
- ✅ **Dockerfile** - Imagen Docker
- ✅ **docker-compose.yml** - Stack completo

---

## 🔗 Links Importantes

| Recurso | URL |
|---------|-----|
| **Jira Board** | https://viakes2026.atlassian.net/jira/software/projects/KAN/boards/1 |
| **Epic KAN-1** | https://viakes2026.atlassian.net/browse/KAN-1 |
| **Jira Issues** | https://viakes2026.atlassian.net/browse/KAN |
| **Plugin GitHub** | https://marketplace.atlassian.com/apps/1219592/github-for-jira |

---

## 💡 Consejos Rápidos

### ✅ Siempre hacer:
- Incluir `KAN-XX` en todos los commits
- Crear branches con formato: `feature/KAN-XX-descripcion`
- Pedir code review antes de mergear
- Actualizar documentación si cambias APIs

### ❌ Nunca hacer:
- Commits sin referencia a Jira
- Push directo a `main` sin PR
- Mergear tu propio código sin review
- Dejar issues en "In Progress" >1 semana

---

## 🆘 Ayuda Rápida

### Problema: Commits no aparecen en Jira
**Solución:** Verificar formato `KAN-XX:` (con dos puntos)

### Problema: No puedo hacer push
**Solución:** Verificar remote: `git remote -v`

### Problema: CI/CD falla
**Solución:** Verificar secrets en GitHub Settings

---

## 📊 Backlog Priorizado

| Prioridad | Issue | Puntos | Descripción |
|-----------|-------|--------|-------------|
| 🔴 Alta | KAN-3 | 3 | Filtro por libro |
| 🔴 Alta | KAN-8 | 2 | CI/CD |
| 🟡 Media | KAN-2 | 5 | Sistema de caché |
| 🟡 Media | KAN-6 | 3 | Optimizar búsqueda |
| 🟢 Baja | KAN-9 | 5 | Bot Telegram |

---

## 🎉 ¡Listo para Desarrollar!

Tu setup está completo. Siguiente paso:

1. ✅ Subir a GitHub
2. ✅ Conectar con Jira
3. ✅ Probar integración
4. 🚀 Comenzar con KAN-3

**¿Dudas?** Revisa INTEGRACION_COMPLETA.md para más detalles.

---

**Última actualización:** 2026-02-01  
**Versión:** 1.0.0
