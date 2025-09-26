import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class Gemini:
    def __init__ (self, api_key= None , model_name= "gemini-2.5-flash", 
                  temperature=0.0, system_instructions=None, max_output_tokens=16000,
                  tools = None):
        
        self.model_name = model_name
        self.temperature = temperature
        self.max_output_tokens = max_output_tokens
        self.system_instructions = system_instructions
        self.tools = tools

        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        genai.configure(api_key=self.api_key)

        self.model = genai.GenerativeModel(
            model_name = self.model_name,
            system_instruction = self.system_instructions)

    def __call__(self,prompt):

        generation_config = genai.types.GenerationConfig(
                temperature=self.temperature,
                max_output_tokens=self.max_output_tokens,
                )

        response = self.model.generate_content(
            contents=prompt,
            generation_config = generation_config,
            tools=self.tools
            )
        return response
    
if __name__ == "__main__":
    gemini = Gemini()
    response = gemini("Hello, how are you?")
    print(response)