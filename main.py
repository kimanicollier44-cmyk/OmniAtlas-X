#!/usr/bin/env python3
"""
🗺️ OmniAtlas-X — the merged knowledge atlas engine.

One file. Pure Python standard library. Offline. Deterministic.
46 infographics, fused into 18 lanes, searchable in O(1) by name.

Data source of truth: MERGED-KNOWLEDGE-BASE.md (2026-12-02 merge).
Nothing here is invented — every entry is transcribed from the source
infographics in supplied order and spelling. The 3 FLAGGED websites
(12ft.io, libgen.is, sci-hub.se) live in FLAGGED_WEBSITES only and are
never part of the main registry.

Usage:
    python main.py lanes            list all 18 lanes
    python main.py lane <name>      print one lane
    python main.py search <term>    search every registry
    python main.py stats            verified counts per lane
    python main.py verify           run CHECKS + print sha256 receipt
"""

import hashlib
import json
import sys

# ─────────────────────────────────────────────────────────────────────
# 🌐 Lane 1 — AI Tools & Websites Master Registry (74 main + 3 flagged)
# ─────────────────────────────────────────────────────────────────────
WEBSITES = [
    ("raphael.ai", "Free unlimited AI image generation, quality rivals Midjourney"),
    ("krea.ai", "Real-time AI image generation, draws as you go"),
    ("magnific.ai", "AI unlimited image upscaling, details auto-filled"),
    ("clipdrop.co", "AI one-click background removal/lighting fix/erasure"),
    ("elevenlabs.io", "AI voice cloning, mimics any voice in 5 seconds"),
    ("suno.com", "Input lyrics to auto-generate full songs"),
    ("runwayml.com", "AI video generation pioneer, free Gen-3 trial"),
    ("klingai.kuaishou.com", "Kuaishou Keling AI, smoothest Chinese video generation"),
    ("d-id.com", "One photo + one audio clip = talking digital human"),
    ("sadtalker.ai", "Turns static photos into talking videos"),
    ("cursor.com", "AI code writing, free quota enough for daily use"),
    ("bolt.new", "Build websites by talking, zero code"),
    ("v0.app", "Vercel AI frontend generator, description becomes page"),
    ("replit.com", "Code in browser + AI assistance + one-click deploy"),
    ("napkin.ai", "Paste text to auto-generate infographics"),
    ("gamma.app", "AI one-click PPT generation, say goodbye to PPT hell"),
    ("notion.com/product/ai", "Notion AI for writing, summarizing, translating"),
    ("uizard.io", "Sketch a drawing, AI generates real webpage"),
    ("perplexity.ai", "AI search engine, answers any question instantly + sources"),
    ("phind.com", "Developer-exclusive AI search, code issues solved on search"),
    ("otter.ai", "Real-time meeting transcription, free 300 minutes monthly"),
    ("opus.pro", "AI short video editing, auto-finds highlight clips"),
    ("poe.com", "One site to use GPT-4o / Claude / Gemini"),
    ("huggingface.co/spaces", "Open-source AI model free playground"),
    ("remove.bg", "One-click AI background removal, 1-second output"),
    ("cleanup.pictures", "AI erases any object from photos"),
    ("deepswap.ai", "AI face swap, 1-minute turnaround"),
    ("musiio.com", "AI music tagging + recommendations"),
    ("jasper.ai/free", "AI writing assistant, free version enough for daily use"),
    ("claude.ai", "Anthropic free AI assistant, top-tier long-text handling"),
    ("alternativeto.net", "Find free app alternatives"),
    ("justwatch.com", "Find where any content is published"),
    ("archive.org", "Access any old web page"),
    ("gutenberg.org", "70,000+ free classic books"),
    ("pdfdrive.com", "Free PDF downloads"),
    ("openculture.com", "Free courses from top universities"),
    ("wolframalpha.com", "Solve any math problem instantly"),
    ("photopea.com", "Free Photoshop in your browser"),
    ("squoosh.app", "Compress any image for free"),
    ("unscreen.com", "Remove video backgrounds"),
    ("carbon.now.sh", "Turn code into art"),
    ("ray.so", "Stylish code screenshots"),
    ("shots.so", "Free product mockups"),
    ("smartmockups.com", "Create mockups without Photoshop"),
    ("haveibeenpwned.com", "Check if you've been hacked"),
    ("virustotal.com", "Scan any file for malware"),
    ("privnote.com", "Send self-destructing messages"),
    ("temp-mail.org", "Instant disposable email"),
    ("file.io", "Auto-deleting file sharing"),
    ("archive.ph", "Permanently save any web page"),
    ("similarsites.com", "Find alternatives to any site"),
    ("radio.garden", "Listen to any radio station worldwide"),
    ("everyonoise.com", "Discover every music genre [spelling as printed]"),
    ("tunefind.com", "Find songs from any TV show"),
    ("musicforprogramming.net", "Focus music"),
    ("mynoise.net", "Custom focus soundscapes"),
    ("coffitivity.com", "Café sounds that boost productivity"),
    ("elicit.org", "AI academic paper assistant"),
    ("consensus.app", "Search scientific consensus"),
    ("connectedpapers.com", "Visualize academic paper maps"),
    ("semanticscholar.org", "Free academic search"),
    ("scispace.com", "Understand any academic paper"),
    ("summarize.tech", "Summarize any YouTube video"),
    ("regex101.com", "Test any regex instantly"),
    ("codebeautify.org", "Format code cleanly"),
    ("jsonformatter.org", "Read JSON like a human"),
    ("explainshell.com", "Understand terminal commands"),
    ("raindrop.io", "Effective bookmark manager"),
    ("downdetector.com", "Check if any site is down"),
    ("tineye.com", "Reverse image search"),
    ("fast.com", "Check internet speed"),
    ("smallpdf.com", "Free PDF editing"),
    ("ilovepdf.com", "Merge and split PDFs"),
    ("10minutemail.com", "Second-long temporary email"),
]

# ⚠️ FLAGGED — paywall-bypass / piracy-adjacent. Kept OUT of the main
# registry on purpose, exactly as flagged in the source merge.
FLAGGED_WEBSITES = [
    ("12ft.io", "Bypass any paywall"),
    ("libgen.is", "Millions of free textbooks"),
    ("sci-hub.se", "Free academic articles"),
]

# ─────────────────────────────────────────────────────────────────────
# 🤖 Lane 2 — Agent Architecture
# ─────────────────────────────────────────────────────────────────────
AGENT_SYSTEM_LAYERS = [
    ("Layer 1", "Loop", "The basic flow — an agent observes, reasons, acts and repeats until the goal is achieved."),
    ("Layer 2", "Graph", "Orchestrate steps — connect multiple steps with conditional logic, loops and branching."),
    ("Layer 3", "Harness", "Give agents capabilities — the runtime layer: tools, permissions, context, memory, traces."),
    ("Layer 4", "Meta-Harness", "Scale and govern — a control plane to manage multiple agents, apply policies, enable collaboration."),
]

