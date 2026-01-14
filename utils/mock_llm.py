"""
Mock LLM pour tester sans appels API réels.
Utile pour économiser les appels API Gemini (limites : 5/min, 50/jour).
"""

from langchain_core.language_models.llms import LLM
from langchain_core.callbacks.manager import CallbackManagerForLLMRun
from typing import Optional, List, Any, ClassVar, Dict
import time


class MockLLM(LLM):
    """
    Mock LLM qui simule un LLM réel sans faire d'appels API.
    Retourne des réponses pré-définies basées sur le prompt.
    """
    
    # Réponses pré-définies pour différents types de prompts
    RESPONSES: ClassVar[Dict[str, str]] = {
        "bonjour": "Bonjour ! Comment puis-je vous aider aujourd'hui ?",
        "explique": "Voici une explication détaillée du concept demandé...",
        "résume": "Voici un résumé concis des informations demandées...",
        "traduis": "Voici la traduction demandée...",
        "code": "Voici un exemple de code pour répondre à votre question...",
    }
    
    @property
    def _llm_type(self) -> str:
        return "mock"
    
    def _call(
        self,
        prompt: str,
        stop: Optional[List[str]] = None,
        run_manager: Optional[CallbackManagerForLLMRun] = None,
        **kwargs: Any,
    ) -> str:
        """
        Simule un appel LLM avec une réponse basée sur le prompt.
        Ajoute un petit délai pour simuler la latence réseau.
        """
        # Simule un délai réseau
        time.sleep(0.1)
        
        # Cherche une réponse pré-définie basée sur des mots-clés
        prompt_lower = prompt.lower()
        
        for keyword, response in self.RESPONSES.items():
            if keyword in prompt_lower:
                return f"[MOCK] {response}"
        
        # Réponse par défaut
        return f"[MOCK] Voici une réponse simulée pour le prompt : {prompt[:50]}..."


def get_mock_llm():
    """
    Fonction utilitaire pour obtenir une instance de MockLLM.
    
    Returns:
        MockLLM: Instance du mock LLM
    """
    return MockLLM()


if __name__ == "__main__":
    # Test du mock LLM
    print("Test du Mock LLM...")
    llm = get_mock_llm()
    
    test_prompts = [
        "Bonjour, comment allez-vous ?",
        "Explique-moi comment fonctionne LangChain",
        "Résume ce document",
    ]
    
    for prompt in test_prompts:
        print(f"\nPrompt: {prompt}")
        print(f"Réponse: {llm(prompt)}")
