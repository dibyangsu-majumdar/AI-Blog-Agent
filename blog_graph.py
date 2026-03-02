import operator
from typing import Annotated, List, TypedDict, Union

from langgraph.graph import StateGraph, END
from planner import create_plan
from router import needs_research
from researcher import get_research
from workers import write_section
from reducer import combine_sections
from image_generator import process_images

# ─── State Definition ────────────────────────────────────────────────────────

class BlogState(TypedDict):
    topic: str
    audience: str
    tone: str
    word_count: int
    plan: str
    headings: List[str]
    research_needed: bool
    research_data: str
    sections: Annotated[List[str], operator.add]
    final_draft: str
    image_paths: List[str]
    error: str

# ─── Nodes ────────────────────────────────────────────────────────────────────

def planning_node(state: BlogState):
    print("--- PLANNING ---")
    plan = create_plan(state["topic"], state["audience"], state["tone"])
    if plan.startswith("Error"):
        return {"error": plan}
    
    # Extract headings (assuming they are formatted in the plan)
    # For simplicity, we'll keep the fixed headings but could parse them from the plan in a real scenario
    headings = ["Introduction", "Main Concepts", "Benefits", "Challenges", "Conclusion"]
    
    return {"plan": plan, "headings": headings}

def research_router_node(state: BlogState):
    print("--- ROUTING ---")
    is_needed = needs_research(state["topic"])
    return {"research_needed": is_needed}

def research_node(state: BlogState):
    print("--- RESEARCHING ---")
    if not state.get("research_needed"):
        return {"research_data": ""}
    
    research = get_research(state["topic"])
    return {"research_data": research}

def writer_node(state: BlogState):
    print("--- WRITING ---")
    # Calculate word count per section
    total_words = state.get("word_count", 1500)
    section_count = len(state["headings"])
    words_per_section = total_words // section_count if section_count > 0 else 300

    new_sections = []
    for heading in state["headings"]:
        content = write_section(
            heading, 
            state["topic"], 
            state["tone"], 
            state.get("research_data", ""),
            words_per_section
        )
        new_sections.append(f"## {heading}\n\n{content}")
    
    return {"sections": new_sections}

def reducer_node(state: BlogState):
    print("--- REDUCING ---")
    full_blog = combine_sections(state["sections"])
    return {"final_draft": full_blog}

def image_gen_node(state: BlogState):
    print("--- IMAGE GENERATION ---")
    final_blog, image_paths = process_images(state["final_draft"])
    return {"final_draft": final_blog, "image_paths": image_paths}

# ─── Conditional Logic ──────────────────────────────────────────────────────

def should_research(state: BlogState):
    if state.get("research_needed"):
        return "research"
    return "write"

# ─── Graph Construction ─────────────────────────────────────────────────────

workflow = StateGraph(BlogState)

# Add Nodes
workflow.add_node("planning", planning_node)
workflow.add_node("router", research_router_node)
workflow.add_node("research", research_node)
workflow.add_node("writer", writer_node)
workflow.add_node("reducer", reducer_node)
workflow.add_node("image_gen", image_gen_node)

# Define Edges
workflow.set_entry_point("planning")
workflow.add_edge("planning", "router")

workflow.add_conditional_edges(
    "router",
    should_research,
    {
        "research": "research",
        "write": "writer"
    }
)

workflow.add_edge("research", "writer")
workflow.add_edge("writer", "reducer")
workflow.add_edge("reducer", "image_gen")
workflow.add_edge("image_gen", END)

# Compile Graph
blog_agent = workflow.compile()
