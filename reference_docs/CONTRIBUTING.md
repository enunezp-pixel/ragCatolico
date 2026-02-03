# 🤝 Guía de Contribución

Gracias por tu interés en contribuir al Sistema RAG Bíblico. Este documento te guiará en el proceso.

## 🔗 Integración GitHub + Atlassian

Este proyecto usa el **plugin de GitHub para Atlassian** para vincular código con issues de Jira.

### 1. Antes de Empezar

1. **Revisa el backlog de Jira**: [Proyecto viajes (KAN)](https://viakes2026.atlassian.net/browse/KAN)
2. **Encuentra o crea un issue** para el trabajo que quieres hacer
3. **Asígnate el issue** antes de comenzar

### 2. Crear un Branch

Usa la convención de nombres para que GitHub vincule automáticamente con Jira:

```bash
# Para features
git checkout -b feature/KAN-XX-descripcion-corta

# Para bugs
git checkout -b bugfix/KAN-XX-descripcion-corta

# Para mejoras
git checkout -b enhancement/KAN-XX-descripcion-corta

# Ejemplos
git checkout -b feature/KAN-1-filtro-por-libro
git checkout -b bugfix/KAN-5-error-embeddings-vacios
git checkout -b enhancement/KAN-8-optimizar-velocidad
```

### 3. Hacer Commits

**⚠️ IMPORTANTE**: Incluye el ID del issue de Jira en cada commit:

```bash
git commit -m "KAN-XX: Descripción clara del cambio"
```

#### Ejemplos de Buenos Commits

```bash
git commit -m "KAN-1: Implementar filtro por libro bíblico en RAG"
git commit -m "KAN-2: Agregar caché Redis para queries frecuentes"
git commit -m "KAN-3: Fix error en parsing de referencias bíblicas"
git commit -m "KAN-4: Actualizar documentación de API REST"
git commit -m "KAN-5: Agregar tests unitarios para búsqueda semántica"
```

#### Formato Recomendado

```
KAN-XX: <tipo>: <descripción>

<tipos>:
- feat: Nueva funcionalidad
- fix: Corrección de bug
- docs: Solo documentación
- style: Formato, sin cambios de código
- refactor: Refactorización sin cambiar funcionalidad
- test: Agregar o modificar tests
- chore: Tareas de mantenimiento
```

**Ejemplos completos:**

```bash
git commit -m "KAN-1: feat: Agregar filtro por libro bíblico"
git commit -m "KAN-5: fix: Corregir error en embeddings vacíos"
git commit -m "KAN-8: refactor: Optimizar búsqueda semántica"
git commit -m "KAN-12: docs: Actualizar README con nuevos ejemplos"
```

### 4. Push y Pull Request

```bash
# Push del branch
git push origin feature/KAN-XX-descripcion

# El plugin de GitHub mostrará automáticamente:
# - El PR en el issue de Jira
# - Estado de CI/CD
# - Reviews y comentarios
```

### 5. Vincular PR con Jira

Cuando crees el Pull Request en GitHub:

1. **Título del PR**: Incluye el issue ID
   ```
   KAN-1: Implementar filtro por libro bíblico
   ```

2. **Descripción del PR**: Incluye detalles
   ```markdown
   ## Descripción
   Implementa filtro para buscar solo en libros específicos de la Biblia.
   
   ## Issue de Jira
   [KAN-1](https://viakes2026.atlassian.net/browse/KAN-1)
   
   ## Cambios
   - Agregar parámetro `libro` en función de búsqueda
   - Actualizar UI web con selector de libros
   - Agregar tests para el nuevo filtro
   
   ## Testing
   - [x] Tests unitarios pasan
   - [x] Tests de integración pasan
   - [x] Probado manualmente en UI
   ```

### 6. Transiciones Automáticas en Jira

El plugin de GitHub puede actualizar el estado del issue automáticamente:

```bash
# Mover a "In Progress" cuando crees el branch
git checkout -b feature/KAN-1-filtro-libro

# Mover a "In Review" cuando crees el PR
# (automático al crear PR)

# Cerrar issue cuando se mergee el PR
# (automático al mergear)
```

## 🧪 Estándares de Código

### Tests Obligatorios

```python
# Agregar tests para nuevas funcionalidades
def test_filtro_por_libro():
    resultado = buscar_rag(
        query="David",
        libro="1 Samuel"
    )
    assert all(r['libro'] == "1 Samuel" for r in resultado)
```

### Documentación

- Documenta funciones con docstrings
- Actualiza README.md si cambias la API
- Agrega ejemplos de uso

### Code Review

- Mínimo 1 aprobación antes de mergear
- CI/CD debe pasar (si está configurado)
- No mergear tu propio código

## 📋 Checklist antes de PR

- [ ] Código sigue el estilo del proyecto
- [ ] Tests agregados/actualizados
- [ ] Documentación actualizada
- [ ] Commits tienen formato `KAN-XX: descripción`
- [ ] Branch tiene nombre correcto
- [ ] Issue de Jira está actualizado

## 🔄 Workflow Completo

```mermaid
graph TD
    A[Crear/Seleccionar Issue en Jira] --> B[Crear Branch: feature/KAN-XX]
    B --> C[Desarrollar + Commits: KAN-XX: ...]
    C --> D[Push a GitHub]
    D --> E[Crear Pull Request]
    E --> F[Code Review]
    F --> G{Aprobado?}
    G -->|No| C
    G -->|Sí| H[Merge a main]
    H --> I[Issue se cierra automáticamente]
```

## 🎯 Tipos de Contribuciones

### 1. Features (Nuevas Funcionalidades)
- Filtros adicionales (libro, versículo, tema)
- Exportación de resultados (PDF, JSON)
- Integraciones (Telegram bot, API GraphQL)

### 2. Bugs (Correcciones)
- Errores en parsing de texto
- Problemas de rendimiento
- Issues de embeddings

### 3. Documentación
- Ejemplos de uso
- Guías de instalación
- API documentation

### 4. Tests
- Tests unitarios
- Tests de integración
- Tests de rendimiento

## ❓ Preguntas

Si tienes dudas:
1. Revisa la documentación en README.md
2. Busca issues similares en Jira
3. Crea un issue tipo "Question" en Jira
4. Contacta al mantenedor del proyecto

## 🙏 Gracias

Cada contribución, grande o pequeña, es valiosa para el proyecto.

---

**Links Útiles:**
- [Proyecto Jira (KAN)](https://viakes2026.atlassian.net/browse/KAN)
- [Plugin GitHub + Atlassian Docs](https://support.atlassian.com/jira-cloud-administration/docs/integrate-with-github/)
