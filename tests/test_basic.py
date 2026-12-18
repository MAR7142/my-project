import numpy as np
from sim.basic import rot3, relax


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





    