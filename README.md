# 🦜🔗 Apprendre LangChain - Du Zéro au Héros

<div align="center">

![LangChain](https://img.shields.io/badge/LangChain-🦜🔗-green)
![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Gemini](https://img.shields.io/badge/Google-Gemini-orange)
![Notebooks](https://img.shields.io/badge/Notebooks-13-purple)

**Une série de 13 notebooks interactifs pour maîtriser LangChain avec Google Gemini**

[🚀 Démarrer](#-installation) • [📚 Les Notebooks](#-les-notebooks) • [🎯 Prérequis](#-prérequis)

</div>

---

## 🎯 C'est quoi ce projet ?

Une formation **progressive et fun** pour apprendre LangChain, de "c'est quoi un LLM ?" jusqu'à "je construis des agents autonomes avec supervision humaine".

Chaque notebook est :
- 📖 **Pédagogique** : Explications claires avec des analogies
- 🎮 **Interactif** : Du code à exécuter, pas juste à lire
- 😄 **Fun** : Parce qu'apprendre ne doit pas être ennuyeux

---

## 📚 Les Notebooks

| # | Notebook | Concept | Difficulté |
|---|----------|---------|------------|
| 01 | `01_basic_llm.ipynb` | Premier appel à un LLM | ⭐ |
| 02 | `02_prompts.ipynb` | Templates de prompts | ⭐ |
| 03 | `03_chains.ipynb` | Chaînes d'opérations | ⭐⭐ |
| 04 | `04_output_parsers.ipynb` | Structurer les réponses | ⭐⭐ |
| 05 | `05_memory.ipynb` | Mémoire conversationnelle | ⭐⭐ |
| 06 | `06_rag_basic.ipynb` | RAG (Retrieval Augmented Generation) | ⭐⭐⭐ |
| 07 | `07_agents.ipynb` | Agents avec outils | ⭐⭐⭐ |
| 08 | `08_rag_agent.ipynb` | Agent RAG combiné | ⭐⭐⭐ |
| 09 | `09_agent_api.ipynb` | Agent avec APIs externes | ⭐⭐⭐ |
| 10 | `10_chatbot_memory.ipynb` | Chatbot multi-sessions | ⭐⭐⭐ |
| 11 | `11_langgraph.ipynb` | **LangGraph** : Workflows d'agents | ⭐⭐⭐⭐ |
| 12 | `12_human_in_the_loop.ipynb` | Supervision humaine (HITL) | ⭐⭐⭐⭐ |
| 13 | `13_langsmith.ipynb` | Observabilité & debugging | ⭐⭐⭐ |

---

## 🚀 Installation

### 1. Cloner le repo

```bash
git clone https://github.com/votre-username/langchain-notebooks.git
cd langchain-notebooks
```

### 2. Créer l'environnement virtuel

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Configurer les clés API

```bash
cp .env.example .env
# Éditez .env et ajoutez votre clé Google Gemini
```

🔑 **Obtenez votre clé Gemini gratuite** : [Google AI Studio](https://aistudio.google.com/app/apikey)

### 5. Lancer Jupyter

```bash
jupyter lab
# ou
jupyter notebook
```

---

## 🎯 Prérequis

- **Python 3.10+**
- **Une clé API Google Gemini** (gratuite)
- Connaissances de base en Python
- Envie d'apprendre ! 🚀

---

## 📁 Structure du projet

```
langchain-notebooks/
├── 📓 01_basic_llm.ipynb      # Notebooks d'apprentissage
├── 📓 02_prompts.ipynb
├── 📓 ...
├── 📓 13_langsmith.ipynb
├── 📁 utils/                   # Utilitaires (cache, mocks)
│   ├── cache.py
│   ├── demo_mode.py
│   └── mock_llm.py
├── 📄 requirements.txt         # Dépendances Python
├── 📄 .env.example            # Template de configuration
└── 📄 menu_chez_rag.txt       # Fichier de test pour RAG
```

---

## 💡 Conseils

### Mode Démo (économiser les appels API)

```bash
# Dans .env
DEMO_MODE=true
```

### Limites API Gemini

Le modèle gratuit a des limites :
- 30 requêtes/minute
- 14 400 requêtes/jour

Les notebooks sont conçus pour rester dans ces limites. 😉

---

## 🔍 LangSmith (Optionnel)

Le notebook 13 utilise **LangSmith** pour le debugging. C'est optionnel mais super utile !

1. Créez un compte sur [smith.langchain.com](https://smith.langchain.com)
2. Ajoutez votre clé dans `.env` :

```bash
LANGCHAIN_API_KEY="votre_clé"
LANGCHAIN_TRACING_V2="true"
LANGCHAIN_PROJECT="langchain-notebooks"
```

---

## 🤝 Contribution

Les PRs sont les bienvenues ! Si vous trouvez une erreur ou voulez ajouter un notebook, n'hésitez pas.

---

## 📖 Ressources

- [Documentation LangChain](https://python.langchain.com/)
- [Documentation LangGraph](https://langchain-ai.github.io/langgraph/)
- [LangSmith](https://smith.langchain.com/)
- [Google AI Studio](https://aistudio.google.com/)

---

<div align="center">

**Fait avec ❤️ et beaucoup de ☕**
En vrai, Merci Opus 4.5

*"Un voyage de mille miles commence par un premier `pip install langchain`"*

</div>
