import json
R = "src/semigraph/"


def s(path, a, b=None):
    d = {"path": path, "line": a}
    if b:
        d["end_line"] = b
    return d


W, H = 120, 60


def n(id, type, label, sub, x, y, srcs, tag=None, size=None):
    d = {"id": id, "type": type, "label": label, "sublabel": sub, "pos": [x, y], "size": size or [W, H], "sources": srcs}
    if tag:
        d["tag"] = tag
    return d


comps = [
    n("visitor", "external", "Visitor", "public internet", 30, 500, [s("web/src/routes.tsx", 12, 18), s("web/src/lib/turnstile.ts", 10)]),
    n("web", "frontend", "React web app", "Ask, Company, Workspace", 30, 370,
      [s("web/src/routes.tsx", 12, 18), s("web/src/lib/sse.ts", 13), s("web/src/lib/turnstile.ts", 1, 30)]),
    n("turnstile", "external", "Turnstile", "Cloudflare bot check", 30, 40, [s(R + "serve/guard.py", 266, 301)]),
    n("guards", "security", "Ask guards", "Turnstile, windows", 235, 40,
      [s(R + "serve/routes.py", 355, 371), s(R + "serve/guard.py", 43, 80), s(R + "serve/guard.py", 266, 301)]),
    n("cache", "backend", "Answer cache", "replay + 55 examples", 440, 40,
      [s(R + "serve/store.py", 229, 248), s(R + "serve/main.py", 218, 240)], tag="seeded at boot"),
    n("state", "security", "Paid-ask state", "kill, caps, leases", 440, 150,
      [s(R + "serve/routes.py", 497, 522), s(R + "serve/state/backend.py", 83, 85), s(R + "serve/state/maintenance.py", 1, 8)]),
    n("api", "backend", "FastAPI app", "routes + SSE stream", 235, 200,
      [s(R + "serve/main.py", 457, 475), s(R + "serve/routes.py", 324, 375), s(R + "serve/stream_runtime.py", 271, 283)],
      size=[W, 400]),
    n("agent", "backend", "Deep agent", "plan, tools loop", 440, 260,
      [s(R + "agent/graph.py", 233, 244), s(R + "agent/tools.py", 42, 44), s(R + "agent/merge.py", 173, 181)],
      tag="AGENT_ENABLED"),
    n("stream", "backend", "Answer stream", "embed, retrieve, write", 440, 370,
      [s(R + "retrieval/answerer_async.py", 490, 500), s(R + "retrieval/answerer.py", 134, 144),
       s(R + "retrieval/answerer_async.py", 451, 483)], tag="rules=system msg", size=[W, 180]),
    n("embedder", "backend", "Embedder", "Qwen3, asks+uploads", 645, 370,
      [s(R + "embeddings_onnx.py", 107, 170), s("fly.toml", 27, 28), s(R + "uploads/embed_queue.py", 394)]),
    n("kwindex", "backend", "Keyword index", "bm25s, built at boot", 645, 480,
      [s(R + "retrieval/keyword.py", 169, 190), s(R + "serve/main.py", 200, 214)], tag="dec 010"),
    n("openai", "external", "GPT-6 Luna", "draft + planner", 645, 590, [s("fly.toml", 34, 35), s(R + "config.py", 313)]),
    n("anthropic", "external", "Claude Sonnet 5", "escalation writer", 645, 700,
      [s("fly.toml", 34, 35), s(R + "retrieval/answerer_async.py", 476, 483)]),
    n("retrieval", "backend", "Retrieval", "anchors, graph legs", 850, 370, [s(R + "retrieval/retriever.py", 932, 960)]),
    n("fusion", "backend", "Fused legs + RRF", "mention filer period", 850, 480,
      [s(R + "retrieval/fusion.py", 28, 47), s(R + "retrieval/fusion.py", 145, 157), s(R + "retrieval/retriever.py", 904, 929)],
      tag="dec 010, 011"),
    n("rerank", "backend", "MiniLM rerank", "192 tok, 25, 1.8 s", 850, 590,
      [s(R + "retrieval/fusion.py", 21, 24), s(R + "retrieval/retriever.py", 855, 895), s(R + "retrieval/rerank.py", 97, 106)],
      tag="dec 012"),
    n("verify", "security", "Answer checks", "verify.py", 440, 610,
      [s(R + "retrieval/verify.py", 506, 541), s(R + "retrieval/answerer_async.py", 451, 483)]),
    n("uploads", "backend", "Upload workspaces", "gate, sandbox parse", 235, 700,
      [s(R + "serve/workspace_routes.py", 442, 474), s(R + "uploads/parse.py", 1, 11), s(R + "uploads/jobs.py", 620, 624)],
      tag="dec 009"),
    n("embedq", "messagebus", "Embed queue", "embed_charged_day", 235, 810,
      [s(R + "uploads/embed_queue.py", 113, 127), s(R + "uploads/embed_queue.py", 251, 262), s(R + "uploads/repo.py", 538, 540)],
      tag="dec 009"),
    n("wsindex", "backend", "Workspace index", "bm25s per workspace", 30, 700,
      [s(R + "uploads/keyword_index.py", 1, 13), s(R + "retrieval/workspace.py", 200, 238)], tag="dec 010"),
    n("neo4j", "database", "Neo4j graph", "filings, XBRL, risk", 1040, 40,
      [s(R + "artifacts/schema.cypher", 1, 25), s(R + "artifacts/schema.cypher", 59, 65), s("deploy/neo4j/fly.toml", 1, 8)],
      size=[W, 830]),
    n("ingest", "backend", "Offline ingestion", "EDGAR, XBRL, Fed Reg", 1040, 920,
      [s(R + "cli.py", 45, 88), s(R + "ingestion/__init__.py", 1, 13), s(R + "graph/loaders.py", 1, 20)], tag="not served"),
]


