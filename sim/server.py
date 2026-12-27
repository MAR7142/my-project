from pathlib import Path
from mcp.server.mcpserver import MCPServer
from sim.basic import load_reps, fast_sim
import json
import os
import time

server = MCPServer("molli-sim")

SEQ_FILE = Path(__file__).resolve().parents[1] / "data" / "OpenMOLLI_26_06_TR_4_64_flip38.seq"
LOG = Path(os.environ.get("CALL_LOG") or Path(__file__).resolve().parents[1] / "runs" / "calls.jsonl")
LIMITS = {"T1_s": "0 < T1 <= 5", "T2_s": "0 < T2 <= T1", "tubes": "T1 and T2 same length, at least 1"}

def check_inputs(T1, T2):
    """Raise ValueError with a clear message if T1, T2 break LIMITS."""
    if len(T1) == 0 or len(T1) != len(T2):
        raise ValueError("T1 and T2 must have the same length, at least 1 tube")
    for t1, t2 in zip(T1, T2):
        if not 0 < t1 <= 5:
            raise ValueError(f"T1 = {t1} s is outside 0 < T1 <= 5 (seconds, not ms)")
        if not 0 < t2 <= t1:
            raise ValueError(f"T2 = {t2} s is outside 0 < T2 <= T1 = {t1}")

def reply(inputs, answer):
    """Write one line to the record (runs/calls.jsonl), then return the answer as JSON."""
    LOG.parent.mkdir(parents=True, exist_ok=True)
    with LOG.open("a", encoding="utf-8") as record:
        record.write(json.dumps({"time": time.strftime("%H:%M:%S"), "inputs": inputs, "answer": answer}) + "\n")
    return json.dumps(answer)

@server.tool()
def simulate(T1: list[float], T2: list[float]) -> str:
    """Run the basic MOLLI simulator ONCE for a list of tubes.
    T1, T2: one value per tube, in seconds. 0 < T1 <= 5, 0 < T2 <= T1.
    Returns 8 values per tube, divided by image 5, and the limits."""
    inputs = {"T1": T1, "T2": T2}
    try:
        check_inputs(T1, T2)
    except ValueError as err:            # a refused input comes back as text
        return reply(inputs, {"error": str(err)})
    reps = load_reps(SEQ_FILE)
    out = fast_sim(T1, T2, reps).real    # shape (8, N), imaginary part is 0
    out = out / out[4]                   # normalize to image 5
    return reply(inputs, {"values": out.T.tolist(), "limits": LIMITS})


if __name__ == "__main__":
    server.run()