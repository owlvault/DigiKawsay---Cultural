from typing import Dict, Any
import os
import google.generativeai as genai
from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field

class AnalysisResult(BaseModel):
    sentiment: str = Field(description="El sentimiento general del texto: Positivo, Negativo o Neutral")
    rationality: str = Field(description="El tipo de racionalidad weberiana: racional-legal, tradicional o afectiva")
    confidence: float = Field(description="Un valor de 0 a 1 indicando la confianza en el análisis")

class Entity(BaseModel):
    name: str = Field(description="El nombre de la entidad cultural/social (ej: 'El Río', 'La Alcaldía', 'Los Abuelos')")
    type: str = Field(description="El tipo de entidad (ej: 'Naturaleza', 'Institución', 'Actor', 'Concepto')")

class Relationship(BaseModel):
    source: str = Field(description="Nombre de la entidad origen (debe coincidir exactamente con name de Entity)")
    target: str = Field(description="Nombre de la entidad destino")
    type: str = Field(description="Verbo o relación (ej: 'AFECTA_A', 'CUIDA_A', 'DEPENDE_DE')")

class GraphExtractionResult(BaseModel):
    entities: list[Entity]
    relationships: list[Relationship]

class NLPService:
    def __init__(self):
        self.api_key = os.getenv("GOOGLE_API_KEY")
        if self.api_key:
            genai.configure(api_key=self.api_key)
        
        # Modelo para transcribir audio (es mejor usar los modelos generativos directos para subir archivos)
        self.audio_model = genai.GenerativeModel('gemini-2.5-flash')
        
        # Modelo de Langchain para análisis estructurado (LLM)
        if self.api_key:
            self.llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", api_key=self.api_key, temperature=0.1)
        else:
            self.llm = None

    async def transcribe_voice(self, audio_file_path: str) -> str:
        """
        Transcribes audio using Google Gemini 1.5 Pro/Flash by uploading the file.
        """
        if not self.api_key:
            return "Transcripción de ejemplo (api_key no configurada)"
            
        try:
            # Sube el archivo de audio a la API de Gemini
            audio_file = genai.upload_file(path=audio_file_path)
            
            # Pide a Gemini que escuche el audio y lo transcriba
            response = self.audio_model.generate_content(
                [audio_file, "Por favor, transcribe este archivo de audio exactamente como se escucha. Solo retorna la transcripción."]
            )
            
            # Limpia (elimina) el archivo de los servidores de Google
            genai.delete_file(audio_file.name)
            
            return response.text.strip()
        except Exception as e:
            print(f"Error en transcription: {e}")
            return "Error al transcribir el audio."

    async def analyze_sentiment_and_rationality(self, text: str) -> Dict[str, Any]:
        """
        Analyzes text to detect Weberian rationalities (racional-legal, tradicional, afectiva)
        and sentiment using Google Gemini via Langchain Structured Output.
        """
        if not self.llm:
            return {
                "sentiment": "neutral",
                "rationality": "indeterminada",
                "confidence": 0.0
            }
            
        try:
            structured_llm = self.llm.with_structured_output(AnalysisResult)
            prompt = (
                "Analiza el siguiente texto y determina su sentimiento general "
                "(Positivo, Negativo, Neutral) y su racionalidad según la teoría de Max Weber "
                "(escoge entre: racional-legal, tradicional, afectiva). El texto es:\n\n"
                f"\"{text}\""
            )
            
            result: AnalysisResult = structured_llm.invoke(prompt)
            
            return {
                "sentiment": result.sentiment,
                "rationality": result.rationality,
                "confidence": result.confidence
            }
        except Exception as e:
            print(f"Error en análisis NLP: {e}")
            return {
                "sentiment": "error",
                "rationality": "error",
                "confidence": 0.0
            }

    async def extract_graph_entities(self, text: str) -> Dict[str, Any]:
        if not self.llm:
            return {"entities": [], "relationships": []}
        
        try:
            structured_llm = self.llm.with_structured_output(GraphExtractionResult)
            prompt = f"""
            Analiza el siguiente texto aportado a una asamblea digital y extrae las entidades 
            y sus relaciones para formar un grafo de conocimiento. Entidades pueden ser actores sociales, 
            lugares naturales, instituciones políticas, o conceptos importantes.
            Texto:
            "{text}"
            """
            
            result: GraphExtractionResult = structured_llm.invoke(prompt)
            
            return {
                "entities": [{"name": e.name, "type": e.type} for e in result.entities],
                "relationships": [{"from": r.source, "to": r.target, "type": r.type} for r in result.relationships]
            }
        except Exception as e:
            print(f"Error extracting graph data: {e}")
            return {"entities": [], "relationships": []}

def get_nlp_service():
    return NLPService()
