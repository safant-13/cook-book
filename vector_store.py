import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
import json
from typing import List, Dict, Any
from config import CHROMA_PERSIST_DIRECTORY
from recipes_data import get_recipes

class RecipeVectorStore:
    def __init__(self):
        """Initialize the ChromaDB vector store for recipes"""
        self.client = chromadb.PersistentClient(
            path=CHROMA_PERSIST_DIRECTORY,
            settings=Settings(anonymized_telemetry=False)
        )
        
        # Initialize embedding model
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        
        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name="recipes",
            metadata={"hnsw:space": "cosine"}
        )
    
    def create_recipe_text(self, recipe: Dict[str, Any]) -> str:
        """Create a searchable text representation of a recipe"""
        ingredients_text = ", ".join(recipe["ingredients"])
        return f"""
        Recipe: {recipe['name']}
        Ingredients: {ingredients_text}
        Instructions: {recipe['instructions']}
        Cuisine: {recipe['cuisine']}
        Difficulty: {recipe['difficulty']}
        Cooking Time: {recipe['cooking_time']}
        """.strip()
    
    def add_recipes(self, recipes: List[Dict[str, Any]]):
        """Add recipes to the vector store"""
        texts = []
        metadatas = []
        ids = []
        
        for recipe in recipes:
            text = self.create_recipe_text(recipe)
            texts.append(text)
            metadatas.append({
                "name": recipe["name"],
                "cuisine": recipe["cuisine"],
                "difficulty": recipe["difficulty"],
                "cooking_time": recipe["cooking_time"],
                "ingredients": json.dumps(recipe["ingredients"])
            })
            ids.append(str(recipe["id"]))
        
        # Generate embeddings
        embeddings = self.embedding_model.encode(texts).tolist()
        
        # Add to collection
        self.collection.add(
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas,
            ids=ids
        )
        
        print(f"Added {len(recipes)} recipes to vector store")
    
    def search_recipes(self, query: str, n_results: int = 5) -> List[Dict[str, Any]]:
        """Search for recipes based on ingredients or description"""
        # Generate query embedding
        query_embedding = self.embedding_model.encode([query]).tolist()[0]
        
        # Search in collection
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results,
            include=["documents", "metadatas", "distances"]
        )
        
        # Format results
        formatted_results = []
        for i in range(len(results["ids"][0])):
            formatted_results.append({
                "id": results["ids"][0][i],
                "name": results["metadatas"][0][i]["name"],
                "cuisine": results["metadatas"][0][i]["cuisine"],
                "difficulty": results["metadatas"][0][i]["difficulty"],
                "cooking_time": results["metadatas"][0][i]["cooking_time"],
                "ingredients": json.loads(results["metadatas"][0][i]["ingredients"]),
                "document": results["documents"][0][i],
                "similarity_score": 1 - results["distances"][0][i]  # Convert distance to similarity
            })
        
        return formatted_results
    
    def initialize_with_sample_data(self):
        """Initialize the vector store with sample recipe data"""
        recipes = get_recipes()
        
        # Check if collection is empty
        if self.collection.count() == 0:
            self.add_recipes(recipes)
        else:
            print("Vector store already contains recipes")

# Initialize the vector store
vector_store = RecipeVectorStore()