def c(id, a, b, label=None, variant=None, **kw):
    d = {"id": id, "from": a, "to": b}
    if label:
        d["label"] = label
    if variant:
        d["variant"] = variant
    d.update(kw)
    return d


conns = [
    c("visitor-web", "visitor", "web", "HTTPS"),
    c("web-api", "web", "api", "ask (SSE)", "emphasis"),
    c("api-web", "api", "web", "SSE answer", "emphasis"),
    c("api-guards", "api", "guards", "each ask", "security"),
    c("guards-turnstile", "guards", "turnstile", "verify", "security"),
    c("api-cache", "api", "cache", "cache read"),
    c("cache-neo4j", "cache", "neo4j", "SvcAnswer"),
    c("api-state", "api", "state", "kill, lease", "security"),
    c("state-neo4j", "state", "neo4j", "ledger rows"),
    c("api-agent", "api", "agent", "agent ask", "dashed"),
    c("api-stream", "api", "stream", "hybrid ask", "emphasis"),
    c("stream-api", "stream", "api", "SSE events"),
    c("agent-stream", "agent", "stream", "writer ctx"),
    c("agent-retrieval", "agent", "retrieval", "prefetch"),
    c("agent-neo4j", "agent", "neo4j", "tool Cypher"),
    c("agent-openai", "agent", "openai", "planner", "dashed"),
    c("stream-embedder", "stream", "embedder", "embed once"),
    c("stream-retrieval", "stream", "retrieval", "query vec"),
    c("retrieval-stream", "retrieval", "stream", "excerpts + graph context"),
    c("stream-openai", "stream", "openai", "draft", "emphasis"),
    c("stream-verify", "stream", "verify", "draft text"),
    c("stream-anthropic", "stream", "anthropic", "escalate on reject", "dashed"),
    c("retrieval-fusion", "retrieval", "fusion", "fused legs"),
    c("kwindex-fusion", "kwindex", "fusion", "bm25s legs"),
    c("fusion-rerank", "fusion", "rerank", "<=25 pairs"),
    c("retrieval-neo4j", "retrieval", "neo4j", "Cypher + ANN"),
    c("api-uploads", "api", "uploads", "upload ask"),
    c("uploads-stream", "uploads", "stream", "doc ask"),
    c("uploads-embedq", "uploads", "embedq", "embed job"),
    c("neo4j-wsindex", "neo4j", "wsindex", "built on demand"),
    c("wsindex-uploads", "wsindex", "uploads", "keyword legs"),
    c("uploads-neo4j", "uploads", "neo4j", "versions, chunk text"),
    c("embedq-embedder", "embedq", "embedder", "passage vectors"),
    c("web-turnstile", "web", "turnstile", "widget"),
    c("embedq-neo4j", "embedq", "neo4j", "chunk vectors only"),
    c("ingest-neo4j", "ingest", "neo4j", "offline load", "dashed"),
]

