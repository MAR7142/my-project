---
name: compare-to-scanner
description: After adding an effect, run the simulator and compare the result to the scanner and to the run before the effect.
---

1. Do one sim run for each phantom (Mn, Ni).
2. Use code to divide each tube's 8 values by its image 5 value,
   for both simulator and scanner.
3. Use code to find |sim - scanner| for every tube and image.
   Never compute these numbers yourself.
4. Report this table:
   | tube | max diff before | max diff after | below 0.01? |
5. Write how many sim runs were used so far (limit 20).
