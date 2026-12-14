import numpy as np
import torch
import MRzeroCore as mr0
from sim.basic import SEQ_FILE, INV_THRESHOLD, NX, NY, N_IMG, TARGET_LINE, TARGET_SAMPLE


def mr0_sim(T1, T2, inv_angle_deg=180.0):
    """MR-Zero signal at the k-space centre of each image, one voxel, no T2', B1 = 1."""
    seq_ref = mr0.Sequence.import_file(SEQ_FILE)
    for rep in seq_ref:
        if rep.pulse.angle > INV_THRESHOLD:                    # replace the HS1 with an ideal pulse
            rep.pulse.angle = torch.tensor(np.deg2rad(inv_angle_deg))
    data = mr0.CustomVoxelPhantom(pos=[[0., 0., 0.]], PD=1.0, T1=T1, T2=T2, T2dash=1e3,
                                  D=0.0, B0=0.0, B1=1.0, voxel_size=0.1, voxel_shape="box").build()
    graph = mr0.compute_graph(seq_ref, data, 5000, 1e-6)
    signal = mr0.execute_graph(graph, seq_ref, data)
    return signal[:, 0].reshape(N_IMG, NY, NX)[:, TARGET_LINE, TARGET_SAMPLE].numpy()