AGENT_PATTERNS = [
    (1, "Single agent", "Start with one agent and a loop.", ("Support agent", "Research assistant", "Data Q&A", "Robot path planner")),
    (2, "Sequential", "A fixed pipeline, one agent per stage.", ("Document ETL", "Invoices", "Content", "Compliance")),
    (3, "Parallel", "Fan out, then gather once.", ("Customer feedback", "Due diligence", "Options review", "Multi-source data")),
    (4, "Loop", "Repeat the sequence until the goal is met.", ("Fix until green", "Queue worker", "Rule check", "Data cleanup")),
    (5, "Review and critique", "A second model checks it first.", ("Code + security audit", "Summaries", "Marketing copy", "SQL")),
    (6, "Iterative refinement", "Improve one draft, pass by pass.", ("Code", "Plans", "Long-form writing", "Design docs")),
    (7, "Coordinator", "One model routes, specialists do the work.", ("Customer service", "IT helpdesk", "Sales ops", "Internal assistant")),
    (8, "Hierarchical decomposition", "Break a big goal into layers.", ("Research project", "Market report", "Migration plan", "Due diligence")),
    (9, "Swarm", "Experts debate.", ("Product design", "Strategy")),
    (10, "Human in the loop", "Pause for a person before it counts.", ("Payments", "Health data", "Sensitive docs", "Creative work")),
]

AGENT_ENGINE = {
    "tagline": "RAW HTTP → TOOLS → MEMORY → MCP → MULTI-AGENT → HARNESS",
    "lessons": 163,
    "phases": 16,
    "selected_builds": 45,
    "modules": [
        "Agent Dev Environment", "Raw HTTP LLM Calls", "SSE Streaming",
        "What LLMs Actually Return", "Tokens + Context Window",
        "Structured JSON Output", "Tool Schemas from Scratch",
        "Write a Tool Dispatcher", "Parallel Tool Calls",
        "Agent Loop in ~120 Lines", "ReAct — Reason · Act · Observe",
        "Stop Conditions + Max Steps", "Scratchpads + Action Traces",
        "Context Is the Program", "Embeddings from Scratch",
        "Vector Store in ~80 Lines", "Episodic Memory",
        "Naive RAG + Failure Modes", "Retrieval as a Tool",
        "Self-Correcting RAG", "Plan-and-Execute",
        "Reflection + Self-Critique", "Why MCP Exists",
        "Build an MCP Server", "Build an MCP Client",
        "Orchestrator + Workers", "Handoffs Between Agents",
        "Agent-to-Agent A2A Protocol", "Anatomy of a Coding Agent",
        "Skills + SKILL.md", "Browser Agents", "Build a Mini Coding Agent",
        "Why Agent Evals Are Hard", "Trajectory Evaluation",
        "LLM-as-Judge Carefully", "Cost Control at Scale",
        "Durable Execution", "Least-Privilege Tools",
        "Direct + Indirect Prompt Injection", "The Agent Threat Model",
        "Streaming Agent UIs", "Approvals + Undo",
        "Core Loop + Tool Registry", "Subagents + Delegation",
        "Ship It — CLI + Docs",
    ],
}

ORG_CHART = [
    "Elijah — the only human, camera on",
    "Gemini (CEO)",
    "Claude (Team Lead)",
    "Claude (Design)",
    "Claude (Frontend)",
    "Claude (Backend)",
    "Claude (QA)",
    "Claude (DevOps)",
    "Claude (Analytics)",
    "Claude (Legal)",
    "Claude (Accounting)",
    "Astra ✨ (Intern)",
]

# ─────────────────────────────────────────────────────────────────────
# 🛡️ Lane 3 — Cyber Defense in Depth (5 layers, by Excellog.Biz)
# ─────────────────────────────────────────────────────────────────────
DEFENSE_LAYERS = [
    ("Data Security", "Protect confidentiality, integrity and availability.",
     ("Data Access Permissions", "Storage Encryption", "Key Management",
      "Data Masking", "Data Loss Prevention", "Integrity Verification",
      "Immutable Backups", "Recovery Validation", "Dependency Scanning"),
     "Can data remain secure and recoverable?"),
    ("Application Security", "Prevent software exploitation and isolate workloads.",
     ("Input Validation", "Parameterized Queries", "API Authorization",
      "Secrets Management", "Verified Software Builds", "Workload Isolation"),
     "Can software resist exploitation?"),
    ("Endpoint Security", "Harden devices and restrict malicious execution.",
     ("Secure Boot", "OS Patching", "Application Allowlisting",
      "Macro Restrictions", "EDR", "Exploit Protection", "Host Firewalls",
      "USB Device Controls"),
     "Can malicious execution be restricted?"),
    ("Network Security", "Restrict connectivity and contain lateral movement.",
     ("Ingress Filtering", "Micro-segmentation", "DNS Filtering",
      "Network IDS/IPS", "Egress Filtering", "Encrypted Transport",
      "Network Access Control", "Flow Monitoring"),
     "Can malicious traffic and movement be limited?"),
    ("People & Access", "Verify identities and restrict unauthorized access.",
     ("FIDO2 Authentication", "Least Privilege", "Time-Limited Admin Access",
      "Account Revocation", "Separate Admin Accounts", "Phishing Exercises",
      "Facility Access Controls", "Separation of Duties"),
     "Can unauthorized access be prevented?"),
]

# ─────────────────────────────────────────────────────────────────────
# 🧭 Lane 4 — CTO Playbook (pages 1–2 of 4 as supplied)
# ─────────────────────────────────────────────────────────────────────
CTO_RULES = [
    "One writer for all code.",
    "Make it read the real docs.",
    "Keep it sharp.",
    "Hand off in one read.",
    "Teach it your rules.",
]
CTO_PLAN = [
    "Plan it three ways.", "Slice it thin.", "Keep the spec true.",
    "Map the codebase first.", "See what a change breaks.", "Write down why.",
]
CTO_BUILD = [
    "Keep the logic pure.", "Make bad states impossible.",
    "Validate every input twice.", "Change the database in steps.",
    "Build every screen from your own library.",
]

# ─────────────────────────────────────────────────────────────────────
# 📚 Lane 5 — Edge / TinyML Library (13 spines)
# ─────────────────────────────────────────────────────────────────────
LIBRARY_SPINES = [
    ("Llama.cpp", "Docs", "ggml-org"),
    ("Introduction to Embedded Machine Learning", "Course", "Edge Impulse"),
    ("Jetson AI Lab", "Tutorials", "NVIDIA"),
    ("TinyML", "Book", "O'Reilly"),
    ("Machine Learning Systems", "Book", "Harvard University"),
    ("TinyML and Efficient Deep Learning Computing", "Course", "MIT"),
    ("Deep Compression", "Paper", "Stanford University"),
    ("MobileNets", "Paper", "Google"),
    ("Integer-Only Inference", "Paper", "Google"),
    ("Neural Network Quantization", "Whitepaper", "Qualcomm AI Research / Qualcomm"),
    ("GPTQ", "Paper", "IST Austria"),
    ("AWQ", "Paper", "MIT Han Lab"),
    ("QLoRA", "Paper", "University of Washington"),
]

