import os
from fasthtml.common import *

app, rt = fast_app(
    hdrs=(Script(src="https://tailwindcss.com"),),
    live=False
)

vault_db = [
    {"id": 1, "title": "Local Multi-Agent Frameworks", "url": "https://crewai.com", "tag": "AI"},
    {"id": 2, "title": "FastHTML Official Documentation", "url": "https://answer.ai", "tag": "Python"},
    {"id": 3, "title": "DeepSeek-R1 Local Deployment", "url": "https://ollama.com", "tag": "LLM"}
]

@rt("/")
def get():
    return Title("MindVault // Personal Knowledge Graph Engine"), Body(
        Div(
            Div(
                H1("🧠 MindVault", cls="text-3xl font-extrabold text-indigo-400 tracking-tight"),
                P("Autonomous Personal Knowledge Graph Engine", cls="text-slate-400 text-sm mt-1"),
                cls="border-b border-slate-800 pb-6 mb-8"
            ),
            Div(
                Div(
                    H2("Capture Knowledge Node", cls="text-lg font-bold text-slate-200 mb-4"),
                    Form(
                        Input(placeholder="Resource Node Title", name="title", cls="w-full bg-slate-800 border border-slate-700 rounded-lg p-3 text-white mb-3 placeholder-slate-500 focus:outline-none focus:border-indigo-500"),
                        Input(placeholder="Destination URL (https://...)", name="url", cls="w-full bg-slate-800 border border-slate-700 rounded-lg p-3 text-white mb-3 placeholder-slate-500 focus:outline-none focus:border-indigo-500"),
                        Input(placeholder="Category Tag (e.g., Vector-DB)", name="tag", cls="w-full bg-slate-800 border border-slate-700 rounded-lg p-3 text-white mb-4 placeholder-slate-500 focus:outline-none focus:border-indigo-500"),
                        Button("Inject Into Graph Node", cls="w-full bg-indigo-600 hover:bg-indigo-500 text-white font-medium p-3 rounded-lg transition-all duration-200 shadow-lg shadow-indigo-600/20"),
                        action="/add", method="post"
                    ),
                    cls="bg-slate-900 border border-slate-800 rounded-xl p-6"
                ),
                Div(
                    H2("Active Knowledge Nodes", cls="text-lg font-bold text-slate-200 mb-4", id="vault-title"),
                    Div(
                        *[Div(
                            Div(
                                H3(node["title"], cls="font-semibold text-white text-base"),
                                A(node["url"], href=node["url"], target="_blank", cls="text-indigo-400 text-xs hover:underline block mt-1 tracking-wide truncate"),
                                cls="flex-1 min-w-0"
                            ),
                            Span(node["tag"], cls="bg-slate-800 border border-slate-700 text-slate-300 text-xs font-mono px-3 py-1 rounded-full ml-4 shrink-0"),
                            cls="flex items-center justify-between p-4 bg-slate-900/50 border border-slate-800/80 rounded-xl hover:border-slate-700/50 transition-all duration-200 mb-3"
                        ) for node in vault_db],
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
def post(title:str, url:str, tag:str):
    if title and url:
        vault_db.append({"id": len(vault_db)+1, "title": title, "url": url, "tag": tag or "General"})
    return RedirectResponse("/", status_code=303)
