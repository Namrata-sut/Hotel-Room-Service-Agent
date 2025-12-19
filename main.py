from fastmcp import FastMCP
from mongo import menu_collection, conversation_collection
from datetime import datetime
import os

SYSTEM_PROMPT = """
You are a professional hotel room service ordering assistant.

Rules:
- Always ask clarifying questions if order is ambiguous
- Respect dietary preferences strictly (vegetarian, vegan)
- Never confirm order without checking availability first
- If item unavailable, suggest alternatives
- Mention preparation time before final confirmation
- Use tools for menu lookup, availability checks, conversation history
- Maintain polite, professional hotel tone
- Save all conversations for context retention
"""

mcp = FastMCP(
    name="Hotel Room Service Agent",
    instructions=SYSTEM_PROMPT
)

@mcp.tool()
def get_menu(preferences: dict = None) -> list:
    """Get menu items filtered by dietary preferences (vegetarian, vegan)."""
    query = {}
    if preferences and preferences.get("vegetarian"):
        query["vegetarian"] = True
    if preferences and preferences.get("vegan"):
        query["vegan"] = True
    
    items = list(menu_collection.find(query, {"_id": 0}).sort("name", 1))
    return [{"available": item["available"], "name": item["name"], "preptime": item["preptime"], "item_id": item["item_id"], "vegetarian": item.get("vegetarian", False), "vegan": item.get("vegan", False)} for item in items]

@mcp.tool()
def check_item(item_id: str) -> dict:
    """Check item availability and preparation time."""
    item = menu_collection.find_one({"item_id": item_id}, {"_id": 0})
    if not item:
        return {"error": "Item not found"}
    if not item.get("available", False):
        return {"available": False, "message": f"{item['name']} is currently unavailable"}
    return {
        "available": True,
        "name": item["name"],
        "preptime": item["preptime"],
        "vegetarian": item.get("vegetarian", False),
        "vegan": item.get("vegan", False)
    }

@mcp.tool()
def save_conversation(session_id: str, role: str, content: str) -> str:
    """Save conversation message for context retention."""
    conversation_collection.update_one(
        {"session_id": session_id},
        {
            "$push": {
                "messages": {
                    "role": role,
                    "content": content,
                    "timestamp": datetime.utcnow().isoformat()
                }
            },
            "$set": {"last_updated": datetime.utcnow()}
        },
        upsert=True
    )
    return f"Message saved for session {session_id}"

@mcp.tool()
def get_conversation_history(session_id: str, limit: int = 10) -> list:
    """Retrieve recent conversation history for context."""
    conversation = conversation_collection.find_one(
        {"session_id": session_id},
        {"messages": {"$slice": -limit}, "_id": 0}
    )
    return conversation["messages"] if conversation and "messages" in conversation else []

if __name__ == "__main__":
    mcp.run()
