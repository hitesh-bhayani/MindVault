import os
import requests
from fasthtml.common import *
from fastlite import database

# =========================
# Database
# =========================
db_path = "mindvault_storage.db"
db = database(db_path)

nodes = db.t.nodes
if not nodes.exists():
    nodes.create(id=int, title=str, url=str, tag=str, pk='id')

# =========================
# App
# =========================
app, rt = fast_app(
    pwa=False,
    live=False,
    default_hdrs=False,
    hdrs=(
        Meta(charset="UTF-8"),
        Meta(name="viewport", content="width=device-width, initial-scale=1.0"),
        Script(src="https://cdn.tailwindcss.com"),
        Style("""
            :root {
                --bg: #020617;
                --surface: rgba(15,23,42,0.7);
                --border: rgba(148,163,184,0.1);
                --text: #f8fafc;
                --muted: #94a3b8;
                --primary: #6366f1;
            }

            html {
                scroll-behavior: smooth;
            }

            html, body {
                min-height: 100vh;
                margin: 0;
                padding: 0;
                color: var(--text);
                background:
                    radial-gradient(circle at top left, rgba(99,102,241,.15), transparent 40%),
                    radial-gradient(circle at bottom right, rgba(59,130,246,.12), transparent 40%),
                    var(--bg);
                font-feature-settings: "cv02","cv03","cv04","cv11";
                -webkit-font-smoothing: antialiased;
                text-rendering: optimizeLegibility;
            }

            input::placeholder {
                color: #64748b;
            }
        """)
    )
)

