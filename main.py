"""
AI Product Description Generator - Create compelling product descriptions.
"""
import os, requests

class ProductDescGenerator:
    def __init__(self, api_key: str = ""):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY", "")

    def generate(self, product: str, features: list = None, tone: str = "professional") -> str:
        feat = ", ".join(features) if features else "various features"
        prompt = f"Write a {tone} product description for: {product}. Features: {feat}"
        if not self.api_key:
            return f"[{product}] A high-quality product with {feat}."
        resp = requests.post("https://api.openai.com/v1/chat/completions",
            headers={"Authorization": f"Bearer {self.api_key}"},
            json={"model": "gpt-3.5-turbo", "messages": [{"role":"user","content":prompt}]}, timeout=30)
        return resp.json().get("choices",[{}])[0].get("message",{}).get("content","")

if __name__ == "__main__":
    g = ProductDescGenerator()
    print(g.generate("Wireless Headphones", ["Noise cancelling", "30h battery"]))
