# 🍳 CookBook RAG - AI-Powered Recipe Finder

A simple yet powerful LLM RAG (Retrieval-Augmented Generation) application that helps you find delicious recipes based on the ingredients you have available.

## ✨ Features

- **AI-Powered Search**: Uses semantic search to find recipes based on your ingredients
- **RAG Pipeline**: Combines vector search with LLM generation for intelligent recipe recommendations
- **Beautiful Web Interface**: Modern, responsive UI with real-time search
- **Recipe Details**: Complete cooking instructions, ingredients, and metadata
- **Similarity Scoring**: Shows how well each recipe matches your ingredients

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- OpenAI API Key (for LLM responses)

### Installation

1. **Clone or download this project**
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your OpenAI API Key:**
   - Create a `.env` file in the project root
   - Add your OpenAI API key:
     ```
     OPENAI_API_KEY=your_openai_api_key_here
     ```

4. **Run the application:**
   ```bash
   python main.py
   ```

5. **Open your browser and go to:**
   ```
   http://localhost:8000
   ```

## 🏗️ Architecture

### Components

- **`main.py`**: FastAPI application with REST endpoints
- **`rag_pipeline.py`**: RAG system combining vector search and LLM generation
- **`vector_store.py`**: ChromaDB vector database for recipe embeddings
- **`recipes_data.py`**: Sample recipe dataset
- **`config.py`**: Application configuration
- **`templates/index.html`**: Web interface

### Tech Stack

- **Backend**: FastAPI, Python
- **Vector Database**: ChromaDB
- **Embeddings**: Sentence Transformers (all-MiniLM-L6-v2)
- **LLM**: OpenAI GPT-3.5-turbo
- **Frontend**: HTML, CSS, JavaScript
- **Framework**: LangChain

## 🔧 How It Works

1. **Recipe Indexing**: Recipes are converted to embeddings and stored in ChromaDB
2. **User Query**: User enters ingredients they have available
3. **Vector Search**: System finds similar recipes using semantic search
4. **LLM Generation**: AI generates a helpful response with recipe recommendations
5. **Results Display**: User sees AI response and detailed recipe cards

## 📝 API Endpoints

- `GET /`: Web interface
- `POST /api/search`: Search recipes by ingredients
- `GET /api/recipes`: Get all available recipes
- `GET /api/recipe/{recipe_id}`: Get specific recipe details
- `GET /health`: Health check

## 🎯 Example Usage

### Web Interface
1. Go to `http://localhost:8000`
2. Enter ingredients like "chicken, rice, vegetables"
3. Click "Find Recipes"
4. Get AI-powered recommendations with detailed recipes

### API Usage
```bash
curl -X POST "http://localhost:8000/api/search" \
     -H "Content-Type: application/json" \
     -d '{"ingredients": "chicken, rice, vegetables", "max_recipes": 3}'
```

## 🛠️ Customization

### Adding More Recipes
Edit `recipes_data.py` to add your own recipes. The system will automatically index them.

### Modifying the LLM
Change the model in `rag_pipeline.py`:
```python
self.llm = ChatOpenAI(
    model="gpt-4",  # or any other OpenAI model
    api_key=OPENAI_API_KEY,
    temperature=0.7
)
```

### Styling
Modify the CSS in `templates/index.html` to customize the appearance.

## 🔍 Sample Recipes Included

The app comes with 10 sample recipes covering various cuisines:
- Italian (Spaghetti Carbonara, Caprese Salad, Pasta Primavera)
- Asian (Chicken Stir Fry, Salmon Teriyaki)
- American (Chocolate Chip Cookies, Beef Tacos)
- Healthy (Vegetarian Buddha Bowl, Avocado Toast)
- Indian (Chicken Curry)

## 🚨 Troubleshooting

### Common Issues

1. **OpenAI API Key Error**: Make sure you've set the `OPENAI_API_KEY` in your `.env` file
2. **ChromaDB Issues**: Delete the `chroma_db` folder and restart the app to reinitialize
3. **Port Already in Use**: Change the port in `main.py` if 8000 is occupied

### Dependencies Issues
If you encounter dependency conflicts:
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

## 📈 Future Enhancements

- [ ] User authentication and saved recipes
- [ ] Recipe rating and reviews
- [ ] Dietary restrictions filtering
- [ ] Shopping list generation
- [ ] Recipe scaling (servings adjustment)
- [ ] Image generation for recipes
- [ ] Mobile app version

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests to improve this application!

## 📄 License

This project is open source and available under the MIT License.

---

**Happy Cooking! 🍳✨**
