from typing import List
from enum import Enum
import os
from langchain_google_genai import GoogleGenerativeAIEmbeddings

class ADAPhase(Enum):
    PROVOCACION = "Provocación"
    DELIBERACION = "Deliberación"
    ESPEJO = "Espejo"
    CONVERGENCIA = "Convergencia"

class ADAEngine:
    def __init__(self, current_phase: ADAPhase = ADAPhase.PROVOCACION):
        self.current_phase = current_phase
        self.api_key = os.getenv("GOOGLE_API_KEY")
        if self.api_key:
            self.embeddings_model = GoogleGenerativeAIEmbeddings(model="models/embedding-001", google_api_key=self.api_key)
        else:
            self.embeddings_model = None

    def next_phase(self):
        """
        Transitions to the next phase in the ADA cycle.
        """
        phases = list(ADAPhase)
        current_index = phases.index(self.current_phase)
        if current_index < len(phases) - 1:
            self.current_phase = phases[current_index + 1]
        return self.current_phase

    def validate_transition(self, conditions: dict) -> bool:
        """
        Validates if moving to the next phase is allowed based on participation/quality.
        Example: Requirement that 50 users have passed through 'Espejo' before 'Convergencia'.
        """
        if self.current_phase == ADAPhase.ESPEJO:
            return conditions.get("users_read_others", 0) >= 50
        return True
        
    async def get_embedding(self, text: str) -> List[float]:
        """
        Generates a vector embedding for a given text using Google Text Embeddings.
        """
        if not self.embeddings_model:
            return None # Placeholder si no hay API key
        try:
            return self.embeddings_model.embed_query(text)
        except Exception as e:
            print(f"Error generando embedding: {e}")
            return None

    async def get_semantic_mirror_matches(self, user_aporte_vector: List[float], all_aportes: List[dict]) -> List[dict]:
        """
        Implementation of 'El Espejo' (Algorithm Crítico).
        Uses cosine similarity to find complementary or antagonistic views.
        """
        # Placeholder for similarity logic (pgvector query is recommended here)
        return [] # Returns 3 matching aportes as per requirements

def get_ada_engine():
    return ADAEngine()
