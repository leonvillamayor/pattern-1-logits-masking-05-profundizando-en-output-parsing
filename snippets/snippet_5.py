# OpenAI: structured outputs nativos con json_schema
from openai import OpenAI
from pydantic import BaseModel

class Invoice(BaseModel):
    purpose: str
    amount: float
    currency: str

client = OpenAI()
resp = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "Factura: consultoría IA, 1500 EUR"}],
    response_format={
        "type": "json_schema",
        "json_schema": {
            "name": "invoice",
            "schema": Invoice.model_json_schema(),
            "strict": True
        }
    }
)
invoice = Invoice.model_validate_json(resp.choices[0].message.content)