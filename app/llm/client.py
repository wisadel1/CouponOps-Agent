from google import genai
from google.genai import types

from app.config import settings

class LLMClient:
	def __init__(self):
		self.model = settings.gemini_model
		
		self.client = genai.Client(
			api_key = settings.gemini_api_key
		)
		
	def generate(
			self,
			prompt: str,
			system_instruction: str
	) -> str:
		response = self.client.models.generate_content(
			model = self.model,
			contents = prompt,
			config = types.GenerateContentConfig(
				system_instruction = system_instruction,
				temperature = 0.3,
				max_output_tokens = 512
			)
		)
		
		if response.text is None:
			raise RuntimeError("模型没有返回文本内容")
		
		return response.text
	
	def close(self):
		self.client.close()