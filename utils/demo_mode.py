"""
Mode démo pour tester LangChain sans appels API réels.
Permet d'apprendre et d'expérimenter sans consommer les appels API Gemini.
"""

import os
from typing import Optional
from langchain_google_genai import ChatGoogleGenerativeAI
from utils.mock_llm import MockLLM


def get_llm(use_demo: Optional[bool] = None) -> any:
    """
    Retourne un LLM selon le mode (démo ou réel).
    
    Args:
        use_demo: Si True, utilise le mock. Si None, lit depuis .env
    
    Returns:
        LLM: Instance de LLM (MockLLM ou ChatGoogleGenerativeAI)
    """
    # Détermine le mode à utiliser
    if use_demo is None:
        demo_mode = os.getenv("DEMO_MODE", "false").lower() == "true"
    else:
        demo_mode = use_demo
    
    if demo_mode:
        print("[MODE DEMO] Active - Utilisation du Mock LLM (pas d'appels API)")
        return MockLLM()
    else:
        # Mode réel avec Gemini
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            print("[ATTENTION] Cle API non trouvee. Passage en mode DEMO automatique.")
            print("   Pour utiliser l'API reelle, definissez GOOGLE_API_KEY dans .env")
            return MockLLM()
        
        print("[MODE REEL] Active - Utilisation de l'API Google AI Studio")
        # Modèles disponibles via Google AI Studio (essayer dans cet ordre)
        # Gemma 3 27B : modèle choisi avec limites généreuses (30 RPM, 14.4K RPD, 15K TPM)
        # Gemini 2.5 Flash : alternative rapide
        # Gemini 1.5 Pro : alternative puissante
        models_to_try = [
            "gemma-3-27b-it",       # Modèle choisi : 30 RPM, 14.4K RPD, 15K TPM (instruction-tuned)
            "gemini-2.5-flash",      # Alternative : 5 RPM, 20 RPD, 250K TPM
            "gemini-1.5-pro",        # Alternative : plus puissant
            "gemini-1.5-flash",      # Alternative : rapide et économique
            "gemini-pro",            # Ancien nom (compatibilité)
        ]
        
        for model_name in models_to_try:
            try:
                llm = ChatGoogleGenerativeAI(
                    model=model_name,
                    google_api_key=api_key,
                    temperature=0.7,
                )
                # Tester avec un appel simple pour vérifier que le modèle fonctionne
                try:
                    llm.invoke("test")
                except Exception as test_error:
                    if "NOT_FOUND" in str(test_error) or "404" in str(test_error):
                        if model_name == models_to_try[-1]:
                            print(f"[ATTENTION] Aucun modele disponible avec cette cle API.")
                            print(f"   Passage en mode DEMO automatique.")
                            print(f"   Pour utiliser l'API reelle, verifiez votre cle API et les modeles disponibles.")
                            return MockLLM()
                        continue
                    raise
                print(f"   Modele utilise : {model_name}")
                return llm
            except Exception as e:
                if model_name == models_to_try[-1]:  # Dernier modèle
                    print(f"[ATTENTION] Aucun modele disponible. Passage en mode DEMO.")
                    print(f"   Erreur : {str(e)[:100]}...")
                    return MockLLM()
                continue


def is_demo_mode() -> bool:
    """
    Vérifie si le mode démo est activé.
    
    Returns:
        bool: True si le mode démo est activé
    """
    return os.getenv("DEMO_MODE", "false").lower() == "true"


if __name__ == "__main__":
    # Test du mode démo
    print("Test du mode démo...")
    
    # Test avec mode démo
    print("\n1. Test avec mode démo activé :")
    llm_demo = get_llm(use_demo=True)
    response = llm_demo("Bonjour")
    print(f"Réponse : {response}")
    
    # Test avec mode réel (si clé API disponible)
    print("\n2. Test avec mode réel :")
    llm_real = get_llm(use_demo=False)
    print(f"Type : {type(llm_real)}")
