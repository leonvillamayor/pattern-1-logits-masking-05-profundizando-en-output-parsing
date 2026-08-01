# Gemini: response_schema apunta directamente a la clase Pydantic
from google.generativeai import GenerativeModel, GenerationConfig
import google.generativeai.types as gen_types

model = GenerativeModel("gemini-2.0-flash")
resp = model.generate_content(
    "Factura: consultoría IA, 1500 EUR",
    generation_config=GenerationConfig(
        response_mime_type="application/json",
        response_schema=Invoice,
    )
)
invoice = Invoice.model_validate_json(resp.text)