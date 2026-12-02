"""🧪 OmniAtlas-X test suite — holds the engine to the verified source counts."""

import main as atlas


# ── Registry counts (verified against MERGED-KNOWLEDGE-BASE.md) ─────

def test_websites_unique_77_split_74_main_3_flagged():
    assert len(atlas.WEBSITES) == 74
    assert len(atlas.FLAGGED_WEBSITES) == 3
    assert len(atlas.WEBSITES) + len(atlas.FLAGGED_WEBSITES) == 77


def test_flagged_never_in_main_registry():
    main_names = {name.lower() for name, _ in atlas.WEBSITES}
    for name, _ in atlas.FLAGGED_WEBSITES:
        assert name.lower() not in main_names
    assert {n for n, _ in atlas.FLAGGED_WEBSITES} == {
        "12ft.io", "libgen.is", "sci-hub.se"}


def test_agent_patterns_10():
    assert len(atlas.AGENT_PATTERNS) == 10
    assert [p[0] for p in atlas.AGENT_PATTERNS] == list(range(1, 11))


def test_agent_system_layers_4():
    assert len(atlas.AGENT_SYSTEM_LAYERS) == 4


def test_agent_engine_shape():
    assert atlas.AGENT_ENGINE["lessons"] == 163
    assert atlas.AGENT_ENGINE["phases"] == 16
    assert atlas.AGENT_ENGINE["selected_builds"] == 45
    assert len(atlas.AGENT_ENGINE["modules"]) == 45


def test_org_chart_12_seats():
    assert len(atlas.ORG_CHART) == 12


def test_claude_codes_14_with_artifacts_twice():
    assert len(atlas.CLAUDE_CODES) == 14
    assert len(atlas.CLAUDE_CODE_INDEX["/artifacts"]) == 2


def test_gemini_codes_80():
    assert len(atlas.GEMINI_CODES) == 80


def test_glossary_18():
    assert len(atlas.GLOSSARY) == 18


def test_defense_layers_5():
    assert len(atlas.DEFENSE_LAYERS) == 5
    for _name, _purpose, controls, _check in atlas.DEFENSE_LAYERS:
        assert len(controls) >= 6


def test_cyber_tools_13():
    assert len(atlas.CYBER_TOOLS) == 13


def test_library_spines_13():
    assert len(atlas.LIBRARY_SPINES) == 13


def test_sensors_30():
    assert len(atlas.SENSORS) == 30


def test_theses_8():
    assert len(atlas.THESES_2027) == 8
    assert [t[0] for t in atlas.THESES_2027] == list(range(1, 9))


def test_llm_eval_dimensions_9():
    assert len(atlas.LLM_EVAL) == 9


def test_ml_atlas_totals():
    assert atlas.ML_ATLAS["ideas"] == 334
    assert atlas.ML_ATLAS["fields"] == 17
    assert atlas.ML_ATLAS["territories"] == 5
    assert len(atlas.ML_ATLAS["track"]) == 14
    assert atlas.ML_ATLAS["status_counts"] == {
        "Completed": 9, "In progress": 0,
        "Partially covered": 2, "Not started": 3}


def test_math_lane_counts():
    assert len(atlas.LOGICAL_SYMBOLS) == 10
    assert len(atlas.DEL_OPERATIONS) == 4
    assert len(atlas.ONE_EQUATION_WORLDS) == 6
    assert len(atlas.POLYHEDRA) == 9
    assert len(atlas.CHAOS_REGIMES) == 3
    assert len(atlas.DOS_STEPS) == 4


def test_career_charts_counts():
    assert len(atlas.CAREER_STACK) == 15
    assert len(atlas.CAREER_WHEEL) == 14


def test_devpost_counts():
    assert len(atlas.DEVPOST_ROLES) == 9
    assert len(atlas.DEVPOST_TAGS) == 22
    assert len(atlas.DEVPOST_HACKATHONS) == 13


def test_ghost_trader_is_synthetic_paper():
    g = atlas.GHOST_TRADER
    assert g["mode"] == "PAPER"
    assert g["feed"] == "synthetic"
    assert g["trades"] == 76
    assert len(g["agents"]) == 6


def test_lanes_18():
    assert len(atlas.LANES) == 18


# ── Behaviour: search, lanes, O(1) lookup, determinism ──────────────

def test_search_finds_website():
    hits = atlas.search("remove.bg")
    assert any(h[1] == "remove.bg" for h in hits)


def test_search_finds_flagged_in_flagged_bucket():
    hits = atlas.search("sci-hub")
    assert hits and all("FLAGGED" in h[0] for h in hits)


def test_search_finds_pattern_and_tool():
    assert any("Coordinator" in h[1] for h in atlas.search("coordinator"))
    assert any(h[1] == "Darktrace" for h in atlas.search("darktrace"))


def test_search_no_hits():
    assert atlas.search("zzz-no-such-entry-zzz") == []


def test_o1_indexes():
    assert atlas.WEBSITE_INDEX["perplexity.ai"][0] == "perplexity.ai"
    assert atlas.PATTERN_INDEX["swarm"][0] == 9
    assert atlas.GLOSSARY_INDEX["rag"] == "RAG"
    assert atlas.CYBER_TOOL_INDEX["wiz"][1] == "Wiz"
    assert "gptq" in {t.lower() for t, _, _ in atlas.LIBRARY_SPINES}


def test_every_lane_renders():
    for key in atlas.LANES:
        text = atlas.lane_text(key)
        assert len(text) > 80, key


def test_counts_match_expected_table():
    counts = atlas.lane_counts()
    for key, expected in atlas.EXPECTED.items():
        assert counts[key] == expected, key


def test_all_checks_pass():
    checks = atlas.run_checks()
    assert all(ok for _n, _a, _e, ok in checks)
    assert len(checks) == len(atlas.EXPECTED) + 4


def test_receipt_is_deterministic():
    first = atlas.receipt()
    second = atlas.receipt()
    assert first == second
    assert len(first) == 64
    int(first, 16)  # valid hex


def test_cli_verify_exit_zero(capsys):
    assert atlas.main(["main.py", "verify"]) == 0
    out = capsys.readouterr().out
    assert "CHECKS:" in out and "RECEIPT sha256:" in out


def test_cli_unknown_lane_exit_2():
    assert atlas.main(["main.py", "lane", "nope"]) == 2
