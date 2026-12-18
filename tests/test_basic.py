import numpy as np
from sim.basic import rot3, relax, fast_sim

def make_small_reps():
    """Hand-built sequence: one inversion, then 73 lines of 256 ADC samples.
    Line 72 (0-based) is TARGET_LINE, so fast_sim records image 0."""
    n = 256
    # inversion: 180 deg, one 10 ms event, no ADC
    reps = [[np.pi, 0.0, np.array([0.01]), np.array([0]), np.array([0.0])]]
    for _ in range(73):
        # 10 deg pulse, 256 samples of 10 us each, all sampled
        reps.append([np.deg2rad(10), 0.0, np.full(n, 1e-5),
                     np.ones(n), np.zeros(n)])
    return reps


def test_rot3_180_flips_mz():
    # start: Mz = 1, no transverse magnetization
    Mx,My,Mz = 0,0,1
    # rotate 180 deg around x
    nx, ny, nz, a=1,0,0,np.pi
    Mx,My,Mz=rot3(Mx, My, Mz, nx, ny, nz, a)
    # SC3: Mz must be -1 within 1e-12  
    assert abs(Mz - (-1)) < 1e-12

def test_relax():
    Mx, My, Mz, dt, T1, T2, df= 1,1,0,0.734,0.734,0.063,0
    _,_,Mz_after=relax(Mx, My, Mz, dt, T1, T2, df)
    assert np.abs(Mz_after-(1-np.exp(-1)))<1e-6

def test_fast_sim_deterministic():
    reps = make_small_reps()
    out1 = fast_sim(0.734,0.063,reps)  # first run
    out2 = fast_sim(0.734,0.063,reps)   # second run, same input
    # guard: something was recorded
    assert np.any(out1)!=0 
    # SC2: identical, bit for bit
    assert np.array_equal(out1,out2)

