import os
import requests
from fasthtml.common import *
from fastlite import database  # ◄── Add this explicit import here!


# 1. Initialize local SQLite Database file storage layer
db_path = "mindvault_storage.db"
db = database(db_path)
nodes = db.t.nodes
if not nodes.exists():
    nodes.create(id=int, title=str, url=str, tag=str, pk='id')

# 2. Setup the FastHTML Application and layout hooks
app, rt = fast_app(
    hdrs=(Script(src="https://tailwindcss.com"),),
    live=False
)

def fetch_ai_auto_tag(title: str, url: str) -> str:
    """Queries your local Qwen model to automatically categorize your bookmark."""
    try:
        ollama_url = "http://localhost:11434/api/generate"
        prompt = (
            f"Analyze this bookmark. Title: '{title}', URL: '{url}'. "
            "Output EXACTLY ONE single-word category tag (e.g., AI, Dev, Design, Finance, Security). "
            "Do not include punctuation, spaces, intro, or explanations. Just print the single word."
        )
        payload = {
            "model": "qwen2.5-coder:14b",
            "prompt": prompt,
            "stream": False
        }
        response = requests.post(ollama_url, json=payload, timeout=4)
        if response.status_code == 200:
            cleaned_tag = response.json().get("response", "General").strip().replace(".", "")
            return cleaned_tag
    except Exception:
        pass
    return "General" # Fallback if your local model is currently asleep

@rt("/")
def get():
    # Dynamically pull current node history from the physical SQLite DB file
    current_nodes = nodes()
    
    return Title("MindVault // AI Knowledge Graph Engine"), Body(
        Div(
            # Top Header Layout
            Div(
                H1("🧠 MindVault Pro", cls="text-3xl font-extrabold text-indigo-400 tracking-tight"),
                P("Autonomous AI-Categorized Persistent Knowledge Engine", cls="text-slate-400 text-sm mt-1"),
                cls="border-b border-slate-800 pb-6 mb-8"
            ),
            
            Div(
                # Column 1: Link Ingress Form Component
                Div(
                    H2("Capture Knowledge Node", cls="text-lg font-bold text-slate-200 mb-4"),
                    Form(
                        Input(placeholder="Resource Node Title", name="title", required=True, cls="w-full bg-slate-800 border border-slate-700 rounded-lg p-3 text-white mb-3 placeholder-slate-500 focus:outline-none focus:border-indigo-500"),
                        Input(placeholder="Destination URL (https://...)", name="url", required=True, cls="w-full bg-slate-800 border border-slate-700 rounded-lg p-3 text-white mb-4 placeholder-slate-500 focus:outline-none focus:border-indigo-500"),
                        Button("Inject Into AI Graph", cls="w-full bg-indigo-600 hover:bg-indigo-500 text-white font-medium p-3 rounded-lg transition-all duration-200 shadow-lg shadow-indigo-600/20"),
                        action="/add", method="post"
                    ),
                    cls="bg-slate-900 border border-slate-800 rounded-xl p-6 h-fit"
                ),
                
                # Column 2: Live Active DB Node Render Grid
                Div(
                    H2("Active Local Knowledge Nodes", cls="text-lg font-bold text-slate-200 mb-4", id="vault-title"),
                                        # Upgraded dictionary-safe component iteration array
                    Div(
                        *[Div(
                            Div(
                                H3(node['title'], cls="font-semibold text-white text-base"),
                                A(node['url'], href=node['url'], target="_blank", cls="text-indigo-400 text-xs hover:underline block mt-1 tracking-wide truncate"),
                                cls="flex-1 min-w-0"
                            ),
                            Span(node['tag'], cls="bg-indigo-950/40 border border-indigo-800/60 text-indigo-300 text-xs font-mono px-3 py-1 rounded-full ml-4 shrink-0"),
                            cls="flex items-center justify-between p-4 bg-slate-900/50 border border-slate-800/80 rounded-xl hover:border-slate-700/50 transition-all duration-200 mb-3"
                        ) for node in current_nodes],
                        id="node-list"
                    ),
                    cls="lg:col-span-2"
                ),
                cls="grid grid-cols-1 lg:grid-cols-3 gap-8"
            ),
            cls="max-w-6xl mx-auto px-4 py-12"
        ),
        cls="bg-slate-950 min-h-screen text-slate-100 font-sans"
    )

@rt("/add")
def post(title: str, url: str):
    if title and url:
        # Step A: Query Qwen-14B completely offline to dynamically assign a single-word category
        assigned_tag = fetch_ai_auto_tag(title, url)
        
        # Step B: Inject record parameters directly into the permanent SQLite table
        nodes.insert(title=title, url=url, tag=assigned_tag)
        
    return RedirectResponse("/", status_code=303)