cards = [
    {"dot": "cyan", "title": "Search decisions (M2)", "items": [
        "Decision 010: bm25s keyword legs in process, hybrid RRF fused into the existing 8 excerpt slots, one embedding per query",
        "Decision 011: every leg keeps only current passages (is_current, a pre-filter before top-k and RRF)",
        "Decision 012: MiniLM cross-encoder at 192 tokens, 25 candidates, 1.8 s per-request guard, 1 thread; live as release v30 after R24 passed",
        "Decision 009: uploads accept SEC-size files; whole text is keyword-searchable at once, embedding is queued by section",
        "Decision 006: the M2 deferral that shaped the build order"]},
    {"dot": "emerald", "title": "Deep agent (M3)", "items": [
        "AGENT_ENABLED is true in production (release v31, owner waiver OD8)",
        "Planner calls GPT-6 Luna for tool calls only: 4 tool calls, 3 model calls, 25 s budget, then the plain retrieval answers",
        "Context parity: agent_writer_context renders the same context as the fixed path unless it passes the size allowance",
        "Answer rules go to the writer as a system message on SEC and agent asks (workspace asks keep the template as one user message); the Claude Sonnet 5 escalation honours them"]},
    {"dot": "rose", "title": "Trust boundaries", "items": [
        "Public internet: the browser. Turnstile is a separate Cloudflare service; every paid ask passes the guards first, and a cache hit is served after the free window without Turnstile",
        "The app: FastAPI on Fly, one machine; paid caps, leases and the kill switch gate every LLM call",
        "External LLM providers: the question, rules and retrieved context leave the app, plus uploaded document excerpts (workspace asks) and tool results (planner)",
        "Database: Neo4j in its own Fly app, reachable only over the private network; Svc and User labels hold service and upload state"]},
    {"dot": "slate", "title": "Not drawn", "items": [
        "Freshness monitor, dossier routes, tracing and the legacy page are omitted from this answer-path view",
        "Offline ingestion is one collapsed node; test, eval and benchmark tooling is left out"]},
]

doc = {
    "schema_version": 1, "diagram_type": "architecture",
    "meta": {"title": "SemiGraph answer path: search and deep agent",
             "output": "docs/architecture/m2-m3-offline/semigraph-m2-m3-offline.html", "quality_profile": "showcase",
             "repository": {"url": "https://github.com/amit-badave-04/ai-semiconductor-risk-intelligence-graphrag.git",
                            "provider": "github", "revision": "98e50d9d7847d41ab7cafee488bb1dfd3ec3c3b5"}},
    "components": comps,
    "boundaries": [
        {"kind": "region", "label": "Public internet", "wraps": ["visitor", "web"]},
        {"kind": "region", "label": "External LLM providers", "wraps": ["openai", "anthropic"]},
        {"kind": "region", "label": "Neo4j app (Fly, private network)", "wraps": ["neo4j"]},
    ],
    "connections": conns, "cards": cards}
json.dump(doc, open("docs/architecture/m2-m3-offline/candidate.json", "w"), indent=1)