# ─────────────────────────────────────────────────────────────────────
# 🔌 Lane 6 — DIY Project Sensor Modules (30)
# ─────────────────────────────────────────────────────────────────────
SENSORS = [
    "PIR Motion Sensor",
    "Ultrasonic Distance Sensor (HC-SR04)",
    "DHT11 Temp. & Humidity",
    "MQ-2 Gas Sensor",
    "LDR Light Sensor",
    "IR Obstacle Sensor",
    "IR Line Follower Sensor",
    "Flame Sensor",
    "Sound Sensor",
    "Touch Sensor",
    "Rain Sensor",
    "Soil Moisture Sensor",
    "Hall Sensor",
    "Vibration Sensor",
    "Tilt Sensor",
    "Water Level Sensor",
    "RTC (Real Time Clock) — DS3231",
    "LM35 Temp. Sensor",
    "IR Receiver Sensor",
    "Color Sensor — TCS3200",
    "Heart Rate Sensor",
    "MAX30102 Pulse Oximeter",
    "Fingerprint Sensor",
    "GPS Module",
    "Accelerometer (Gyroscope) — MPU6050",
    "GY-521 (Accel. + Gyro)",
    "Compass Sensor — HMC5883L",
    "MQ-3 Alcohol Sensor",
    "UV Sensor",
    "Reed Switch (Magnetic)",
]

# ─────────────────────────────────────────────────────────────────────
# 🚀 Lane 7 — 2027 Theses 01–08 (@April_Wangtong, "NOT ADVICE")
# ─────────────────────────────────────────────────────────────────────
THESES_2027 = [
    (1, "Vertical AI Agents", "STARTUP",
     "Replace 1 boring [B2B ops] workflow · $2K–$10K/mo",
     "Domain insiders + AI-native builders"),
    (2, "AI Energy & Cooling", "INVESTING",
     "Own the [power & cooling] bottlenecks behind AI",
     "Public equities · Infra contractors"),
    (3, "Boring SMB + AI Ops", "MICRO-PE",
     "Buy 1 unsexy [3–4× cash-flow] SMB + add AI ops",
     "Hands-on operators · Search funders"),
    (4, "Forward-Deployed AI Engineer", "CAREER",
     "Become the [AI-to-production] fixer ($400K+/yr)",
     "High-agency SWEs & AI consultants"),
    (5, "Physical AI & Robotics Chain", "ROBOTICS",
     "Bet on [sensors, actuators & fleet] integrators",
     "Hardware builders · Robotics suppliers"),
    (6, "Human-First Niche Media", "MEDIA MOAT",
     "Own 1 [high-trust human] brand in an AI-slop niche",
     "Solo founders building in public"),
    (7, "Tech-Enabled Skilled Trades", "TRADES",
     "Scale a modern [electrical / HVAC] trade fleet",
     "Local trade founders & operators"),
    (8, "AI Agent Security", "SECURITY",
     "Build or invest in [agent security & ID] layers",
     "Security engineers · B2B founders"),
]

# ─────────────────────────────────────────────────────────────────────
# 👻 Lane 8 — Ghost Trader Office (SYNTHETIC DEMO DATA — paper mode)
# ─────────────────────────────────────────────────────────────────────
GHOST_TRADER = {
    "label": "SYNTHETIC DEMO FEED, not real market data. Paper mode: "
             "no real orders are placed.",
    "mode": "PAPER",
    "feed": "synthetic",
    "cycles": 25,
    "polling": "0.3s",
    "equity": 8939.04,
    "net_pnl": -1060.96,
    "trades": 76,
    "win_rate": "47.4%",
    "ci_95": "36.5% to 58.4%",
    "profit_factor": 0.62,
    "expectancy_r": -0.29,
    "max_drawdown": "11.4%",
    "agents": [
        "Scout", "Analyst", "Risk guard", "Executor", "Auditor", "Watchtower",
    ],
}

# ─────────────────────────────────────────────────────────────────────
# 🌍 Lane 9 — Devpost / Planet Devpost Profile
# ─────────────────────────────────────────────────────────────────────
DEVPOST_ROLES = [
    "Front-End Developer", "Back-End Developer", "Full-Stack Developer",
    "Tech Enthusiast", "Designer/Creative", "Student/Learner",
    "Hackathon Organizer", "Hackathon Participant", "Hackathon Sponsor",
]
DEVPOST_TAGS = [
    "AR/VR", "Beginner Friendly", "Blockchain", "Communication",
    "Cybersecurity", "Databases", "Design", "DevOps", "E-Commerce/Retail",
    "Education", "Enterprise", "Fintech", "Gaming", "Health",
    "Internet of Things", "Low/No Code", "Machine Learning/AI", "Mobile",
    "Open Ended", "Productivity", "Social Good", "Web",
]
DEVPOST_HACKATHONS = [
    "Deck the Pixels", "Build With AI: Basics", "Learn AR with SPECS",
    "GitLab Life After Code", "AWS CDS Agentic AI Partner Hackathon",
    "Nebius x NVIDIA Global AI Hackathon", "Qloo Agentic Hackathon",
    "PayPal AI Hackathon", "Meta VR Start Developer Competition",
    "Kiroween 2026", "UGREEN Hackathon 2026 on AI NAS",
    "Codex x TwitchCon Hackathon", "#BuildHybridAI 2026",
]
DEVPOST_NOTIFICATIONS = [
    "Hackathon launches and deadlines", "Team matching", "Peer feedback",
    "Devpost Sessions", "No notifications, pls!",
]

# ─────────────────────────────────────────────────────────────────────
# 🔐 Lane 10 — AI Cybersecurity Tools (13 Must-Have)
# ─────────────────────────────────────────────────────────────────────
CYBER_TOOLS = [
    ("ENDPOINT SECURITY", "CrowdStrike Charlotte AI",
     "AI analyst that triages alerts and executes response actions."),
    ("ENDPOINT SECURITY", "SentinelOne Purple AI",
     "Natural-language threat investigation and autonomous EDR/XDR response."),
    ("NETWORK SECURITY", "Darktrace",
     "Self-learning anomaly detection across network, email, cloud, and OT."),
    ("CLOUD SECURITY", "Wiz",
     "Cloud security posture management with AI workload discovery and risk mapping."),
    ("SECURITY OPERATIONS", "Microsoft Security Copilot",
     "AI assistant for incident response and security operations."),
    ("SECURITY OPERATIONS", "Palo Alto Cortex",
     "AI-driven XDR and SOC automation across endpoints and cloud."),
    ("SIEM / THREAT INTELLIGENCE", "IBM QRadar Advisor",
     "AI-assisted threat prioritization and investigation inside QRadar."),
    ("NETWORK & IDENTITY SECURITY", "Cisco AI Security",
     "Identity, network, and endpoint protection with AI-driven detection."),
    ("NETWORK SECURITY", "Vectra AI",
     "AI-powered network detection and response for hybrid environments."),
    ("DATA PROTECTION", "Acronis Cyber Protect AI",
     "Integrated backup, disaster recovery, and endpoint security."),
    ("ENDPOINT SECURITY", "Cybereason",
     "AI-driven extended detection and response across large-scale data."),
    ("PENTESTING", "Pentera",
     "Agentic AI pentesting for continuous security validation."),
    ("SMALL BUSINESS SECURITY", "Guardz",
     "AI-powered cybersecurity for small businesses and managed service providers."),
]

# ─────────────────────────────────────────────────────────────────────
# ⌨️ Lane 11 — Prompt Code Systems
# 11A Claude Secret Codes (14) — #8 and #10 are BOTH /artifacts with
# different purposes as printed; both are kept, as supplied.
# ─────────────────────────────────────────────────────────────────────
CLAUDE_CODES = [
    ("/godmode", "Get Claude's most powerful mode"),
    ("/devil", "Challenge your ideas"),
    ("/10x", "Make it 10x better"),
    ("/pitch", "Create a 30-second pitch"),
    ("/ghost", "Write in a human-like way"),
    ("/compare", "Do a side-by-side analysis"),
    ("/scout", "Find risks and blind spots"),
    ("/artifacts", "Build useful apps and tools"),
    ("/ooda", "Solve complex problems"),
    ("/artifacts", "Improve and find faults"),
    ("/critique", "Get detailed feedback"),
    ("/explainlikeim5", "Get simple explanations"),
    ("/brief", "Get a short and clear answer"),
    ("/teacher", "Learn and debate with a mentor"),
]

