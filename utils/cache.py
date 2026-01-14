"""
Cache simple pour stocker les réponses LLM et éviter les appels API répétés.
Utile pour économiser les appels API Gemini.
"""

import hashlib
import json
import os
from typing import Optional, Dict, Any


class LLMCache:
    """
    Cache simple en mémoire et sur disque pour les réponses LLM.
    """
    
    def __init__(self, cache_file: str = ".llm_cache.json"):
        """
        Initialise le cache.
        
        Args:
            cache_file: Chemin vers le fichier de cache sur disque
        """
        self.cache_file = cache_file
        self.memory_cache: Dict[str, str] = {}
        self._load_cache()
    
    def _hash_prompt(self, prompt: str, model: str = "default") -> str:
        """
        Crée un hash du prompt pour l'utiliser comme clé de cache.
        
        Args:
            prompt: Le prompt à hasher
            model: Le modèle utilisé (pour différencier les caches)
        
        Returns:
            str: Hash du prompt
        """
        content = f"{model}:{prompt}"
        return hashlib.md5(content.encode()).hexdigest()
    
    def _load_cache(self):
        """Charge le cache depuis le fichier si il existe."""
        if os.path.exists(self.cache_file):
            try:
                with open(self.cache_file, 'r', encoding='utf-8') as f:
                    self.memory_cache = json.load(f)
                print(f"✅ Cache chargé : {len(self.memory_cache)} entrées")
            except Exception as e:
                print(f"⚠️ Erreur lors du chargement du cache : {e}")
                self.memory_cache = {}
    
    def _save_cache(self):
        """Sauvegarde le cache sur disque."""
        try:
            with open(self.cache_file, 'w', encoding='utf-8') as f:
                json.dump(self.memory_cache, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"⚠️ Erreur lors de la sauvegarde du cache : {e}")
    
    def get(self, prompt: str, model: str = "default") -> Optional[str]:
        """
        Récupère une réponse depuis le cache.
        
        Args:
            prompt: Le prompt à chercher
            model: Le modèle utilisé
        
        Returns:
            Optional[str]: La réponse en cache ou None si non trouvée
        """
        key = self._hash_prompt(prompt, model)
        return self.memory_cache.get(key)
    
    def set(self, prompt: str, response: str, model: str = "default"):
        """
        Stocke une réponse dans le cache.
        
        Args:
            prompt: Le prompt
            response: La réponse à stocker
            model: Le modèle utilisé
        """
        key = self._hash_prompt(prompt, model)
        self.memory_cache[key] = response
        self._save_cache()
    
    def clear(self):
        """Vide le cache."""
        self.memory_cache = {}
        if os.path.exists(self.cache_file):
            os.remove(self.cache_file)
        print("✅ Cache vidé")
    
    def stats(self) -> Dict[str, Any]:
        """
        Retourne des statistiques sur le cache.
        
        Returns:
            Dict avec les statistiques du cache
        """
        return {
            "entries": len(self.memory_cache),
            "cache_file": self.cache_file,
            "exists": os.path.exists(self.cache_file),
        }


# Instance globale du cache
_cache_instance: Optional[LLMCache] = None


def get_cache() -> LLMCache:
    """
    Obtient l'instance globale du cache (singleton).
    
    Returns:
        LLMCache: Instance du cache
    """
    global _cache_instance
    if _cache_instance is None:
        _cache_instance = LLMCache()
    return _cache_instance


if __name__ == "__main__":
    # Test du cache
    print("Test du cache LLM...")
    cache = get_cache()
    
    # Test d'ajout
    cache.set("Test prompt", "Test response")
    
    # Test de récupération
    result = cache.get("Test prompt")
    print(f"Résultat récupéré : {result}")
    
    # Statistiques
    print(f"\nStatistiques : {cache.stats()}")
