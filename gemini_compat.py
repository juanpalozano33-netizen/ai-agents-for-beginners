"""Ajuste para usar el Microsoft Agent Framework con modelos Gemini 3.

Cuando un agente usa herramientas, Gemini 3 exige que cada llamada a herramienta
que se le reenvía traiga una "firma de razonamiento" (thought_signature). El
Agent Framework no la conserva, y Gemini responde con error 400.

Google documenta un valor de reemplazo, "skip_thought_signature_validator",
para estos casos. Este módulo lo agrega a las llamadas que no tienen firma.
Google advierte que puede bajar un poco la calidad del razonamiento; para el
curso es suficiente.

Uso:
    import gemini_compat
    gemini_compat.activar()
"""

from openai.resources.chat import completions as _oc

FIRMA_REEMPLAZO = "skip_thought_signature_validator"
_activado = False


def _agregar_firmas(mensajes):
    for mensaje in mensajes or []:
        if not isinstance(mensaje, dict) or mensaje.get("role") != "assistant":
            continue
        for llamada in mensaje.get("tool_calls") or []:
            if not isinstance(llamada, dict):
                continue
            google = llamada.setdefault("extra_content", {}).setdefault("google", {})
            google.setdefault("thought_signature", FIRMA_REEMPLAZO)


def activar():
    """Activa el ajuste una sola vez por sesión de Python."""
    global _activado
    if _activado:
        return
    original = _oc.AsyncCompletions.create

    async def create(self, *args, **kwargs):
        _agregar_firmas(kwargs.get("messages"))
        return await original(self, *args, **kwargs)

    _oc.AsyncCompletions.create = create
    _activado = True