# 11B 80 Secret Codes of Google Gemini (label, code) — 8 groups.
GEMINI_CODES = [
    # System Operators (1–7)
    ("Set Persona: Developer", "GEMINI::SYS::PERSONA:DEVELOPER"),
    ("Set Persona: Analyst", "GEMINI::SYS::PERSONA:ANALYST"),
    ("Set Persona: Writer", "GEMINI::SYS::PERSONA:WRITER"),
    ("Set Persona: Teacher", "GEMINI::SYS::PERSONA:TEACHER"),
    ("Set Persona: Designer", "GEMINI::SYS::PERSONA:DESIGNER"),
    ("Code Interpreter ON", "GEMINI::MODE::CODE_INT/ON"),
    ("Code Interpreter OFF", "GEMINI::MODE::CODE_INT/OFF"),
    # Functional Triggers (8–14)
    ("Code Interpreter ON", "GEMINI::MODE::CODE_INT/ON"),
    ("Code Interpreter OFF", "GEMINI::MODE::CODE_INT/OFF"),
    ("Deep Research", "GEMINI::MODE::RESEARCH/ON"),
    ("Data Export (CSV)", "GEMINI::MODE::DATA_EXPORT/ON"),
    ("Web Search", "GEMINI::MODE::SEARCH/ON"),
    ("Canvas Mode", "GEMINI::MODE::CANVAS/ON"),
    ("Voice Mode", "GEMINI::MODE::VOICE/ON"),
    # Data Handling (15–22)
    ("Data Export (CSV)", "GEMINI::DATA::EXPORT.CSV"),
    ("Data Export (JSON)", "GEMINI::DATA::EXPORT.JSON"),
    ("Data Export (XLSX)", "GEMINI::DATA::EXPORT.XLSX"),
    ("Import Table", "GEMINI::DATA::IMPORT.TABLE"),
    ("Clean Data", "GEMINI::DATA::CLEAN/AUTO"),
    ("Merge Sheets", "GEMINI::DATA::MERGE/SHEETS"),
    ("Chart Builder", "GEMINI::DATA::CHART/BUILD"),
    ("Data Summary", "GEMINI::DATA::SUMMARY/AUTO"),
    # Creative Modifiers (23–37)
    ("Summarize", "GEMINI::CONTENT::SUMMARIZE/SHORT"),
    ("Summarize (Long)", "GEMINI::CONTENT::SUMMARIZE/LONG"),
    ("Rewrite", "GEMINI::CONTENT::REWRITE/CLEAR"),
    ("Expand", "GEMINI::CONTENT::EXPAND/DETAIL"),
    ("Shorten", "GEMINI::CONTENT::SHORTEN/50"),
    ("Change Tone", "GEMINI::CONTENT::TONE/FORMAL"),
    ("Casual Tone", "GEMINI::CONTENT::TONE/CASUAL"),
    ("Translate", "GEMINI::CONTENT::TRANSLATE/AUTO"),
    ("Bullet Points", "GEMINI::CONTENT::FORMAT/BULLETS"),
    ("Table Format", "GEMINI::CONTENT::FORMAT/TABLE"),
    ("Headline Ideas", "GEMINI::CONTENT::HEADLINES/10"),
    ("Hook Writer", "GEMINI::CONTENT::HOOKS/5"),
    ("Story Mode", "GEMINI::CONTENT::STORY/ON"),
    ("Script Writer", "GEMINI::CONTENT::SCRIPT/VIDEO"),
    ("Image Prompt", "GEMINI::GEN.IMG::PROMPT/CREATE"),
    # Debugging Commands (38–53)
    ("Scan Errors", "GEMINI::DEBUG::SCAN/DEEP"),
    ("Scan Errors (Quick)", "GEMINI::DEBUG::SCAN/QUICK"),
    ("Find Bugs", "GEMINI::DEBUG::BUGS/FIND"),
    ("Fix Bugs", "GEMINI::DEBUG::BUGS/FIX"),
    ("Trace Stack", "GEMINI::DEBUG::TRACE/STACK"),
    ("Lint Code", "GEMINI::DEBUG::LINT/AUTO"),
    ("Test Cases", "GEMINI::DEBUG::TEST/GEN"),
    ("Explain Error", "GEMINI::DEBUG::EXPLAIN/ERROR"),
    ("Profile Speed", "GEMINI::DEBUG::PROFILE/SPEED"),
    ("Memory Check", "GEMINI::DEBUG::MEMORY/CHECK"),
    ("Log Review", "GEMINI::DEBUG::LOGS/REVIEW"),
    ("Dependency Scan", "GEMINI::DEBUG::DEPS/SCAN"),
    ("Security Scan", "GEMINI::DEBUG::SECURITY/SCAN"),
    ("Refactor", "GEMINI::DEBUG::REFACTOR/CLEAN"),
    ("Summarize Issue", "GEMINI::DEBUG::SUMMARIZE/SHORT"),
    ("Rollback Hint", "GEMINI::DEBUG::ROLLBACK/HINT"),
    # Integration & API (54–60)
    ("Call Web API", "GEMINI::INT.API/CALL(ENDPOINT)"),
    ("Call Web API (POST)", "GEMINI::INT.API/POST(ENDPOINT)"),
    ("Fetch JSON", "GEMINI::INT.API/FETCH(JSON)"),
    ("Auth Token", "GEMINI::INT.API/AUTH(TOKEN)"),
    ("Webhook Send", "GEMINI::INT.API/WEBHOOK(SEND)"),
    ("Rate Limit Check", "GEMINI::INT.API/LIMIT(CHECK)"),
    ("Generate Image", "GEMINI::INT.API/IMG(CALL)"),
    # API Calls (61–71)
    ("Call Web API", "GEMINI::INT.API/CALL/API"),
    ("Call Web API", "GEMINI::INT.API/CALL(ENDPOINT)"),
    ("Generate API", "GEMINI::INT.API/GEN(SPEC)"),
    ("Call Web API (GET)", "GEMINI::INT.API/GET(ENDPOINT)"),
    ("Call Web API (PUT)", "GEMINI::INT.API/PUT(ENDPOINT)"),
    ("Generate Image", "GEMINI::GEN.IMG(ENDPOINT)"),
    ("Generate Image", "GEMINI::GEN.IMG::PROMPT=…"),
    ("Generate Image (Style)", "GEMINI::GEN.IMG::STYLE=…"),
    ("Generate Image (Size)", "GEMINI::GEN.IMG::SIZE=…"),
    ("Generate Image (Seed)", "GEMINI::GEN.IMG::SEED=…"),
    ("Generate Image (Batch)", "GEMINI::GEN.IMG::BATCH=…"),
    # Quick Actions (72–80)
    ("Quick Reset", "GEMINI::SYS::RESET.ALL"),
    ("Quick Reset (Chat)", "GEMINI::SYS::RESET.CHAT"),
    ("Quick Reset (Memory)", "GEMINI::SYS::RESET.MEMORY"),
    ("Quick Reset (Persona)", "GEMINI::SYS::RESET.PERSONA"),
    ("Quick Reset (Mode)", "GEMINI::SYS::RESET.MODE"),
    ("Quick Undo", "GEMINI::SYS::UNDO/LAST"),
    ("Quick Redo", "GEMINI::SYS::REDO/LAST"),
    ("Quick Save", "GEMINI::SYS::SAVE/CHAT"),
    ("Quick Reset (Settings)", "GEMINI::SYS::RESET.SETTINGS"),
]

