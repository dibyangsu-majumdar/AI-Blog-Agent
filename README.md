# AI Blog Agent: LangGraph Edition

A powerful, agentic AI blog generation pipeline built with **LangGraph**, **Groq**, **Tavily**, and **Hugging Face**.

## 🚀 Features
- **Intelligent Planning**: Strategic blog blueprinting.
- **AI-Powered Research**: Real-time web search via Tavily AI.
- **Multi-Agent Writing**: Specialized workers for distinct blog sections.
- **Visual Asset Creation**: Automatic image generation for every section.
- **Dynamic Word Count**: User-defined blog length.
- **Premium UI**: Orchestration visibility via Streamlit.

## 🛠️ Technology Stack
- **Orchestration**: LangGraph
- **LLM**: Groq (Llama 3.3 70B)
- **Search**: Tavily AI
- **Images**: Hugging Face (Stable Diffusion XL)
- **Frontend**: Streamlit

## 📦 Installation

1. **Clone the repository**:
   ```bash
   git clone <your-repository-url>
   cd <repository-name>
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up Environment Variables**:
   Create a `.env` file in the root directory and add your API keys:
   ```env
   HF_API_KEY=your_huggingface_key
   TAVILY_API_KEY=your_tavily_key
   GROQ_API_KEY=your_groq_key
   ```

4. **Run the application**:
   ```bash
   python -m streamlit run app.py
   ```

## 📂 Project Structure
- `app.py`: Streamlit frontend and graph execution.
- `blog_graph.py`: LangGraph state machine and node definitions.
- `planner.py`: Strategic planning logic.
- `router.py`: Intelligent research routing.
- `researcher.py`: Tavily search integration.
- `workers.py`: Section-specific writing logic.
- `reducer.py`: Content synthesis and cleaning.
- `hf_client.py`: Image generation client.
- `image_generator.py`: Image tag processing and embedding.

## 📄 License
MIT License
