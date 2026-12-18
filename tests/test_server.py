import asyncio
from sim.server import server

def test_simulate_tool_is_registered():
    tools = asyncio.run(server.list_tools())
    names =  [t.name for t in tools]                    # list of all tool names
    assert "simulate" in names                       # "simulate" is in names
    tool = [t for t in tools if t.name == "simulate"][0]
    inputs = tool.input_schema["properties"]
    assert "T1" in inputs                       # "T1" is in inputs
    assert "T2" in inputs                       # "T2" is in inputs