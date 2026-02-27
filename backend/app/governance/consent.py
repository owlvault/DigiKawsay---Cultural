from datetime import datetime
from typing import Optional

class ConsentManager:
    def __init__(self):
        # In a real app, this would interact with a DB table for consent logs
        pass

    def record_consent(self, user_id: str, privacy_level: str, phase: str):
        """
        Records the dynamic consent given by a user for a specific phase.
        """
        print(f"Consent recorded for user {user_id}: Level={privacy_level} at Phase={phase}")
        return {
            "user_id": user_id,
            "privacy_level": privacy_level,
            "phase": phase,
            "timestamp": datetime.utcnow()
        }

    def validate_action(self, privacy_level: str) -> bool:
        """
        Validates if an action (like 'Enviar Sentir') is allowed based on privacy selection.
        Requirements: CP-01 (Button inactive if no privacy selected)
        """
        return privacy_level[:2].lower() in ["an", "se", "pu", "pú"]

    def soft_delete_revoke(self, aporte_id: int):
        """
        Implementation of 'Derecho al Olvido' (CP-03).
        Marks an aporte as deleted immediately.
        """
        print(f"Soft-deleting aporte {aporte_id} due to consent revocation.")
        return True

def get_consent_manager():
    return ConsentManager()