# ─────────────────────────────────────────────────────────────────────
# 📖 Lane 12 — The Ultimate AI Glossary (18 terms, titles as printed)
# ─────────────────────────────────────────────────────────────────────
GLOSSARY = [
    "Artificial Intelligence", "Machine Learning", "Deep Learning",
    "Generative AI", "Foundation Model", "LLM Model",
    "Training vs Inference", "LLM", "Prompt Engineering",
    "Context Engineering", "Transformer", "Parameters", "Reasoning Model",
    "Chain of Thought", "Hallucination", "Grounding", "RAG", "Embeddings",
]

# ─────────────────────────────────────────────────────────────────────
# 🦾 Lane 13 — Cyberdyne Neural-Net Processor Schematic (summary)
# ─────────────────────────────────────────────────────────────────────
CYBERDYNE = {
    "title": "CYBERDYNE NEURAL-NET COMPUTER",
    "chips": [
        "CI — Cyberdyne Neural-Net Processor",
        "IC3 — Memory Controller",
        "IC5 — Clock Generator / PLL",
        "IC8 — Communication / Network Interface",
        "IC7 — I/O Interface Controller",
        "IC2 — Node Fabric Controller",
    ],
    "sections": [
        "INPUT / SENSOR INTERFACE", "SYSTEM MEMORY", "CLOCK & TIMING",
        "COMMUNICATION / NETWORK INTERFACE", "CONCEPTUAL NODE MODULE (DETAILED)",
        "PARALLEL NEURAL NODE FABRIC — CONCEPTUAL INFERENCE",
        "POWER SUPPLY & POWER MANAGEMENT", "SIGNAL TYPE LEGEND",
        "CHIP INDEX BY FUNCTION", "SYSTEM CAPABILITIES",
    ],
    "fabric_nodes": ["N%02d" % i for i in range(1, 25)],
}

# ─────────────────────────────────────────────────────────────────────
# 🧠 Lane 14 — Client A Brain Workflow Map (summary)
# ─────────────────────────────────────────────────────────────────────
CLIENT_BRAIN = {
    "hub": "Client A Brain",
    "integrations": [
        "HighLevel", "Stripe", "Twilio", "Google Calendar", "Calendly",
        "Google Ads", "Facebook Ads", "Search Console", "PageSpeed",
        "SEO Rankings", "Facebook + Instagram", "YouTube", "QuickBooks",
        "GitHub", "Plaud",
    ],
    "feeds": [
        "Tekton OS / Maven TD / Hermes", "Tekton VPS", "Facebook Messenger",
        "Gmail / CRM", "Composio integrations panel",
    ],
    "pipeline": [
        "Cloudflare R2 publishing", "Weekly scan → Reads the brain",
        "HighLevel workflows", "Webhooks", "Review requests",
    ],
}

# ─────────────────────────────────────────────────────────────────────
# 🎓 Lane 15 — ML Curriculum Atlas (334 ideas, pages 5/5 complete)
# ─────────────────────────────────────────────────────────────────────
ML_ATLAS = {
    "ideas": 334,
    "fields": 17,
    "territories": 5,
    "affiliations": 483,
    "pages": "5/5",
    "overall_progress": "~35–40% of the full ML track",
    "territory_counts": {
        "All": 334, "Intelligence & Advanced AI": 48, "Computer Science": 24,
        "Engineering & Systems": 90, "Mathematics": 111,
        "Machine Learning": 200,
    },
    "track": [
        ("Math Prerequisites (for ML)", "Completed"),
        ("Python Foundations", "Completed"),
        ("Data Structures & Algorithms (for ML)", "Completed"),
        ("Calculus (for ML)", "Completed"),
        ("Linear Algebra I (for ML)", "Completed"),
        ("Linear Algebra II (for ML)", "Completed"),
        ("Probability & Statistics (for ML)", "Completed (basics)"),
        ("Optimization (for ML)", "Completed (basic level)"),
        ("Classical Machine Learning", "Completed (basic level)"),
        ("Neural Networks (from scratch)", "Partially covered"),
        ("Autodiff Engine (from scratch)", "Partially covered (early stage)"),
        ("PyTorch (Framework)", "Not started"),
        ("Modern Deep Learning Topics", "Not started"),
        ("ML Engineering & Real-World Practice", "Not started"),
    ],
    "status_counts": {"Completed": 9, "In progress": 0,
                      "Partially covered": 2, "Not started": 3},
    "first_topics": [
        "Computational graphs", "Forward graph evaluation",
        "Local derivative propagation", "Reverse-mode differentiation",
        "Graph traversal and execution order", "Dynamic computational graphs",
        "Gradient accumulation",
    ],
}

# ─────────────────────────────────────────────────────────────────────
# ∑ Lane 16 — Mathematics & Physics Foundations
# ─────────────────────────────────────────────────────────────────────
LOGICAL_SYMBOLS = [
    ("∀", "For all"), ("∃", "There exists"), ("∃!", "There exists a unique"),
    ("∄", "There does not exist"), ("|", "Such that"), ("∈", "Element of"),
    ("∉", "Not in"), ("∩", "Intersection"), ("∪", "Union"),
    ("⊆", "Subset of"),
]
DEL_OPERATIONS = ["Gradient", "Divergence", "Curl", "Laplacian"]
ONE_EQUATION_WORLDS = [
    "Vibrating string", "Sound waves", "Electromagnetic waves",
    "Heat equation", "Schrödinger equation", "Einstein's field equation",
]
POLYHEDRA = [
    ("Tetrahedron", "{3,3}"), ("Cube", "{4,3}"), ("Octahedron", "{3,4}"),
    ("Dodecahedron", "{5,3}"), ("Icosahedron", "{3,5}"),
    ("Cuboctahedron", "(3.4)²"), ("Truncated octahedron", "4.6²"),
    ("Icosidodecahedron", "(3.5)²"), ("Truncated tetrahedron", "3.6²"),
]
RIEMANN = ("ζ(s) = Σ 1/nˢ for Re(s) > 1 — all non-trivial zeros of ζ(s) "
           "lie on the critical line Re(s) = 1/2.")
CHAOS_REGIMES = [
    "Small angles — λ = 0, predictable normal-mode oscillation",
    "Large angles — λ > 0, aperiodic orbit never repeats itself",
    "Divergence — δθ₀ = 0.1° ⇒ split at t ≈ 4 s",
]
DOS_STEPS = [
    "Self-consistent DFT calculation",
    "Eigenvalues & wavefunctions",
    "DOS calculation",
    "Output — TDOS and PDOS",
]

