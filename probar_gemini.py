"""Diagnóstico: prueba el Agent Framework con Gemini y muestra qué envía y qué responde.

Uso (en la raíz del curso):  python probar_gemini.py
No imprime la clave.
"""

import asyncio
import json
import os
from pathlib import Path

from dotenv import load_dotenv
from openai.resources.chat import completions as oc

load_dotenv(Path(__file__).resolve().parent / ".env")

BASE_URL = os.getenv("GEMINI_BASE_URL", "https://generativelanguage.googleapis.com/v1beta/openai/")
MODELO = os.getenv("GEMINI_MODEL_ID", "gemini-3.5-flash-lite")

_original = oc.AsyncCompletions.create


async def _espiar(self, *args, **kwargs):
    resumen = {k: v for k, v in kwargs.items() if k not in ("messages", "tools")}
    print("  ENVIA parametros:", json.dumps(resumen, default=str)[:400])
    if kwargs.get("tools"):
        print("  ENVIA tools:", json.dumps(kwargs["tools"], default=str)[:400])
    try:
        return await _original(self, *args, **kwargs)
    except Exception as e:  # noqa: BLE001
        print("  RESPUESTA ERROR:", getattr(e, "body", None) or e)
        raise


oc.AsyncCompletions.create = _espiar

import gemini_compat  # noqa: E402

gemini_compat.activar()

from agent_framework import tool  # noqa: E402
from agent_framework.openai import OpenAIChatCompletionClient  # noqa: E402


@tool(approval_mode="never_require")
def obtener_destinos() -> list[str]:
    """Devuelve una lista de destinos de vacaciones."""
    return ["Cartagena", "San Andrés", "Bali"]


async def prueba(nombre, tools, stream=False):
    print(f"\n== {nombre} ==")
    provider = OpenAIChatCompletionClient(base_url=BASE_URL, api_key=os.getenv("GEMINI_API_KEY"), model=MODELO)
    agente = provider.as_agent(name="Prueba", instructions="Responde corto y en español.", tools=tools)
    try:
        if stream:
            texto = ""
            async for parte in agente.run("Recomienda una playa", stream=True):
                texto += str(parte)
        else:
            texto = str(await agente.run("Recomienda una playa"))
        print("  OK:", texto[:120].replace("\n", " "))
    except Exception as e:  # noqa: BLE001
        print("  FALLO:", type(e).__name__)


async def main():
    print("Modelo:", MODELO)
    await prueba("1. Sin herramientas", [])
    await prueba("2. Con herramienta", [obtener_destinos])
    await prueba("3. Streaming con herramienta", [obtener_destinos], stream=True)


asyncio.run(main())
