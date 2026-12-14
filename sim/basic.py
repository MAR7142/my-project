import numpy as np
def rot3(Mx, My, Mz, nx, ny, nz, a):
    """Right-handed rotation by angle a around the unit axis (nx, ny, nz)."""
    c, s = np.cos(a), np.sin(a)
    dot = nx * Mx + ny * My + nz * Mz
    return (Mx * c + (ny * Mz - nz * My) * s + nx * dot * (1 - c),
            My * c + (nz * Mx - nx * Mz) * s + ny * dot * (1 - c),
            Mz * c + (nx * My - ny * Mx) * s + nz * dot * (1 - c))

def relax(Mx, My, Mz, dt, T1, T2, df):
    """Free precession (off-resonance df) and T1/T2 relaxation for a time dt."""
    phi = 2 * np.pi * df * dt
    c, s = np.cos(phi), np.sin(phi)
    Mx, My = Mx * c - My * s, Mx * s + My * c
    E1, E2 = np.exp(-dt / T1), np.exp(-dt / T2)
    return Mx * E2, My * E2, 1 + (Mz - 1) * E1