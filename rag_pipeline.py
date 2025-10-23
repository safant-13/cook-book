from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.schema import HumanMessage, SystemMessage
from typing import List, Dict, Any
import json
from config import GEMINI_API_KEY
from vector_store import vector_store

class RecipeRAG:
    def __init__(self):
        """Initialize the RAG system for recipe recommendations"""
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-pro",
            google_api_key=GEMINI_API_KEY,
            temperature=0.7
        )
        self.vector_store = vector_store
    
    def search_and_generate(self, user_ingredients: str, max_recipes: int = 3) -> Dict[str, Any]:
        """
        Search for recipes based on ingredients and generate a response using LLM
        """
        # Search for relevant recipes
        search_results = self.vector_store.search_recipes(
            query=user_ingredients,
            n_results=max_recipes
        )
        
        if not search_results:
            return {
                "success": False,
                "message": "No recipes found for the given ingredients.",
                "recipes": []
            }
        
        # Prepare context for LLM
        context = self._prepare_context(search_results)
        
        # Generate response using LLM
        response = self._generate_response(user_ingredients, context, search_results)
        
        return {
            "success": True,
            "message": response,
            "recipes": search_results,
            "context": context
        }
    
    def _prepare_context(self, search_results: List[Dict[str, Any]]) -> str:
        """Prepare context from search results for the LLM"""
        context_parts = []
        
        for i, recipe in enumerate(search_results, 1):
            context_parts.append(f"""
Recipe {i}: {recipe['name']}
- Cuisine: {recipe['cuisine']}
- Difficulty: {recipe['difficulty']}
- Cooking Time: {recipe['cooking_time']}
- Ingredients: {', '.join(recipe['ingredients'])}
- Instructions: {recipe['document'].split('Instructions: ')[1].split('Cuisine:')[0].strip()}
- Similarity Score: {recipe['similarity_score']:.2f}
""")
        
        return "\n".join(context_parts)
    
    def _generate_response(self, user_ingredients: str, context: str, recipes: List[Dict[str, Any]]) -> str:
        """Generate a natural language response using the LLM"""
        
        system_prompt = """You are a helpful cooking assistant. Based on the user's ingredients and the recipe search results, provide a friendly and informative response. 

Your response should:
1. Acknowledge the ingredients the user has
2. Suggest the most suitable recipes from the search results
3. Provide helpful cooking tips or modifications if needed
4. Be encouraging and enthusiastic about cooking

Keep your response conversational and helpful, around 2-3 paragraphs."""

        human_prompt = f"""
User has these ingredients: {user_ingredients}

Here are the relevant recipes found:

{context}

Please provide a helpful response suggesting which recipes would work best with their ingredients and any helpful tips.
"""

        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=human_prompt)
        ]
        
        try:
            response = self.llm(messages)
            return response.content
        except Exception as e:
            return f"I found some great recipes for your ingredients! Here are the top matches: {', '.join([recipe['name'] for recipe in recipes[:3]])}. Check out the detailed recipes below for cooking instructions."
    
    def get_recipe_details(self, recipe_id: str) -> Dict[str, Any]:
        """Get detailed information about a specific recipe"""
        # This would typically query the original recipe database
        # For now, we'll search and return the first match
        results = self.vector_store.search_recipes(f"recipe id {recipe_id}", n_results=1)
        
        if results:
            return results[0]
        return None

# Initialize the RAG system
recipe_rag = RecipeRAG()
