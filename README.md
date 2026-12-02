# 🗺️ OmniAtlas-X

![OmniAtlas-X cover](assets/cover.png)

> 🌐 **One atlas. 46 infographics. 18 lanes. Zero dependencies.** 🧭
> The merged knowledge base of Darion Kellar — every chart, list, playbook and map from the 2026-12-02 merge, fused into a single offline Python engine you can search in O(1). ⚡

---

## 🧰 Tech Stack Badges

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Stdlib Only](https://img.shields.io/badge/Dependencies-Stdlib%20Only-2ea44f?style=for-the-badge)
![Offline](https://img.shields.io/badge/Network-Offline-blue?style=for-the-badge)
![Deterministic](https://img.shields.io/badge/Output-Deterministic-purple?style=for-the-badge)
![pytest](https://img.shields.io/badge/Tests-pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/CI-GitHub%20Actions-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)

### 🔄 Workflow Badges

[![CI](https://github.com/kimanicollier44-cmyk/OmniAtlas-X/actions/workflows/ci.yml/badge.svg)](https://github.com/kimanicollier44-cmyk/OmniAtlas-X/actions/workflows/ci.yml)
[![Docker Publish](https://github.com/kimanicollier44-cmyk/OmniAtlas-X/actions/workflows/docker-publish.yml/badge.svg)](https://github.com/kimanicollier44-cmyk/OmniAtlas-X/actions/workflows/docker-publish.yml)

---

## ❓ What is this about?

📸 On 2026-12-02, **46 infographics** landed in five batches — website lists, agent-architecture cards, security posters, prompt-code charts, a full ML curriculum atlas, math and physics plates, career maps — each one ordered: *"Merge perfectly."*

🧩 Screenshots are where knowledge goes to be forgotten. You can't grep a JPEG. You can't diff a poster. You can't ask a phone screenshot *"which sensor reads humidity?"* and get an answer.

🗺️ **OmniAtlas-X is that merge, finished.** Every entry from every image was transcribed faithfully — supplied order, supplied spelling — verified by count, and rebuilt as structured data inside one pure-Python engine:

- 🌐 **77 websites** (74 in the main registry + 3 ⚠️ flagged and quarantined)
- 🤖 **10 agent patterns**, a **4-layer agent system**, and a **163-lesson** agent-engine course map
- 🛡️ **5 layers of defense in depth**, **13 AI cybersecurity tools**, **94 prompt codes**
- 🎓 A **334-idea ML curriculum atlas**, **13 TinyML spines**, **30 sensor modules**
- ∑ A full mathematics lane — logic symbols, the del operator, tensors, chaos, the Riemann Hypothesis
- 🚀 **8 theses for 2027**, a CTO playbook, career charts, and a 9-dimension LLM evaluation rubric

🔒 Nothing was invented. Where a source was cropped or illegible, the atlas says so instead of guessing. Where two merges overlapped (the ACD-Quantum and BB-Botx merges of Nov 14 / Nov 27), the overlap is flagged, not hidden.

---

## ⚙️ What this does?

| # | Capability | How |
|---|---|---|
| 🔍 | **Searches everything** | `python main.py search <term>` sweeps every registry at once |
| ⚡ | **O(1) lookup by name** | Name → entry indexes are built at import: websites, patterns, sensors, glossary, cyber tools, prompt codes |
| 🗂️ | **Browses by lane** | `python main.py lanes` lists all 18 lanes; `python main.py lane <name>` prints one in full |
| 📊 | **Reports verified counts** | `python main.py stats` prints the live count of every registry |
| ✅ | **Proves itself** | `python main.py verify` runs 39 internal CHECKS against the source-verified counts |
| 🧾 | **Signs a receipt** | Every verify prints a **sha256 cycle receipt** over the canonical registry — same data, same hash, every run, every machine |
| ⚠️ | **Quarantines the flagged** | 12ft.io, libgen.is and sci-hub.se live in a separate FLAGGED registry — never mixed into the main list |
| 👻 | **Labels demo data as demo data** | The Ghost Trader lane is stamped SYNTHETIC / PAPER everywhere it appears |

🌐 **Fully offline.** 📦 **Zero third-party dependencies** — Python standard library only. 🎯 **Fully deterministic** — no clocks, no randomness, no network.

---

## 🔢 How does this work? — step by step

1. 📥 **Transcribe** — each of the 46 source images is read and every entry is written down in supplied order and spelling.
2. 🧹 **Merge & dedupe** — the two website lists (30 + 50) are fused; the 3 duplicates (remove.bg, cleanup.pictures, phind.com) collapse → **80 raw becomes 77 unique**.
3. ⚠️ **Flag & quarantine** — the 3 paywall-bypass / piracy-adjacent sites are moved to the FLAGGED registry, kept visible but separate.
4. 🗂️ **Sort into 18 lanes** — websites, agents, defense, CTO playbook, TinyML, sensors, 2027 theses, Ghost Trader, Devpost, cyber tools, prompt codes, glossary, Cyberdyne, Client A Brain, ML Atlas, math, careers, LLM eval.
5. 🐍 **Embed as data** — each lane becomes plain Python tuples/dicts at the top of `main.py`. No database, no files to load, no parsing at runtime.
6. ⚡ **Index by name** — at import, the engine builds lowercase name → entry dictionaries, so lookups are O(1).
7. 🔍 **Answer queries** — the CLI dispatches: `lanes` (index), `lane <name>` (full lane), `search <term>` (substring sweep), `stats` (counts), `verify` (proof).
8. ✅ **Check the counts** — `verify` recomputes every registry size and compares it against the source-verified EXPECTED table (74 / 3 / 77 / 10 / 14 / 80 / 18 / 5 / 13 / 13 / 30 / 8 / 9 …).
9. 🧾 **Hash the atlas** — the canonical registry snapshot is serialized (sorted keys, UTF-8) and sha256-hashed into the cycle receipt. Change one character of data and the receipt changes.
10. 🐳 **Ship it anywhere** — the same `main.py` runs bare-metal, in CI, or in the slim Docker image, byte-identical every time.

---

## 📋 Requirements

| Requirement | Detail |
|---|---|
| 🐍 Python | **3.12** (any 3.10+ works — stdlib only) |
| 📦 Dependencies | **None.** Runtime is 100% Python standard library |
| 🧪 For tests only | `pytest` (see `requirements.txt`) |
| 🌐 Network | **Not required** — fully offline by design |
| 💾 Disk | ~3 MB including the cover image |
| 🖥️ OS | Linux · macOS · Windows — anywhere Python runs |
| 🐳 Optional | Docker, if you want the container route |

---

## 👥 Who is this for?

- 🛠️ **Builders** who keep re-Googling the same tools, patterns and prompt codes — now it's one `search` away.
- 🤖 **Agent engineers** who want the 10 Google Cloud patterns, the 4-layer agent system and the Agent Engine's 45 builds as a checklist, not a screenshot.
- 🛡️ **Security learners & professionals** — defense-in-depth controls, 13 AI security tools, and the @hacktanic career stack (15 layers) and wheel (14 slices) as a study map.
- 🎓 **Self-taught ML engineers** following the 334-idea Atlas: 14 track segments, 9 completed / 2 partial / 3 not started, ~35–40% through.
- 🔌 **Hardware & TinyML tinkerers** — 30 sensor modules and the 13-spine edge-ML reading list in one place.
- ∑ **Math refreshers** — logic symbols, gradient/divergence/curl, tensors, polyhedra, chaos and DOS without opening a textbook.
- 🚀 **Founders & operators** — the CTO playbook (5 rules) and the 8 theses for 2027, plays included.

## 🚫 Who is this against?

- 📸 **Screenshot hoarding** — knowledge trapped in a camera roll, unsearchable and unverifiable.
- 🎲 **AI hallucination** — every entry traces to a supplied source; illegible print is marked `[illegible in source]`, never guessed.
- 🏴‍☠️ **Paywall bypass & piracy** — 12ft.io, libgen.is and sci-hub.se are flagged and quarantined, not recommended.
- 📊 **Fake trading hype** — the Ghost Trader record is labeled SYNTHETIC DEMO / PAPER MODE, with its losing numbers (−1060.96, profit factor 0.62) printed exactly as shown.
- 🌀 **Demo-data cosplay** — nothing in this atlas pretends to be live, real-time, or profitable.
- 🔗 **Dependency bloat** — zero packages stand between you and the data.

---

## 📍 Where to install this?

- 💻 **Your laptop / workstation** — the primary home: clone it next to your other engines and query it from any terminal.
- 🖥️ **A home-lab box or VPS** — it is one file and offline; it runs happily on the smallest instance.
- 🐳 **Docker anywhere** — the slim image (`credkellar/omniatlas-x:latest`) carries the engine + receipt check as its default run.
- 🔄 **CI** — GitHub Actions runs the pytest suite on every push and pull request to `main`.
- 📚 **Inside bigger brains** — the registries are plain Python data; import `main.py` and the atlas becomes the knowledge layer for a Client A Brain-style setup.

## 💿 How to install this?

### Route 1 — Run it directly 🐍

1. **Clone the repo:**
   ```bash
   git clone https://github.com/kimanicollier44-cmyk/OmniAtlas-X.git
   cd OmniAtlas-X
   ```
2. **Check the atlas (no install needed — stdlib only):**
   ```bash
   python3 main.py verify
   ```
   ✅ Expect `CHECKS: 39/39 passed` and a `RECEIPT sha256:` line.
3. **Browse and search:**
   ```bash
   python3 main.py lanes
   python3 main.py lane sensors
   python3 main.py search darktrace
   python3 main.py stats
   ```
4. **(Optional) Run the tests:**
   ```bash
   pip install pytest
   pytest -q
   ```
   ✅ Expect `32 passed`.

### Route 2 — Docker 🐳

1. **Build the image:**
   ```bash
   docker build -t omniatlas-x .
   ```
2. **Run it** (default command prints stats + the verify receipt):
   ```bash
   docker run --rm omniatlas-x
   ```
3. **Or pull the published image:**
   ```bash
   docker pull credkellar/omniatlas-x:latest
   docker run --rm credkellar/omniatlas-x:latest
   ```

---

## 📊 Lane Inventory — verified counts

| Lane | Key | Contents | Count |
|---|---|---|---|
| 🌐 1 | `websites` | AI Tools & Websites Master Registry | **74** main + ⚠️ **3** flagged = **77** unique |
| 🤖 2 | `agents` | Agent patterns · 4-layer system · Agent Engine · org chart | **10** patterns · **4** layers · **45** builds (163 lessons / 16 phases) · **12** seats |
| 🛡️ 3 | `defense` | Cyber Defense in Depth layers | **5** |
| 🧭 4 | `cto` | CTO Playbook rules · plan · build | **5** rules · 6 plan · 5 build |
| 📚 5 | `tinyml` | Edge / TinyML Library spines | **13** |
| 🔌 6 | `sensors` | DIY Project Sensor Modules | **30** |
| 🚀 7 | `theses` | 2027 Theses 01–08 | **8** |
| 👻 8 | `ghost` | Ghost Trader Office agents (synthetic demo) | **6** agents · 76 trades |
| 🌍 9 | `devpost` | Devpost roles · tags · hackathons · notifications | **9** · **22** · **13** · 5 |
| 🔐 10 | `cybertools` | AI Cybersecurity Tools | **13** |
| ⌨️ 11 | `promptcodes` | Claude Secret Codes · Gemini Secret Codes | **14** · **80** |
| 📖 12 | `glossary` | The Ultimate AI Glossary terms | **18** |
| 🦾 13 | `cyberdyne` | Cyberdyne fabric nodes N01–N24 | **24** |
| 🧠 14 | `clientbrain` | Client A Brain Composio integrations | **15** |
| 🎓 15 | `mlatlas` | ML Curriculum Atlas ideas · fields · track segments | **334** · **17** · **14** |
| ∑ 16 | `math` | Logical symbols · del ops · worlds · polyhedra · chaos · DOS | **10** · **4** · **6** · **9** · 3 · 4 |
| 💼 17 | `careers` | Career Reality stack · What-Cyber-Is wheel | **15** layers · **14** slices |
| 📏 18 | `llmeval` | LLM Evaluation dimensions | **9** |

**Totals:** 46 source images · 18 lanes · 39 CHECKS · receipt `ac201fecf8d9047e80ce1f31a34358fa17809676990da797ec24d2d9d50d9814`

---

## 🧜 Flow Charts — one per script

### 🐍 `main.py` — the engine

```mermaid
flowchart TD
    A["🖥️ CLI args<br/>lanes · lane · search · stats · verify"] --> B{"Dispatch<br/>on command"}
    B -->|lanes| C["🗂️ Print the 18-lane index"]
    B -->|lane name| D["📖 lane_text renders<br/>one lane in full"]
    B -->|search term| E["🔍 Substring sweep<br/>across every registry"]
    B -->|stats| F["📊 lane_counts computes<br/>live registry sizes"]
    B -->|verify| G["✅ run_checks compares<br/>counts vs EXPECTED"]
    G --> H["🧾 receipt: sha256 over<br/>canonical registry snapshot"]
    I[("📦 Embedded registries<br/>18 lanes of tuples and dicts")] --> J["⚡ O(1) name indexes<br/>built at import"]
    J --> D
    J --> E
    J --> F
    J --> G
```

### 🧪 `test_main.py` — the test suite

```mermaid
flowchart TD
    A["🧪 pytest collects<br/>32 tests"] --> B["🔢 Count tests<br/>77 = 74 + 3 · 10 · 14 · 80 · 18<br/>5 · 13 · 13 · 30 · 8 · 9"]
    B --> C["🔍 Behaviour tests<br/>search hits · flagged bucket<br/>lane rendering · O(1) indexes"]
    C --> D["🎯 Determinism tests<br/>receipt stable · all CHECKS pass<br/>CLI verify exits 0"]
    D --> E{"All green?"}
    E -->|yes| F["✅ 32 passed"]
    E -->|no| G["❌ Fail loud —<br/>the count that drifted is named"]
```

### 🔄 `.github/workflows/ci.yml` — CI

```mermaid
flowchart LR
    A["⬆️ Push or PR<br/>to main"] --> B["📥 actions/checkout v4"]
    B --> C["🐍 setup-python v5<br/>Python 3.12"]
    C --> D["📦 pip install pytest"]
    D --> E["🧪 pytest -q"]
    E --> F{"Suite green?"}
    F -->|yes| G["✅ CI badge passes"]
    F -->|no| H["❌ Run goes red"]
```

### 🐳 `.github/workflows/docker-publish.yml` — Docker Publish

```mermaid
flowchart LR
    A["⬆️ Push to main<br/>or manual dispatch"] --> B["📥 actions/checkout v4"]
    B --> C["🧱 setup-buildx-action v3"]
    C --> D["🔑 docker/login-action v3<br/>DOCKERHUB_USERNAME<br/>DOCKERHUB_TOKEN"]
    D --> E["🏗️ build-push-action v6<br/>push: true"]
    E --> F["🐳 credkellar/omniatlas-x:latest"]
```

### 📦 `Dockerfile` — the image

```mermaid
flowchart TD
    A["🐍 python:3.12-slim"] --> B["📁 WORKDIR /app"]
    B --> C["📄 COPY main.py"]
    C --> D["▶️ CMD: main.py stats<br/>then main.py verify"]
    D --> E["🧾 Verified counts +<br/>sha256 receipt in the log"]
```

---

## 🌳 Project Structure

```text
OmniAtlas-X/
├── .dockerignore
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── docker-publish.yml
├── Dockerfile
├── README.md
├── assets/
│   └── cover.png
├── main.py
├── requirements.txt
└── test_main.py
```

---

## 🏁 Quick Receipt

```bash
$ python3 main.py verify
CHECKS: 39/39 passed
RECEIPT sha256: ac201fecf8d9047e80ce1f31a34358fa17809676990da797ec24d2d9d50d9814
```

🗺️ **OmniAtlas-X** — built by Darion Kellar · one file · offline · deterministic · verified. ✅