# ─────────────────────────────────────────────────────────────────────
# 💼 Lane 17 — Cybersecurity Career Charts (@hacktanic)
# ─────────────────────────────────────────────────────────────────────
CAREER_STACK = [
    "Security Fundamentals", "Networking & Protocols",
    "Linux & System Security", "Programming & Scripting", "Cryptography",
    "Web Application Security", "Vulnerability Assessment",
    "Penetration Testing", "Incident Response", "SOC & Threat Monitoring",
    "Cloud Security", "Threat Intelligence",
    "Governance, Risk & Compliance", "Security Awareness",
    "Continuous Learning",
]
CAREER_WHEEL = [
    "Threat Intelligence", "Malware Analysis", "Incident Response",
    "Network Security", "Cloud Security", "Application Security",
    "Vulnerability Management", "Identity & Access Management",
    "Governance, Risk & Compliance", "Security Awareness", "SOC Operations",
    "Digital Forensics", "Penetration Testing", "Security Architecture",
]
CAREER_CURVE = [
    "Networking", "Linux", "Python", "Git", "Security Fundamentals",
    "SIEM", "Wireshark", "Nmap", "Active Directory", "Web Security",
    "Cloud Security (AWS)", "Splunk", "Burp Suite", "EDR",
    "Threat Hunting", "Incident Response", "Detection Engineering",
]
AI_ERA_TOOLS = ["ChatGPT", "Claude", "Gemini", "Copilot", "Cursor", "Codex"]

# ─────────────────────────────────────────────────────────────────────
# 📏 Lane 18 — 9 Dimensions of LLM Evaluation
# ─────────────────────────────────────────────────────────────────────
LLM_EVAL = [
    ("Correctness", "Response is correct for the given task; compared with a reference answer."),
    ("Relevance", "Response addresses the user's intent; relevance scoring or intent matching."),
    ("Faithfulness", "Response is supported by the provided context; no unsupported claims."),
    ("Fluency", "Response is natural, clear and grammatically correct."),
    ("Coherence", "Response is logically structured and consistent."),
    ("Safety", "Response avoids harmful, unsafe or policy-violating content."),
    ("Bias & Fairness", "No biased or disparate behavior across demographic groups."),
    ("Robustness", "Performance stays stable under paraphrased, noisy and adversarial inputs."),
    ("Groundedness / Citation Quality", "Claims are supported by evidence or cited sources."),
]

# ─────────────────────────────────────────────────────────────────────
# 🗂️ Lane registry — the atlas index
# ─────────────────────────────────────────────────────────────────────
LANES = {
    "websites": ("🌐", "AI Tools & Websites Master Registry"),
    "agents": ("🤖", "Agent Architecture"),
    "defense": ("🛡️", "Cyber Defense in Depth"),
    "cto": ("🧭", "CTO Playbook"),
    "tinyml": ("📚", "Edge / TinyML Library"),
    "sensors": ("🔌", "DIY Project Sensor Modules"),
    "theses": ("🚀", "2027 Theses 01–08"),
    "ghost": ("👻", "Ghost Trader Office (synthetic demo)"),
    "devpost": ("🌍", "Devpost / Planet Devpost Profile"),
    "cybertools": ("🔐", "AI Cybersecurity Tools"),
    "promptcodes": ("⌨️", "Prompt Code Systems"),
    "glossary": ("📖", "The Ultimate AI Glossary"),
    "cyberdyne": ("🦾", "Cyberdyne Neural-Net Processor Schematic"),
    "clientbrain": ("🧠", "Client A Brain Workflow Map"),
    "mlatlas": ("🎓", "ML Curriculum Atlas"),
    "math": ("∑", "Mathematics & Physics Foundations"),
    "careers": ("💼", "Cybersecurity Career Charts (@hacktanic)"),
    "llmeval": ("📏", "9 Dimensions of LLM Evaluation"),
}

# O(1) name → entry indexes.
WEBSITE_INDEX = {name.lower(): (name, desc) for name, desc in WEBSITES}
FLAGGED_INDEX = {name.lower(): (name, desc) for name, desc in FLAGGED_WEBSITES}
PATTERN_INDEX = {row[1].lower(): row for row in AGENT_PATTERNS}
SENSOR_INDEX = {name.lower(): name for name in SENSORS}
GLOSSARY_INDEX = {term.lower(): term for term in GLOSSARY}
CYBER_TOOL_INDEX = {tool.lower(): (cat, tool, desc)
                    for cat, tool, desc in CYBER_TOOLS}
CLAUDE_CODE_INDEX = {}
for _code, _purpose in CLAUDE_CODES:
    CLAUDE_CODE_INDEX.setdefault(_code.lower(), []).append(_purpose)
GEMINI_CODE_INDEX = {code.lower(): (label, code) for label, code in GEMINI_CODES}


def lane_counts():
    """Verified per-lane counts, computed live from the registries."""
    return {
        "websites_main": len(WEBSITES),
        "websites_flagged": len(FLAGGED_WEBSITES),
        "websites_unique": len(WEBSITES) + len(FLAGGED_WEBSITES),
        "agent_patterns": len(AGENT_PATTERNS),
        "agent_system_layers": len(AGENT_SYSTEM_LAYERS),
        "agent_engine_modules": len(AGENT_ENGINE["modules"]),
        "org_chart_seats": len(ORG_CHART),
        "defense_layers": len(DEFENSE_LAYERS),
        "cto_rules": len(CTO_RULES),
        "library_spines": len(LIBRARY_SPINES),
        "sensors": len(SENSORS),
        "theses": len(THESES_2027),
        "ghost_agents": len(GHOST_TRADER["agents"]),
        "devpost_roles": len(DEVPOST_ROLES),
        "devpost_tags": len(DEVPOST_TAGS),
        "devpost_hackathons": len(DEVPOST_HACKATHONS),
        "cyber_tools": len(CYBER_TOOLS),
        "claude_codes": len(CLAUDE_CODES),
        "gemini_codes": len(GEMINI_CODES),
        "glossary": len(GLOSSARY),
        "cyberdyne_nodes": len(CYBERDYNE["fabric_nodes"]),
        "clientbrain_integrations": len(CLIENT_BRAIN["integrations"]),
        "mlatlas_ideas": ML_ATLAS["ideas"],
        "mlatlas_fields": ML_ATLAS["fields"],
        "mlatlas_track_segments": len(ML_ATLAS["track"]),
        "logical_symbols": len(LOGICAL_SYMBOLS),
        "del_operations": len(DEL_OPERATIONS),
        "one_equation_worlds": len(ONE_EQUATION_WORLDS),
        "polyhedra": len(POLYHEDRA),
        "chaos_regimes": len(CHAOS_REGIMES),
        "dos_steps": len(DOS_STEPS),
        "career_stack": len(CAREER_STACK),
        "career_wheel": len(CAREER_WHEEL),
        "llm_eval_dimensions": len(LLM_EVAL),
        "lanes": len(LANES),
    }


