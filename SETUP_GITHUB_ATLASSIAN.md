# 🔗 Configuración GitHub + Atlassian Integration

Guía paso a paso para configurar la integración del plugin de GitHub con Atlassian (Jira).

---

## 📋 Requisitos Previos

- ✅ Cuenta de GitHub
- ✅ Cuenta de Atlassian (Jira Cloud)
- ✅ Permisos de administrador en ambas plataformas
- ✅ Repositorio de GitHub (público o privado)

---

## 🚀 Paso 1: Instalar Plugin en Jira

### Desde Jira

1. **Ir a Configuración de Jira**
   - Click en ⚙️ (Settings) → Apps
   - O visita: https://viakes2026.atlassian.net/plugins/servlet/upm

2. **Buscar GitHub Integration**
   - Click en "Find new apps"
   - Buscar "GitHub for Jira"
   - Click en "Install"

3. **Autorizar la Aplicación**
   - Aceptar permisos requeridos
   - Confirmar instalación

### Desde Atlassian Marketplace

Alternativamente, puedes instalarlo desde:
https://marketplace.atlassian.com/apps/1219592/github-for-jira

---

## 🔗 Paso 2: Conectar GitHub con Jira

### Opción A: Desde Jira

1. **Ir a Configuración de Apps**
   ```
   Jira → Settings → Apps → GitHub
   ```

2. **Agregar Organización de GitHub**
   - Click en "Get started"
   - Selecciona "GitHub.com" (o GitHub Enterprise)
   - Click en "Add GitHub organization"

3. **Autorizar en GitHub**
   - Serás redirigido a GitHub
   - Selecciona tu organización o cuenta personal
   - Autoriza acceso a repositorios

4. **Seleccionar Repositorios**
   - Elige "All repositories" o selecciona específicos
   - Para este proyecto: `rag-biblia` (o como lo hayas nombrado)
   - Click en "Install & Authorize"

### Opción B: Desde GitHub

1. **Ir a Settings de GitHub**
   ```
   GitHub → Repository → Settings → Integrations
   ```

2. **Instalar Jira Integration**
   - Click en "Add" junto a "Jira"
   - Ingresar site URL: `https://viakes2026.atlassian.net`
   - Autorizar

---

## 📝 Paso 3: Configurar Project Mapping

### Mapear Repositorio a Proyecto de Jira

1. **En Jira**
   ```
   Apps → GitHub → Configuration
   ```

2. **Verificar Conexión**
   - Deberías ver tu repositorio listado
   - Status: ✅ Connected

3. **Configurar Project Key**
   - Asegurar que el proyecto "KAN" está mapeado
   - Verificar en: `https://viakes2026.atlassian.net/browse/KAN`

---

## 🎯 Paso 4: Probar la Integración

### Test 1: Commit con Referencia

```bash
# En tu repositorio local
git checkout -b test/KAN-1-test-integration

# Hacer un cambio
echo "# Test Integration" >> TEST.md
git add TEST.md

# Commit con referencia a Jira
git commit -m "KAN-1: test: Probar integración GitHub-Jira"

# Push
git push origin test/KAN-1-test-integration
```

### Test 2: Crear Pull Request

1. **En GitHub**
   - Ve a tu repositorio
   - Click en "Pull requests" → "New pull request"
   - Título: `KAN-1: Test de integración`
   - Crear PR

2. **Verificar en Jira**
   - Ve a: https://viakes2026.atlassian.net/browse/KAN-1
   - Deberías ver:
     - 🟢 Branch vinculado
     - 🟢 Commits listados
     - 🟢 Pull request vinculado

### Test 3: Verificar Data Flow

En el issue KAN-1, deberías ver:

```
Development Panel (panel derecho):
├─ Branches: 1
│  └─ test/KAN-1-test-integration
├─ Commits: 1
│  └─ "KAN-1: test: Probar integración..."
└─ Pull Requests: 1
   └─ "KAN-1: Test de integración"
```

---

## ⚙️ Paso 5: Configuración Avanzada

### Smart Commits (Opcional)

Habilitar comandos en commits para actualizar Jira:

1. **En Jira**
   ```
   Settings → Apps → GitHub → Smart Commits
   ```

2. **Habilitar Smart Commits**
   - ✅ Enable smart commits
   - ✅ Allow transitions
   - ✅ Allow time tracking
   - ✅ Allow comments

### Comandos Smart Commit

```bash
# Comentar en issue
git commit -m "KAN-1 #comment Agregué filtro por libro"

# Registrar tiempo
git commit -m "KAN-1 #time 2h 30m Implementación completa"

# Transicionar issue
git commit -m "KAN-1 #in-progress Comenzando desarrollo"
git commit -m "KAN-1 #done Feature completada"

# Combinar comandos
git commit -m "KAN-1 #time 1h #comment Pruebas agregadas #done"
```

### Webhooks (Verificar)

1. **En GitHub**
   ```
   Settings → Webhooks
   ```

2. **Verificar Webhook de Jira**
   - URL: `https://*.atlassian.net/...`
   - Events: Push, Pull Request, Issues
   - Status: ✅ Active

3. **Ver Deliveries**
   - Click en webhook
   - Tab "Recent Deliveries"
   - Verificar que no hay errores (✅ 200 OK)

---

## 🔄 Paso 6: Configurar Automatizaciones (Opcional)

### Automatización 1: Auto-transición en PR

