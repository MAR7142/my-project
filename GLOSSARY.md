# Glossary

- **ground**: The deterministic simulator (sim/basic.py).
  Every number comes from it.
- **phantom**: A container with several tubes, scanned together.
  Two phantoms: Mn (MnCl) and Ni (NiCl).
- **tube**: One sample inside a phantom (Mn-1 to Mn-8,
  Ni-1 to Ni-5). Each tube has its own T1 and T2.
- **scan**: One MOLLI run on the real scanner. One scan per
  phantom: Mn = MID00052, Ni = MID00136. Gives 8 images.
- **sim run**: One call to the simulator on all tubes of one
  phantom (like one scan).
- **image 5**: The fifth image of the 8 (counting from 1).
- **scanner value**: The mean signal inside a tube's ROI in one
  image. 8 values per tube.
- **normalized value**: A value divided by the same tube's
  image 5 value. Used for both scanner and simulator.
- **T1, T2 (input)**: The true values of a tube, given to the
  simulator. T1 from IR-SE, T2 from MRF.
- **basic model**: sim/basic.py. The simulator the agent starts
  from and improves.
- **full lab model**: The complete lab notebook. The agent may
  not open it.
- **physical effect**: A change to the model that describes a
  real process in the scanner. A number tuned only to fit is
  not an effect.