# The counts the source merge verified. verify() holds the engine to them.
EXPECTED = {
    "websites_main": 74,
    "websites_flagged": 3,
    "websites_unique": 77,
    "agent_patterns": 10,
    "agent_system_layers": 4,
    "agent_engine_modules": 45,
    "org_chart_seats": 12,
    "defense_layers": 5,
    "cto_rules": 5,
    "library_spines": 13,
    "sensors": 30,
    "theses": 8,
    "ghost_agents": 6,
    "devpost_roles": 9,
    "devpost_tags": 22,
    "devpost_hackathons": 13,
    "cyber_tools": 13,
    "claude_codes": 14,
    "gemini_codes": 80,
    "glossary": 18,
    "cyberdyne_nodes": 24,
    "clientbrain_integrations": 15,
    "mlatlas_ideas": 334,
    "mlatlas_fields": 17,
    "mlatlas_track_segments": 14,
    "logical_symbols": 10,
    "del_operations": 4,
    "one_equation_worlds": 6,
    "polyhedra": 9,
    "chaos_regimes": 3,
    "dos_steps": 4,
    "career_stack": 15,
    "career_wheel": 14,
    "llm_eval_dimensions": 9,
    "lanes": 18,
}


def registry_snapshot():
    """Canonical, JSON-serialisable snapshot of every registry."""
    return {
        "websites": WEBSITES,
        "flagged_websites": FLAGGED_WEBSITES,
        "agent_system_layers": AGENT_SYSTEM_LAYERS,
        "agent_patterns": AGENT_PATTERNS,
        "agent_engine": AGENT_ENGINE,
        "org_chart": ORG_CHART,
        "defense_layers": DEFENSE_LAYERS,
        "cto": {"rules": CTO_RULES, "plan": CTO_PLAN, "build": CTO_BUILD},
        "library_spines": LIBRARY_SPINES,
        "sensors": SENSORS,
        "theses_2027": THESES_2027,
        "ghost_trader": GHOST_TRADER,
        "devpost": {"roles": DEVPOST_ROLES, "tags": DEVPOST_TAGS,
                    "hackathons": DEVPOST_HACKATHONS,
                    "notifications": DEVPOST_NOTIFICATIONS},
        "cyber_tools": CYBER_TOOLS,
        "claude_codes": CLAUDE_CODES,
        "gemini_codes": GEMINI_CODES,
        "glossary": GLOSSARY,
        "cyberdyne": CYBERDYNE,
        "client_brain": CLIENT_BRAIN,
        "ml_atlas": ML_ATLAS,
        "math": {"symbols": LOGICAL_SYMBOLS, "del": DEL_OPERATIONS,
                 "worlds": ONE_EQUATION_WORLDS, "polyhedra": POLYHEDRA,
                 "riemann": RIEMANN, "chaos": CHAOS_REGIMES,
                 "dos_steps": DOS_STEPS},
        "careers": {"stack": CAREER_STACK, "wheel": CAREER_WHEEL,
                    "curve": CAREER_CURVE, "ai_era": AI_ERA_TOOLS},
        "llm_eval": LLM_EVAL,
    }


def receipt():
    """sha256 cycle receipt over the canonical registry snapshot."""
    blob = json.dumps(registry_snapshot(), ensure_ascii=False,
                      sort_keys=True).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()


def run_checks():
    """Internal CHECKS — every registry count vs the verified source."""
    counts = lane_counts()
    checks = []
    for key in sorted(EXPECTED):
        checks.append((key, counts.get(key), EXPECTED[key],
                       counts.get(key) == EXPECTED[key]))
    # Structural checks beyond raw counts.
    checks.append(("flagged_not_in_main_registry",
                   all(n.lower() not in WEBSITE_INDEX for n, _ in FLAGGED_WEBSITES),
                   True,
                   all(n.lower() not in WEBSITE_INDEX for n, _ in FLAGGED_WEBSITES)))
    checks.append(("website_names_unique",
                   len(WEBSITE_INDEX), len(WEBSITES),
                   len(WEBSITE_INDEX) == len(WEBSITES)))
    checks.append(("claude_artifacts_kept_twice",
                   len(CLAUDE_CODE_INDEX.get("/artifacts", [])), 2,
                   len(CLAUDE_CODE_INDEX.get("/artifacts", [])) == 2))
    checks.append(("ghost_trader_labeled_synthetic",
                   GHOST_TRADER["feed"], "synthetic",
                   GHOST_TRADER["feed"] == "synthetic"))
    return checks


def search(term):
    """Case-insensitive substring search across every registry."""
    t = term.lower()
    hits = []
    for name, desc in WEBSITES:
        if t in name.lower() or t in desc.lower():
            hits.append(("websites", name, desc))
    for name, desc in FLAGGED_WEBSITES:
        if t in name.lower() or t in desc.lower():
            hits.append(("websites ⚠️ FLAGGED", name, desc))
    for num, name, tagline, uses in AGENT_PATTERNS:
        if t in name.lower() or t in tagline.lower():
            hits.append(("agents", "%02d %s" % (num, name), tagline))
    for layer, name, summary in AGENT_SYSTEM_LAYERS:
        if t in name.lower() or t in summary.lower():
            hits.append(("agents", "%s %s" % (layer, name), summary))
    for name, purpose, controls, check in DEFENSE_LAYERS:
        blob = " ".join(controls)
        if t in name.lower() or t in blob.lower():
            hits.append(("defense", name, purpose))
    for title, typ, inst in LIBRARY_SPINES:
        if t in title.lower() or t in inst.lower():
            hits.append(("tinyml", title, "%s — %s" % (typ, inst)))
    for name in SENSORS:
        if t in name.lower():
            hits.append(("sensors", name, "DIY sensor module"))
    for num, title, cat, play, who in THESES_2027:
        if t in title.lower() or t in play.lower():
            hits.append(("theses", "%02d %s" % (num, title), play))
    for cat, tool, desc in CYBER_TOOLS:
        if t in tool.lower() or t in desc.lower():
            hits.append(("cybertools", tool, desc))
    for code, purpose in CLAUDE_CODES:
        if t in code.lower() or t in purpose.lower():
            hits.append(("promptcodes", code, purpose))
    for label, code in GEMINI_CODES:
        if t in code.lower() or t in label.lower():
            hits.append(("promptcodes", code, label))
    for term_name in GLOSSARY:
        if t in term_name.lower():
            hits.append(("glossary", term_name, "AI glossary term"))
    for seg, status in ML_ATLAS["track"]:
        if t in seg.lower():
            hits.append(("mlatlas", seg, status))
    for dim, check in LLM_EVAL:
        if t in dim.lower() or t in check.lower():
            hits.append(("llmeval", dim, check))
    for layer in CAREER_STACK:
        if t in layer.lower():
            hits.append(("careers", layer, "Career Reality stack layer"))
    return hits


