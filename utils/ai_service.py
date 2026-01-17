"""
Servicio de IA para funcionalidades inteligentes
Usando OpenAI API para generar resúmenes, fichas y mapas mentales
"""

from openai import OpenAI
from django.conf import settings
import json


class AIService:
    """Servicio para interactuar con OpenAI API"""
    
    def __init__(self):
        self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = settings.OPENAI_MODEL
    
    def _call_api(self, system_prompt: str, user_prompt: str, response_format: dict = None) -> str:
        """
        Método privado para llamar a la API de OpenAI
        
        Args:
            system_prompt: Instrucciones del sistema
            user_prompt: Prompt del usuario
            response_format: Formato de respuesta JSON (opcional)
        
        Returns:
            str: Respuesta de la API
        """
        try:
            messages = [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ]
            
            kwargs = {
                "model": self.model,
                "messages": messages,
                "temperature": 0.7,
            }
            
            if response_format:
                kwargs["response_format"] = response_format
            
            response = self.client.chat.completions.create(**kwargs)
            return response.choices[0].message.content
        
        except Exception as e:
            raise Exception(f"Error al llamar a la API de OpenAI: {str(e)}")
    
    def generar_resumen(self, titulo: str, contenido: str) -> str:
        """
        Genera un resumen del contenido del apunte
        
        Args:
            titulo: Título del apunte
            contenido: Contenido completo del apunte
        
        Returns:
            str: Resumen generado
        """
        system_prompt = """Eres un asistente experto en educación que ayuda a estudiantes a 
        estudiar de manera efectiva. Tu tarea es generar resúmenes concisos y claros."""
        
        user_prompt = f"""
        Genera un resumen conciso y bien estructurado del siguiente apunte académico.
        El resumen debe capturar los puntos clave y conceptos principales.
        Usa viñetas cuando sea apropiado y mantén un lenguaje claro.
        
        Título: {titulo}
        
        Contenido:
        {contenido}
        
        Genera el resumen en español, con máximo 200 palabras.
        """
        
        return self._call_api(system_prompt, user_prompt)
    
    def generar_fichas_estudio(self, titulo: str, contenido: str) -> list:
        """
        Genera fichas de estudio tipo pregunta-respuesta
        
        Args:
            titulo: Título del apunte
            contenido: Contenido completo del apunte
        
        Returns:
            list: Lista de diccionarios con pregunta y respuesta
        """
        system_prompt = """Eres un asistente experto en educación que crea fichas de estudio 
        efectivas para ayudar a los estudiantes a memorizar y comprender conceptos. 
        Genera preguntas que promuevan el aprendizaje activo."""
        
        user_prompt = f"""
        Genera entre 5 y 10 fichas de estudio basadas en el siguiente contenido.
        Cada ficha debe tener una pregunta clara y una respuesta concisa.
        Las preguntas deben ser variadas: definiciones, aplicaciones, comparaciones, ejemplos.
        
        Título: {titulo}
        
        Contenido:
        {contenido}
        
        Responde ÚNICAMENTE con un JSON válido en este formato exacto:
        {{
            "fichas": [
                {{"pregunta": "texto de pregunta", "respuesta": "texto de respuesta"}},
                {{"pregunta": "texto de pregunta", "respuesta": "texto de respuesta"}}
            ]
        }}
        
        No incluyas ningún texto adicional fuera del JSON.
        """
        
        try:
            response = self._call_api(
                system_prompt, 
                user_prompt,
                response_format={"type": "json_object"}
            )
            
            # Parsear la respuesta JSON
            data = json.loads(response)
            return data.get('fichas', [])
        
        except json.JSONDecodeError:
            raise Exception("Error al parsear la respuesta de la API")
    
    def generar_mapa_mental(self, titulo: str, descripcion: str, apuntes_contenido: list) -> dict:
        """
        Genera estructura de mapa mental para un tema
        
        Args:
            titulo: Título del tema
            descripcion: Descripción del tema
            apuntes_contenido: Lista de contenidos de los apuntes del tema
        
        Returns:
            dict: Estructura jerárquica del mapa mental
        """
        system_prompt = """Eres un asistente experto en crear mapas mentales educativos.
        Genera estructuras jerárquicas claras que ayuden a visualizar conceptos."""
        
        # Unir todos los contenidos de apuntes
        contenido_completo = "\n\n".join(apuntes_contenido) if apuntes_contenido else descripcion
        
        user_prompt = f"""
        Genera un mapa mental jerárquico para el siguiente tema académico.
        El mapa debe tener un nodo principal y subnodos que representen los conceptos clave.
        Incluye entre 4 y 8 subnodos principales.
        
        Título del Tema: {titulo}
        Descripción: {descripcion}
        
        Contenido de Apuntes:
        {contenido_completo}
        
        Responde ÚNICAMENTE con un JSON válido en este formato exacto:
        {{
            "nodo_principal": "texto del nodo principal",
            "subnodos": [
                {{
                    "titulo": "Subnodo 1",
                    "descripcion": "Breve descripción",
                    "conceptos": ["concepto1", "concepto2"]
                }},
                {{
                    "titulo": "Subnodo 2",
                    "descripcion": "Breve descripción",
                    "conceptos": ["concepto1", "concepto2"]
                }}
            ]
        }}
        
        No incluyas ningún texto adicional fuera del JSON.
        """
        
        try:
            response = self._call_api(
                system_prompt, 
                user_prompt,
                response_format={"type": "json_object"}
            )
            
            # Parsear la respuesta JSON
            data = json.loads(response)
            return data
        
        except json.JSONDecodeError:
            raise Exception("Error al parsear la respuesta de la API")


# Instancia global del servicio
ai_service = AIService()