```yaml
# En Jira Automation
WHEN: Pull request opened
  AND: Issue status = "To Do"
THEN: Transition issue to "In Progress"
```

### Automatización 2: Auto-cerrar en Merge

```yaml
WHEN: Pull request merged
  AND: All PRs for issue closed
THEN: Transition issue to "Done"
```

### Crear Automatización

1. **En Jira**
   ```
   Project Settings → Automation → Create rule
   ```

2. **Trigger**: GitHub event
3. **Condition**: Branch/PR status
4. **Action**: Transition issue

---

## 📊 Paso 7: Visualizar Integración

### En Issues de Jira

Cada issue (ej: KAN-1) mostrará:

```
┌─────────────────────────────────────┐
│ KAN-1: Sistema RAG Bíblico          │
├─────────────────────────────────────┤
│ Description...                      │
│                                     │
│ Development ▼                       │
│  ├─ 2 Branches                      │
│  │  ├─ feature/KAN-1-filtro         │
│  │  └─ develop                       │
│  ├─ 5 Commits                       │
│  │  ├─ KAN-1: feat: Agregar...     │
│  │  └─ ...                          │
│  └─ 1 Pull Request                  │
│     └─ #12: KAN-1: Implementar...   │
└─────────────────────────────────────┘
```

### En GitHub (Barra lateral de PR)

```
┌─────────────────────────────────┐
│ Jira                            │
├─────────────────────────────────┤
│ 🎯 KAN-1: Sistema RAG Bíblico   │
│    Status: In Progress          │
│    Assignee: @tu-usuario        │
│    → View in Jira               │
└─────────────────────────────────┘
```

---

## 🎓 Mejores Prácticas

### DO ✅

- ✅ **Siempre incluir issue key** en commits: `KAN-XX: mensaje`
- ✅ **Usar convención de branch**: `feature/KAN-XX-descripcion`
- ✅ **Vincular PRs a issues** en título y descripción
- ✅ **Cerrar PRs cuando se mergean**, no dejar abiertos
- ✅ **Actualizar estado en Jira** manualmente si automatización falla

### DON'T ❌

- ❌ Commits sin referencia a Jira
- ❌ Branches sin formato correcto
- ❌ Multiple issue keys en un commit (usar uno principal)
- ❌ Forzar push que borra historia (`git push -f` sin cuidado)
- ❌ Ignorar errores de webhook en GitHub

---

## 🐛 Troubleshooting

### Problema: Commits no aparecen en Jira

**Causas comunes:**
1. ❌ Formato incorrecto: debe ser `KAN-XX:` (con dos puntos)
2. ❌ Issue key no existe
3. ❌ Webhook no está activo
4. ❌ Delay (espera 1-2 minutos)

**Solución:**
```bash
# Verificar formato
git log --oneline | head -5

# Re-trigger webhook (re-push)
git commit --amend --no-edit
git push -f origin nombre-branch
```

### Problema: PRs no se vinculan

**Solución:**
1. Verificar título tiene `KAN-XX`
2. Agregar a descripción: `Fixes KAN-XX` o `Closes KAN-XX`
3. Verificar webhook en Settings → Webhooks

### Problema: Smart Commits no funcionan

**Solución:**
1. Verificar que están habilitados en Jira
2. Usar formato exacto: `KAN-XX #comment Texto`
3. No todos los planes de Jira soportan smart commits

### Verificar Conexión

```bash
# Ver webhooks activos
curl -H "Authorization: token TU_GITHUB_TOKEN" \
  https://api.github.com/repos/tu-usuario/rag-biblia/hooks

# Respuesta esperada: webhook de Atlassian listado
```

---

## 📚 Recursos

### Documentación Oficial

- [GitHub for Jira - Atlassian](https://support.atlassian.com/jira-cloud-administration/docs/integrate-with-github/)
- [Smart Commits](https://support.atlassian.com/jira-software-cloud/docs/process-issues-with-smart-commits/)
- [GitHub Webhooks](https://docs.github.com/en/developers/webhooks-and-events/webhooks)

### Videos Tutoriales

- [Setting up GitHub for Jira](https://www.youtube.com/watch?v=xxx)
- [Smart Commits Tutorial](https://www.youtube.com/watch?v=xxx)

### Soporte

- Atlassian Support: https://support.atlassian.com
- GitHub Support: https://support.github.com

---

## ✅ Checklist Final

Una vez completada la configuración:

- [ ] Plugin de GitHub instalado en Jira
- [ ] Repositorio conectado a Jira
- [ ] Project mapping configurado (KAN)
- [ ] Test commit vinculado exitosamente
- [ ] Test PR creado y visible en Jira
- [ ] Webhooks activos y funcionando
- [ ] Smart commits habilitados (opcional)
- [ ] Automatizaciones configuradas (opcional)
- [ ] Equipo entrenado en convenciones
- [ ] Documentación compartida con el equipo

---

## 🎉 ¡Listo!

Tu integración GitHub + Atlassian está configurada. Ahora cada commit, branch y PR se vinculará automáticamente con Jira.

**Próximos pasos:**
1. Compartir [CONTRIBUTING.md](CONTRIBUTING.md) con el equipo
2. Revisar [JIRA_WORKFLOW.md](JIRA_WORKFLOW.md) para workflow diario
3. Comenzar a desarrollar siguiendo las convenciones

---

**Proyecto:** Sistema RAG Bíblico  
**Jira:** [KAN](https://viakes2026.atlassian.net/browse/KAN)  
**Última actualización:** 2026-02-01
