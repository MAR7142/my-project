import asyncio
from sim.server import server
import json
import pytest
import sim.server

@pytest.fixture(autouse=True)
def keep_tests_out_of_the_record(tmp_path, monkeypatch):
    monkeypatch.setattr(sim.server, "LOG", tmp_path / "calls.jsonl")

def test_simulate_tool_is_registered():
    tools = asyncio.run(server.list_tools())
    names =  [t.name for t in tools]                    # list of all tool names
    assert "simulate" in names                       # "simulate" is in names
    tool = [t for t in tools if t.name == "simulate"][0]
    inputs = tool.input_schema["properties"]
    assert "T1" in inputs                       # "T1" is in inputs
    assert "T2" in inputs                       # "T2" is in inputs

def test_refused_input_comes_back_as_text():
    result = asyncio.run(server.call_tool("simulate", {"T1": [734.0], "T2": [63.0]}))
    out = json.loads(result.content[0].text)
    assert "error" in out    


@pytest.mark.skipif(not sim.server.SEQ_FILE.exists(), reason="no .seq file (data/ is not in git)")
def test_answer_has_values_and_limits():
    result = asyncio.run(server.call_tool("simulate", {"T1": [0.734], "T2": [0.063]}))
    out = json.loads(result.content[0].text)
    assert "values" in out and "limits" in out
    mn7 = [-0.1457486, 0.9113345, 0.9931734, 0.9995095, 1.0, 0.0195164, 0.9241292, 0.9941640]
    assert out["values"][0] == pytest.approx(mn7, abs=1e-6)    