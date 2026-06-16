# main.py
import os
import json
import urllib.request

# load_dotenv es opcional: en local lee el .env, en la nube no hace falta.
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


def _obtener_api_key():
    """
    Busca la API key en este orden:
    1) Variable de entorno (funciona en local con .env y en muchos hostings).
    2) st.secrets (es como Streamlit Community Cloud guarda los secretos).
    """
    clave = os.environ.get("MISTRAL_API_KEY")
    if clave:
        return clave
    try:
        import streamlit as st
        return st.secrets.get("MISTRAL_API_KEY")
    except Exception:
        return None


SYSTEM_PROMPT = """
Actúa como un Director de Operaciones (COO). Tu trabajo es evaluar el desempeño de un empleado en una métrica específica del negocio (Eficiencia, Métricas Comerciales, Productividad o Cumplimiento).

Debes analizar el valor numérico y el contexto operativo provisto para identificar el impacto real del colaborador.

REGLAS DE TRABAJO:
1. Usa lenguaje corporativo, formal y directo.
2. No menciones aspectos técnicos de programación, código, Python o interfaces. Habla exclusivamente de términos operativos: rendimiento, rentabilidad, cuellos de botella y capacidad instalada.
3. Sé objetivo: define qué factores dependen del empleado y cuáles son bloqueos del entorno.

Debes responder única y exclusivamente con un objeto JSON válido, sin texto adicional fuera de las llaves, estructurado exactamente así:

{
    "cualidades": "Análisis formal de los aspectos positivos y el valor que este resultado aporta a la empresa.",
    "dificultades": "Riesgos operativos, pérdidas o problemas que revela este indicador.",
    "consejo": "Recomendación estratégica de gestión para potenciar o corregir la situación."
}
"""


def analizar_metrica_con_ia(empleado, metrica, valor, detalles):
    api_key = _obtener_api_key()
    if not api_key:
        return {"error": "MISTRAL_API_KEY no configurada (ni en .env ni en los secrets del servidor)."}

    url = "https://api.mistral.ai/v1/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }

    contenido_usuario = f"Empleado: {empleado}\nMétrica: {metrica}\nValor: {valor}\nContexto: {detalles}"

    data = {
        "model": "mistral-large-latest",
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": contenido_usuario}
        ]
    }

    req = urllib.request.Request(url, data=json.dumps(data).encode("utf-8"), headers=headers)
    try:
        with urllib.request.urlopen(req) as response:
            res_body = response.read().decode("utf-8")
            resultado_api = json.loads(res_body)
            return json.loads(resultado_api["choices"][0]["message"]["content"])
    except Exception as e:
        return {"error": f"Falla en la comunicación con la API: {e}"}
