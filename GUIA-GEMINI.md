# Guía: seguir el curso con Gemini gratis

Esta rama (`mi-curso`) adapta el curso para usar Gemini con su plan gratuito, sin suscripción de Azure.

## 1. Crear el espacio de trabajo

Opción recomendada, GitHub Codespaces:

1. Entra a <https://github.com/codespaces> y crea un Codespace **en blanco** (plantilla *Blank*).
   No lo abras directamente desde el fork: descargaría los ~3,8 GB completos.
2. En la terminal del Codespace, trae solo esta rama y las carpetas que necesitas:

   ```
   git clone --depth 1 --branch mi-curso --filter=blob:none --sparse https://github.com/juanpalozano33-netizen/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
   ```

3. Para cada lección nueva, agrega su carpeta:

   ```
   git sparse-checkout add 02-explore-agentic-frameworks
   ```

## 2. Preparar Python

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-gemini.txt
```

## 3. Clave de Gemini

1. Saca la clave en <https://aistudio.google.com/apikey>.
2. Crea el archivo `.env` en la raíz del curso:

   ```
   GEMINI_API_KEY="tu-clave"
   ```

   Opcional: `GEMINI_MODEL_ID="..."` para cambiar de modelo.
3. El `.env` está en `.gitignore`: nunca se sube a GitHub. No pegues la clave en los cuadernos.

## 4. Abrir la lección

Abre `01-intro-to-ai-agents/code_samples/01-python-gemini.ipynb` y elige el kernel de `.venv`.

## Diferencia con el curso original

| Curso original | Esta rama |
| --- | --- |
| `FoundryChatClient` + `az login` | `OpenAIChatCompletionClient` + clave de Gemini |
| Azure Foundry (de pago) | Plan gratuito de Gemini |

Las lecciones que dependen de servicios propios de Azure se irán adaptando una por una en esta rama.

**Regla de datos:** en el plan gratuito no se usan datos reales de clientes.
