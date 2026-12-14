import numpy as np
import MRzeroCore as mr0
# --- Sequence file (kept in data/, not in git) ---
SEQ_FILE = "data/OpenMOLLI_26_06_TR_4_64_flip38.seq"

# --- Sequence geometry ---
NX, NY, N_IMG = 256, 144, 8
TARGET_LINE, TARGET_SAMPLE = 72, 128   # k-space centre (line, sample)
INV_THRESHOLD = np.deg2rad(100)        # pulses above this angle are the inversion

# --- Read the sequence once ---
# Each repetition: [angle, phase, event times, ADC mask, ADC phase]
seq = mr0.Sequence.import_file(SEQ_FILE)
REPS = [[float(r.pulse.angle), float(r.pulse.phase),
         r.event_time.detach().cpu().numpy().astype(float).copy(),
         r.adc_usage.detach().cpu().numpy(),
         r.adc_phase.detach().cpu().numpy().astype(float)] for r in seq]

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

def fast_sim(T1, T2):
    """
    Signal at the k-space centre of each of the 8 images, shape (8, N).
    Basic model: ideal 180-deg inversion, one isochromat, B1 = 1.
    T1, T2 [s]: scalars or arrays of length N.
    """
    T1, T2 = [x[:, None] for x in np.broadcast_arrays(
        np.atleast_1d(T1).astype(float), np.atleast_1d(T2).astype(float))]
    df = np.zeros((1, 1))                       # no off-resonance
    shape = (T1.shape[0], 1)
    Mx, My, Mz = np.zeros(shape), np.zeros(shape), np.ones(shape)
    out = np.zeros((N_IMG, shape[0]), complex)
    adc_count = 0
    for ang, ph, et, adc, adcph in REPS:
        is_inv = ang > INV_THRESHOLD
        if is_inv:
            Mx, My, Mz = rot3(Mx, My, Mz, np.cos(ph), np.sin(ph), 0.0, np.pi)
        elif ang != 0:
            Mx, My, Mz = rot3(Mx, My, Mz, np.cos(ph), np.sin(ph), 0.0, ang)
        idx = np.nonzero(adc > 0)[0]
        target = None
        if idx.size:
            img, rem = divmod(adc_count, NX * NY)
            if img < N_IMG and rem // NX == TARGET_LINE:
                target = (img, idx[TARGET_SAMPLE])
            adc_count += idx.size
        if target is None:
            Mx, My, Mz = relax(Mx, My, Mz, et.sum(), T1, T2, df)
        else:
            img, j = target
            Mx, My, Mz = relax(Mx, My, Mz, et[:j + 1].sum(), T1, T2, df)
            out[img] = -(Mx + 1j * My).mean(axis=1) * np.exp(-1j * adcph[j])
            Mx, My, Mz = relax(Mx, My, Mz, et[j + 1:].sum(), T1, T2, df)
        if is_inv:                              # spoiler after the inversion
            Mx, My = Mx * 0, My * 0
    return out