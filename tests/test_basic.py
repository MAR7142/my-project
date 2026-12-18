import numpy as np
from sim.basic import rot3


def test_rot3_180_flips_mz():
    # start: Mz = 1, no transverse magnetization
    Mx,My,Mz = 0,0,1
    # rotate 180 deg around x
    nx, ny, nz, a=1,0,0,np.pi
    Mx,My,Mz=rot3(Mx, My, Mz, nx, ny, nz, a)
    # SC3: Mz must be -1 within 1e-12  
    assert abs(Mz - (-1)) < 1e-12

