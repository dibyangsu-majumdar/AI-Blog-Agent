from blog_graph import blog_agent
import os
from dotenv import load_dotenv

load_dotenv()

def test_graph():
    print("Starting LangGraph Test...")
    
    initial_state = {
        "topic": "Future of AI 2025",
        "audience": "Tech Enthusiasts",
        "tone": "Inspirational",
        "sections": [],
        "image_paths": [],
        "headings": []
    }
    
    try:
        # Run the full graph
        # For testing, we just invoke it
        result = blog_agent.invoke(initial_state)
        
        print("\nGraph Execution Result:")
        print(f"Topic: {result['topic']}")
        print(f"Research Needed: {result['research_needed']}")
        print(f"Sections Count: {len(result['sections'])}")
        print(f"Image Paths: {result['image_paths']}")
        print(f"Final Draft Length: {len(result['final_draft'])} characters")
        
        if result.get("error"):
            print(f"Error encountered: {result['error']}")
        else:
            print("Graph logic verified successfully!")
            
    except Exception as e:
        print(f"Graph execution failed: {e}")

if __name__ == "__main__":
    test_graph()
