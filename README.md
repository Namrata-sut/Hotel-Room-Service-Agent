# Hotel Room Service Order Agent 

Python MCP server for a **hotel room service assistant** backed by MongoDB. The agent handles natural language orders, dietary preferences, availability, and conversation history per room.

## Architecture

- **MCP server (`main.py`)**: FastMCP server named *Hotel Room Service Agent* with a hospitality system prompt and four tools.
- **MongoDB (`mongo.py`)**: Connects using `MONGO_URI` and `DB_NAME`, exposes:
  - `menu_collection` – menu items
  - `conversation_collection` – per‑session chats
- **Seeding (`seed_data.py`)**: Populates `menu` with realistic veg/non‑veg items, availability, allergens, and prep times if the collection is empty.

## Tools
All LLM interaction goes through these tools:

- `get_menu(preferences)`
Returns a list of menu items, optionally filtered by vegetarian or vegan preference, with availability and preparation time.​
- `check_item(item_id)`
Checks a specific item in the menu and tells whether it exists, if it is available, and how long it takes to prepare.
- `save_conversation(session_id, role, content)`
Saves one chat message (who said what) for a given room/session so the agent can remember past messages.
- `get_conversation_history(session_id, limit)`
Fetches recent messages for a room/session so the agent can continue the conversation with context.

The system prompt enforces: always clarify ambiguous orders, strictly respect veg/vegan, check availability before confirming, suggest alternatives, mention prep time, and keep a polite hotel tone.

## Setup & Run

1. **Environment**

```env
MONGO_URI=mongodb://localhost:27017
DB_NAME=hotel_room_service
```

2. **Install deps**

```bash
uv add fastmcp pymongo python-dotenv
```

3. **Seed menu**

```bash
uv run python seed_data.py
```

4. **Start MCP server**

```bash
uv run python main.py
```
Connect this server to an MCP‑compatible client (Claude Desktop) over stdio.

## Example Interactions

- “I am vegetarian. Give me menu?” → `get_menu({"vegetarian": true})` → veg dishes with prep times.  
- “Room 101 wants veg soup.” → `check_item("M2")` → confirm availability and 10‑minute prep, then save conversation for session `"101"`.  
- “What did I order earlier in room 101?” → `get_conversation_history("101")` → agent can summarize the previous order.