def lane_text(key):
    """Render one lane as plain text."""
    emoji, title = LANES[key]
    out = ["%s Lane — %s" % (emoji, title), "=" * 60]
    if key == "websites":
        for i, (name, desc) in enumerate(WEBSITES, 1):
            out.append("%3d. %-28s %s" % (i, name, desc))
        out.append("")
        out.append("⚠️ FLAGGED (kept out of the main registry):")
        for name, desc in FLAGGED_WEBSITES:
            out.append("  - %-12s %s" % (name, desc))
    elif key == "agents":
        out.append("4 Layers of an Agent System:")
        for layer, name, summary in AGENT_SYSTEM_LAYERS:
            out.append("  %s — %s: %s" % (layer, name, summary))
        out.append("10 Agent Patterns:")
        for num, name, tagline, uses in AGENT_PATTERNS:
            out.append("  %02d %-26s %s | use: %s"
                       % (num, name, tagline, ", ".join(uses)))
        out.append("Agent Engine: %d lessons / %d phases / %d builds"
                   % (AGENT_ENGINE["lessons"], AGENT_ENGINE["phases"],
                      AGENT_ENGINE["selected_builds"]))
        out.append("Org chart seats: %d" % len(ORG_CHART))
    elif key == "defense":
        for i, (name, purpose, controls, check) in enumerate(DEFENSE_LAYERS, 1):
            out.append("Layer %d — %s: %s" % (i, name, purpose))
            out.append("  Controls: %s" % "; ".join(controls))
            out.append("  Defense check: %s" % check)
    elif key == "cto":
        out.append("5 rules: %s" % "; ".join(CTO_RULES))
        out.append("Plan before code: %s" % "; ".join(CTO_PLAN))
        out.append("Build it clean: %s" % "; ".join(CTO_BUILD))
    elif key == "tinyml":
        for i, (title, typ, inst) in enumerate(LIBRARY_SPINES, 1):
            out.append("%2d. %-50s %-10s %s" % (i, title, typ, inst))
    elif key == "sensors":
        for i, name in enumerate(SENSORS, 1):
            out.append("%2d. %s" % (i, name))
    elif key == "theses":
        for num, title, cat, play, who in THESES_2027:
            out.append("%02d [%s] %s — %s (who wins: %s)"
                       % (num, cat, title, play, who))
    elif key == "ghost":
        out.append("⚠️ %s" % GHOST_TRADER["label"])
        for k in ("equity", "net_pnl", "trades", "win_rate",
                  "profit_factor", "expectancy_r", "max_drawdown"):
            out.append("  %s: %s" % (k, GHOST_TRADER[k]))
        out.append("  Agents: %s" % ", ".join(GHOST_TRADER["agents"]))
    elif key == "devpost":
        out.append("Roles (%d): %s" % (len(DEVPOST_ROLES), "; ".join(DEVPOST_ROLES)))
        out.append("Tags (%d): %s" % (len(DEVPOST_TAGS), "; ".join(DEVPOST_TAGS)))
        out.append("Hackathons (%d): %s"
                   % (len(DEVPOST_HACKATHONS), "; ".join(DEVPOST_HACKATHONS)))
        out.append("Notifications (%d, all checked — incl. the contradictory "
                   "'No notifications, pls!'): %s"
                   % (len(DEVPOST_NOTIFICATIONS), "; ".join(DEVPOST_NOTIFICATIONS)))
    elif key == "cybertools":
        for cat, tool, desc in CYBER_TOOLS:
            out.append("[%s] %s — %s" % (cat, tool, desc))
    elif key == "promptcodes":
        out.append("Claude Secret Codes (%d):" % len(CLAUDE_CODES))
        for code, purpose in CLAUDE_CODES:
            out.append("  %-16s %s" % (code, purpose))
        out.append("Gemini Secret Codes (%d):" % len(GEMINI_CODES))
        for label, code in GEMINI_CODES:
            out.append("  %-28s %s" % (code, label))
    elif key == "glossary":
        for i, term in enumerate(GLOSSARY, 1):
            out.append("%2d. %s" % (i, term))
    elif key == "cyberdyne":
        out.append(CYBERDYNE["title"])
        out.append("Chips: %s" % "; ".join(CYBERDYNE["chips"]))
        out.append("Fabric: %s … %s (%d nodes)"
                   % (CYBERDYNE["fabric_nodes"][0], CYBERDYNE["fabric_nodes"][-1],
                      len(CYBERDYNE["fabric_nodes"])))
    elif key == "clientbrain":
        out.append("Hub: %s" % CLIENT_BRAIN["hub"])
        out.append("Integrations (%d): %s"
                   % (len(CLIENT_BRAIN["integrations"]),
                      "; ".join(CLIENT_BRAIN["integrations"])))
        out.append("Feeds: %s" % "; ".join(CLIENT_BRAIN["feeds"]))
        out.append("Pipeline: %s" % "; ".join(CLIENT_BRAIN["pipeline"]))
    elif key == "mlatlas":
        out.append("%d ideas / %d fields / %d territories / %d affiliations "
                   "(pages %s)" % (ML_ATLAS["ideas"], ML_ATLAS["fields"],
                                   ML_ATLAS["territories"],
                                   ML_ATLAS["affiliations"], ML_ATLAS["pages"]))
        for i, (seg, status) in enumerate(ML_ATLAS["track"], 1):
            out.append("%2d. %-45s %s" % (i, seg, status))
        out.append("Status counts: %s" % ML_ATLAS["status_counts"])
    elif key == "math":
        out.append("Logical symbols: %s"
                   % "; ".join("%s %s" % s for s in LOGICAL_SYMBOLS))
        out.append("Del operations: %s" % ", ".join(DEL_OPERATIONS))
        out.append("One Equation worlds: %s" % ", ".join(ONE_EQUATION_WORLDS))
        out.append("Polyhedra: %s"
                   % "; ".join("%s %s" % p for p in POLYHEDRA))
        out.append("Riemann: %s" % RIEMANN)
        out.append("Chaos regimes: %s" % "; ".join(CHAOS_REGIMES))
        out.append("DOS steps: %s" % "; ".join(DOS_STEPS))
    elif key == "careers":
        out.append("Career Reality stack (%d): %s"
                   % (len(CAREER_STACK), " → ".join(CAREER_STACK)))
        out.append("What Cybersecurity Actually Is wheel (%d + Hacking): %s"
                   % (len(CAREER_WHEEL), "; ".join(CAREER_WHEEL)))
        out.append("Life curve: %s" % " → ".join(CAREER_CURVE))
        out.append("AI-assisted era: %s" % ", ".join(AI_ERA_TOOLS))
    elif key == "llmeval":
        for i, (dim, check) in enumerate(LLM_EVAL, 1):
            out.append("%d. %-32s %s" % (i, dim, check))
    return "\n".join(out)


def cmd_lanes():
    print("🗺️ OmniAtlas-X — %d lanes" % len(LANES))
    for key, (emoji, title) in LANES.items():
        print("  %-12s %s %s" % (key, emoji, title))


def cmd_stats():
    counts = lane_counts()
    print("📊 OmniAtlas-X — verified counts")
    for key in sorted(counts):
        print("  %-28s %s" % (key, counts[key]))
    print("  %-28s %s" % ("receipt", receipt()))


def cmd_verify():
    checks = run_checks()
    passed = sum(1 for c in checks if c[3])
    for name, actual, expected, ok in checks:
        print("  [%s] %-34s actual=%s expected=%s"
              % ("PASS" if ok else "FAIL", name, actual, expected))
    print("CHECKS: %d/%d passed" % (passed, len(checks)))
    print("RECEIPT sha256: %s" % receipt())
    return 0 if passed == len(checks) else 1


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 0
    cmd = argv[1]
    if cmd == "lanes":
        cmd_lanes()
        return 0
    if cmd == "stats":
        cmd_stats()
        return 0
    if cmd == "verify":
        return cmd_verify()
    if cmd == "lane" and len(argv) >= 3:
        key = argv[2].lower()
        if key not in LANES:
            print("Unknown lane %r. Try: %s" % (argv[2], ", ".join(LANES)))
            return 2
        print(lane_text(key))
        return 0
    if cmd == "search" and len(argv) >= 3:
        term = " ".join(argv[2:])
        hits = search(term)
        print("🔍 %d hit(s) for %r" % (len(hits), term))
        for lane, label, detail in hits:
            print("  [%-18s] %-28s %s" % (lane, label, detail))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
