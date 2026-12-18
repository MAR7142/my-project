from pathlib import Path
from mcp.server.mcpserver import MCPServer
from sim.basic import load_reps, fast_sim

server = MCPServer("molli-sim")

SEQ_FILE = Path(__file__).resolve().parents[1] / "data" / "OpenMOLLI_26_06_TR_4_64_flip38.seq"


@server.tool()
def simulate(T1: list[float], T2: list[float]) -> list[list[float]]:
    """Run the basic MOLLI simulator for a list of tubes.
    T1, T2: one value per tube, in seconds.
    Returns 8 values per tube, divided by image 5."""
    reps = load_reps(SEQ_FILE)
    out = fast_sim(T1, T2, reps).real   # shape (8, N), imaginary part is 0
    out = out / out[4]                  # normalize to image 5
    return out.T.tolist()               # one list of 8 values per tube


if __name__ == "__main__":
    server.run()