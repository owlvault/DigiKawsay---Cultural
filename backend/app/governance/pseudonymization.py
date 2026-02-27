import hashlib
import hmac

class Pseudonymizer:
    def __init__(self, secret_salt: str):
        self.secret_salt = secret_salt.encode()

    def pseudonymize(self, user_id: str) -> str:
        """
        Creates a dynamic pseudonym using HMAC-SHA256 for traceabilty without exposure.
        H(ID_usuario + Salt_secreto)
        """
        h = hmac.new(self.secret_salt, user_id.encode(), hashlib.sha256)
        return h.hexdigest()

# Example usage/placeholder for the Ethics Committee's key handling
def get_pseudonymizer():
    # In production, this salt should come from a secure Vault/HSM
    return Pseudonymizer(secret_salt="temporary_dev_salt_change_me")