# =========================
# AI Tagging
# =========================
def fetch_ai_auto_tag(title: str, url: str) -> str:
    try:
        ollama_url = "http://localhost:11434/api/generate"

        prompt = (
            f"Analyze this bookmark. Title: '{title}', URL: '{url}'. "
            "Output EXACTLY ONE single-word category tag "
            "(e.g., AI, Dev, Design, Finance, Security, Social)."
        )

        payload = {
            "model": "qwen2.5-coder:14b",
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(
            ollama_url,
            json=payload,
            timeout=15
        )

        if response.status_code == 200:
            return (
                response.json()
                .get("response", "General")
                .strip()
                .replace(".", "")
                .capitalize()
            )

    except Exception:
        pass

    return "General"


@rt("/")
def get():
    current_nodes = nodes()

    return (
        Title("MindVault Pro"),
        Body(
            Div(

                # Header
                Div(
                    Div(
                        H1(
                            "MindVault",
                            cls="""
                            text-5xl
                            font-black
                            tracking-tight
                            bg-gradient-to-r
                            from-indigo-400
                            via-purple-400
                            to-blue-400
                            text-transparent
                            bg-clip-text
                            """
                        ),
                        P(
                            "Autonomous Neural Knowledge Vault",
                            cls="text-slate-400 mt-3 text-sm tracking-widest uppercase"
                        ),
                        cls="flex-1"
                    ),

                    Div(
                        Span(
                            f"{len(current_nodes)} Nodes",
                            cls="""
                            px-4 py-2
                            rounded-full
                            bg-slate-900/70
                            border border-white/10
                            text-indigo-300
                            text-sm
                            """
                        )
                    ),

                    cls="""
                    flex items-center justify-between
                    mb-12
                    bg-slate-900/50
                    backdrop-blur-xl
                    border border-white/5
                    rounded-3xl
                    p-8
                    shadow-2xl
                    shadow-black/40
                    """
                ),

                # Main Layout
                Div(

                    # LEFT PANEL
                    Div(
                        Div(
                            H2(
                                "Capture Knowledge",
                                cls="text-2xl font-bold mb-2"
                            ),

                            P(
                                "Store and categorize resources instantly.",
                                cls="text-slate-400 text-sm mb-6"
                            ),

                            Form(

                                Label(
                                    "Resource Title",
                                    cls="block text-xs uppercase tracking-wider text-slate-300 mb-2"
                                ),

                                Input(
                                    name="title",
                                    required=True,
                                    placeholder="LangGraph State Workflows",
                                    cls="""
                                    w-full
                                    bg-slate-950/70
                                    border border-slate-800
                                    rounded-2xl
                                    p-4
                                    text-white
                                    mb-5
                                    focus:outline-none
                                    focus:ring-2
                                    focus:ring-indigo-500/40
                                    """
                                ),

                                Label(
                                    "Destination URL",
                                    cls="block text-xs uppercase tracking-wider text-slate-300 mb-2"
                                ),

                                Input(
                                    name="url",
                                    required=True,
                                    placeholder="https://...",
                                    cls="""
                                    w-full
                                    bg-slate-950/70
                                    border border-slate-800
                                    rounded-2xl
                                    p-4
                                    text-white
                                    mb-6
                                    focus:outline-none
                                    focus:ring-2
                                    focus:ring-indigo-500/40
                                    """
                                ),

                                Button(
                                    "Analyze & Inject Node",
                                    cls="""
                                    w-full
                                    bg-gradient-to-r
                                    from-indigo-500
                                    to-blue-500
                                    text-white
                                    font-semibold
                                    p-4
                                    rounded-2xl
                                    shadow-xl
                                    shadow-indigo-500/20
                                    hover:scale-[1.02]
                                    transition-all
                                    """
                                ),

                                action="/add",
                                method="post"
                            )
                        ),
                        cls="""
                        bg-slate-900/60
                        backdrop-blur-xl
                        border border-white/5
                        rounded-3xl
                        p-8
                        sticky top-8
                        shadow-2xl shadow-black/40
                        """
                    ),

                    # RIGHT PANEL
                    Div(

                        H2(
                            "Knowledge Fabric",
                            cls="text-2xl font-bold mb-2"
                        ),

                        P(
                            "Your local AI-powered knowledge graph.",
                            cls="text-slate-400 text-sm mb-6"
                        ),

                        Input(
                            placeholder="Search nodes...",
                            cls="""
                            w-full
                            bg-slate-900/70
                            border border-slate-800
                            rounded-2xl
                            p-4
                            mb-8
                            """
                        ),

                        Div(

                            *([
                                Div(

                                    Div(
                                        cls="""
                                        absolute
                                        top-0
                                        left-0
                                        h-full
                                        w-1
                                        bg-gradient-to-b
                                        from-indigo-500
                                        to-blue-500
                                        """
                                    ),

                                    Div(
                                        Div(
                                            H3(
                                                node["title"],
                                                cls="font-bold text-lg text-white"
                                            ),

                                            A(
                                                node["url"],
                                                href=node["url"],
                                                target="_blank",
                                                cls="text-indigo-400 text-sm truncate block mt-1"
                                            ),
                                            cls="flex-1 min-w-0"
                                        ),

                                        Span(
                                            node["tag"],
                                            cls="""
                                            px-3 py-1.5
                                            rounded-full
                                            text-xs
                                            font-semibold
                                            uppercase
                                            bg-gradient-to-r
                                            from-indigo-500/20
                                            to-blue-500/20
                                            border border-indigo-400/20
                                            """
                                        ),

                                        cls="flex justify-between gap-4"
                                    ),

                                    cls="""
                                    relative
                                    overflow-hidden
                                    bg-slate-900/60
                                    backdrop-blur-xl
                                    border border-white/5
                                    rounded-2xl
                                    p-5
                                    hover:-translate-y-1
                                    hover:border-indigo-500/30
                                    hover:shadow-2xl
                                    hover:shadow-indigo-500/10
                                    transition-all
                                    duration-300
                                    """
                                )
                                for node in current_nodes
                            ] if current_nodes else [
                                Div(
                                    Div("🧠", cls="text-6xl mb-4"),
                                    H3(
                                        "Your vault is empty",
                                        cls="text-xl font-bold"
                                    ),
                                    P(
                                        "Start building your knowledge graph.",
                                        cls="text-slate-400 mt-2"
                                    ),
                                    cls="""
                                    text-center
                                    py-24
                                    border border-dashed
                                    border-slate-800
                                    rounded-3xl
                                    """
                                )
                            ])
                        )
                    ,
                    cls="lg:col-span-2"
                    ),

                    cls="grid grid-cols-1 lg:grid-cols-3 gap-8"
                ),

                cls="max-w-7xl mx-auto px-6 py-12"
            ),
            cls="min-h-screen text-slate-100 antialiased"
        )
    )


@rt("/add")
def post(title: str, url: str):
    if title and url:
        tag = fetch_ai_auto_tag(title, url)
        nodes.insert(
            title=title,
            url=url,
            tag=tag
        )

    return RedirectResponse("/", status_code=303)


serve()
