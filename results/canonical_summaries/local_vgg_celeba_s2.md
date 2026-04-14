# Round Logs

✅ torch.compile enabled for EVAL (forward wrapper)  
\[B2\] multi-layer pass enabled: True  
\[B2\] Alternating order (one-pass):  
   1\. conv=features.40 | bn=features.41 | pool=features.43 | quota=None  
   2\. conv=features.37 | bn=features.38 | pool=features.43 | quota=None  
   3\. conv=features.34 | bn=features.35 | pool=features.43 | quota=None  
   4\. conv=features.30 | bn=features.31 | pool=features.33 | quota=None  
   5\. conv=features.27 | bn=features.28 | pool=features.33 | quota=None  
   6\. conv=features.24 | bn=features.25 | pool=features.33 | quota=None  
   7\. conv=features.20 | bn=features.21 | pool=features.23 | quota=None  
   8\. conv=features.17 | bn=features.18 | pool=features.23 | quota=None  
   9\. conv=features.14 | bn=features.15 | pool=features.23 | quota=None  
   10\. conv=features.10 | bn=features.11 | pool=features.13 | quota=None  
   11\. conv=features.7 | bn=features.8 | pool=features.13 | quota=None  
   12\. conv=features.3 | bn=features.4 | pool=features.6 | quota=None  
   13\. conv=features.0 | bn=features.1 | pool=features.6 | quota=None

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 350.98it/s\]

\[hb\] after baseline | \+56.6s elapsed

\[Build Eval Cache\]: 100%|██████████| 4000/4000 \[00:08\<00:00, 486.68it/s\]

\[active\] N\_eff=1024 (stratified=True, refresh\_every=150)

══════════════════════════════════════════════════════════════════════  
PASS 1 — features.40 (bn=features.41, pool=features.43)  
══════════════════════════════════════════════════════════════════════

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 351.98it/s\]  
\[Collect GAP\]: 6016it \[00:17, 351.58it/s\]

\[Setup\] GAP: X\_gap.shape=(6016, 512\)

\[Proximity Build\]: 100%|██████████| 130816/130816 \[00:01\<00:00, 80065.35it/s\]

\[prox\] distance stats (1 \- sim) over sampled pairs:  
  mean=0.7152  std=0.1179  median=0.7295  p90=0.8505  p99=0.9313  
  current top-sim=0.9791 (top-dist=0.0209)  
\[Setup\] Calibration (benefit magnitude): m\_floor=0.001953  
\[HB/20\]\[L1\] merges=20 | active=492 | last\_sim=0.8518  
\[BN/mini\] fired at L1 (iters≈2048) \[1/3\]  
\[HB/20\]\[L1\] merges=40 | active=472 | last\_sim=0.8221  
\[BN/mini\] fired at L1 (iters≈2048) \[2/3\]  
\[HB/20\]\[L1\] merges=60 | active=452 | last\_sim=0.8010  
\[BN/mini\] fired at L1 (iters≈2048) \[3/3\]  
\[HB/20\]\[L1\] merges=80 | active=432 | last\_sim=0.7985  
\[HC\]\[L1\] stop: sim=0.7481 \< 0.750  
\[REJECT\]\[L1\] none in top-32 passed gate. |S|=427  
\[HC\] Outcome: accepted\_merges=85 | survivors |S|=427  
\[surgery\] terminal: kept=427 channels; lin1.in\_features=20923

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 348.74it/s\]

══════════════════════════════════════════════════════════════════════  
PASS 2 — features.37 (bn=features.38, pool=features.43)  
══════════════════════════════════════════════════════════════════════

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 350.88it/s\]  
\[Collect GAP\]: 6016it \[00:17, 349.68it/s\]

\[Setup\] GAP: X\_gap.shape=(6016, 427\)

\[Proximity Build\]: 100%|██████████| 90951/90951 \[00:01\<00:00, 79646.70it/s\]

\[prox\] distance stats (1 \- sim) over sampled pairs:  
  mean=0.7130  std=0.1004  median=0.7192  p90=0.8355  p99=0.9234  
  current top-sim=0.8064 (top-dist=0.1936)  
\[Setup\] Calibration (benefit magnitude): m\_floor=0.014844  
\[HC\]\[L2\] stop: sim=0.7358 \< 0.750  
\[REJECT\]\[L2\] none in top-32 passed gate. |S|=427  
\[HC\] Outcome: accepted\_merges=0 | survivors |S|=427  
\[surgery\] internal: kept=427 at features.37; sliced fan-in of features.40 to Cin=427

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 350.20it/s\]

══════════════════════════════════════════════════════════════════════  
PASS 3 — features.34 (bn=features.35, pool=features.43)  
══════════════════════════════════════════════════════════════════════

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 350.31it/s\]  
\[Collect GAP\]: 6016it \[00:16, 354.96it/s\]

\[Setup\] GAP: X\_gap.shape=(6016, 427\)

\[Proximity Build\]: 100%|██████████| 90951/90951 \[00:01\<00:00, 79166.67it/s\]

\[prox\] distance stats (1 \- sim) over sampled pairs:  
  mean=0.6931  std=0.1107  median=0.6984  p90=0.8304  p99=0.9162  
  current top-sim=0.8366 (top-dist=0.1634)  
\[Setup\] Calibration (benefit magnitude): m\_floor=0.011719  
\[HC\]\[L3\] stop: sim=0.7471 \< 0.750  
\[REJECT\]\[L3\] none in top-32 passed gate. |S|=424  
\[HC\] Outcome: accepted\_merges=3 | survivors |S|=424  
\[surgery\] internal: kept=424 at features.34; sliced fan-in of features.37 to Cin=424

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 349.69it/s\]

══════════════════════════════════════════════════════════════════════  
PASS 4 — features.30 (bn=features.31, pool=features.33)  
══════════════════════════════════════════════════════════════════════

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 350.71it/s\]  
\[Collect GAP\]: 6016it \[00:17, 352.70it/s\]

\[Setup\] GAP: X\_gap.shape=(6016, 512\)

\[Proximity Build\]: 100%|██████████| 130816/130816 \[00:01\<00:00, 80507.94it/s\]

\[prox\] distance stats (1 \- sim) over sampled pairs:  
  mean=0.1496  std=0.1140  median=0.1302  p90=0.2152  p99=1.0000  
  current top-sim=0.9742 (top-dist=0.0258)  
\[Setup\] Calibration (benefit magnitude): m\_floor=0.019531  
\[HB/20\]\[L4\] merges=20 | active=492 | last\_sim=0.9783  
\[BN/mini\] fired at L4 (iters≈2048) \[1/3\]  
\[HB/20\]\[L4\] merges=40 | active=472 | last\_sim=0.9692  
\[BN/mini\] fired at L4 (iters≈2048) \[2/3\]  
\[HB/20\]\[L4\] merges=60 | active=452 | last\_sim=0.9689  
\[BN/mini\] fired at L4 (iters≈2048) \[3/3\]  
\[HB/20\]\[L4\] merges=80 | active=432 | last\_sim=0.9635  
\[HB/20\]\[L4\] merges=100 | active=412 | last\_sim=0.9628  
\[HB/20\]\[L4\] merges=120 | active=392 | last\_sim=0.9683  
\[HB/20\]\[L4\] merges=140 | active=372 | last\_sim=0.9593  
\[HB/20\]\[L4\] merges=160 | active=352 | last\_sim=0.9584  
🛑 \[Safety Brake\] Triggered at step 175\. Drop 0.0601 \> 0.02  
   Stopping early to save time.  
\[HC\] Outcome: accepted\_merges=175 | survivors |S|=337  
\[surgery\] internal: kept=337 at features.30; sliced fan-in of features.34 to Cin=337

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 349.92it/s\]

══════════════════════════════════════════════════════════════════════  
PASS 5 — features.27 (bn=features.28, pool=features.33)  
══════════════════════════════════════════════════════════════════════

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 349.30it/s\]  
\[Collect GAP\]: 6016it \[00:17, 352.70it/s\]

\[Setup\] GAP: X\_gap.shape=(6016, 337\)

\[Proximity Build\]: 100%|██████████| 56616/56616 \[00:00\<00:00, 80903.42it/s\]

\[prox\] distance stats (1 \- sim) over sampled pairs:  
  mean=0.1890  std=0.1954  median=0.1376  p90=0.2355  p99=1.0000  
  current top-sim=0.9732 (top-dist=0.0268)  
\[Setup\] Calibration (benefit magnitude): m\_floor=0.011719  
\[HB/20\]\[L5\] merges=20 | active=317 | last\_sim=0.9612  
\[BN/mini\] fired at L5 (iters≈2048) \[1/3\]  
🛑 \[Safety Brake\] Triggered at step 25\. Drop 0.3589 \> 0.02  
   Stopping early to save time.  
\[HC\] Outcome: accepted\_merges=25 | survivors |S|=312  
\[surgery\] internal: kept=312 at features.27; sliced fan-in of features.30 to Cin=312

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 354.59it/s\]

⚠️ \[Retry\] Layer attempt failed: Layer Drop 0.0119 \> 0.0100 (Budget Sharing)  
   Rolling back and retrying with fewer merges... (3 attempts left)  
   Merges reduced: 25 \-\> 20\. Survivors: 317  
\[surgery\] internal: kept=317 at features.27; sliced fan-in of features.30 to Cin=317

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:55\<00:00, 354.82it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0282 \> 0.02 (ref: 0.9793)  
   Rolling back and retrying with fewer merges... (2 attempts left)  
   Merges reduced: 20 \-\> 16\. Survivors: 321  
\[surgery\] internal: kept=321 at features.27; sliced fan-in of features.30 to Cin=321

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 354.05it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0275 \> 0.02 (ref: 0.9793)  
   Rolling back and retrying with fewer merges... (1 attempts left)  
   Merges reduced: 16 \-\> 12\. Survivors: 325  
\[surgery\] internal: kept=325 at features.27; sliced fan-in of features.30 to Cin=325

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 353.84it/s\]

❌ \[Retry\] All attempts failed. Reverting to original layer state.

\[Global Guard\] Layer exceeded global rails even after internal soft-rollback; Hard Revert.  
  Layer: features.27  
  Overall drop vs baseline: 0.0253 (max 0.0200)  
  Max per-class drop vs baseline: 0.0314 (max 0.0600)

══════════════════════════════════════════════════════════════════════  
PASS 6 — features.24 (bn=features.25, pool=features.33)  
══════════════════════════════════════════════════════════════════════

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 350.42it/s\]  
\[Collect GAP\]: 6016it \[00:17, 353.76it/s\]

\[Setup\] GAP: X\_gap.shape=(6016, 337\)

\[Proximity Build\]: 100%|██████████| 56616/56616 \[00:00\<00:00, 81184.41it/s\]

\[prox\] distance stats (1 \- sim) over sampled pairs:  
  mean=0.1890  std=0.1954  median=0.1376  p90=0.2355  p99=1.0000  
  current top-sim=0.9732 (top-dist=0.0268)  
\[Setup\] Calibration (benefit magnitude): m\_floor=0.015625  
\[HB/20\]\[L6\] merges=20 | active=317 | last\_sim=0.9569  
\[BN/mini\] fired at L6 (iters≈2048) \[1/3\]  
🛑 \[Safety Brake\] Triggered at step 25\. Drop 0.0383 \> 0.02  
   Stopping early to save time.  
\[HC\] Outcome: accepted\_merges=25 | survivors |S|=312  
\[surgery\] internal: kept=312 at features.24; sliced fan-in of features.27 to Cin=312

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:55\<00:00, 355.61it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0391 \> 0.02 (ref: 0.9793)  
   Rolling back and retrying with fewer merges... (3 attempts left)  
   Merges reduced: 25 \-\> 20\. Survivors: 317  
\[surgery\] internal: kept=317 at features.24; sliced fan-in of features.27 to Cin=317

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 353.56it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0605 \> 0.02 (ref: 0.9793)  
   Rolling back and retrying with fewer merges... (2 attempts left)  
   Merges reduced: 20 \-\> 16\. Survivors: 321  
\[surgery\] internal: kept=321 at features.24; sliced fan-in of features.27 to Cin=321

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 354.09it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0656 \> 0.02 (ref: 0.9793)  
   Rolling back and retrying with fewer merges... (1 attempts left)  
   Merges reduced: 16 \-\> 12\. Survivors: 325  
\[surgery\] internal: kept=325 at features.24; sliced fan-in of features.27 to Cin=325

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 352.39it/s\]

❌ \[Retry\] All attempts failed. Reverting to original layer state.

\[Global Guard\] Layer exceeded global rails even after internal soft-rollback; Hard Revert.  
  Layer: features.24  
  Overall drop vs baseline: 0.0564 (max 0.0200)  
  Max per-class drop vs baseline: 0.1031 (max 0.0600)

══════════════════════════════════════════════════════════════════════  
PASS 7 — features.20 (bn=features.21, pool=features.23)  
══════════════════════════════════════════════════════════════════════

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 350.45it/s\]  
\[Collect GAP\]: 6016it \[00:16, 368.85it/s\]

\[Setup\] GAP: X\_gap.shape=(6016, 256\)

\[Proximity Build\]: 100%|██████████| 32640/32640 \[00:00\<00:00, 80293.39it/s\]

\[prox\] distance stats (1 \- sim) over sampled pairs:  
  mean=0.0441  std=0.0390  median=0.0375  p90=0.0687  p99=0.1168  
  current top-sim=0.9947 (top-dist=0.0053)  
\[Setup\] Calibration (benefit magnitude): m\_floor=0.039062  
\[HB/20\]\[L7\] merges=20 | active=236 | last\_sim=0.9879  
\[BN/mini\] fired at L7 (iters≈2048) \[1/3\]  
\[HB/20\]\[L7\] merges=40 | active=216 | last\_sim=0.9876  
\[BN/mini\] fired at L7 (iters≈2048) \[2/3\]  
\[Tail\]\[L7\] entering last \~15% merges: ratio\_min→0.800  
\[HB/20\]\[L7\] merges=60 | active=196 | last\_sim=0.9851  
\[STOP\]\[L7\] floor reached: |S|=192 \<= 192  
\[HC\] Outcome: accepted\_merges=64 | survivors |S|=192  
\[surgery\] internal: kept=192 at features.20; sliced fan-in of features.24 to Cin=192

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 353.24it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0947 \> 0.02 (ref: 0.9793)  
   Rolling back and retrying with fewer merges... (3 attempts left)  
   Merges reduced: 64 \-\> 51\. Survivors: 205  
\[surgery\] internal: kept=205 at features.20; sliced fan-in of features.24 to Cin=205

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:57\<00:00, 348.34it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0751 \> 0.02 (ref: 0.9793)  
   Rolling back and retrying with fewer merges... (2 attempts left)  
   Merges reduced: 51 \-\> 40\. Survivors: 216  
\[surgery\] internal: kept=216 at features.20; sliced fan-in of features.24 to Cin=216

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 351.43it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0375 \> 0.02 (ref: 0.9793)  
   Rolling back and retrying with fewer merges... (1 attempts left)  
   Merges reduced: 40 \-\> 32\. Survivors: 224  
\[surgery\] internal: kept=224 at features.20; sliced fan-in of features.24 to Cin=224

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 349.38it/s\]

❌ \[Retry\] All attempts failed. Reverting to original layer state.

\[Global Guard\] Layer exceeded global rails even after internal soft-rollback; Hard Revert.  
  Layer: features.20  
  Overall drop vs baseline: 0.0415 (max 0.0200)  
  Max per-class drop vs baseline: 0.1083 (max 0.0600)

══════════════════════════════════════════════════════════════════════  
PASS 8 — features.17 (bn=features.18, pool=features.23)  
══════════════════════════════════════════════════════════════════════

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 352.65it/s\]  
\[Collect GAP\]: 6016it \[00:16, 370.88it/s\]

\[Setup\] GAP: X\_gap.shape=(6016, 256\)

\[Proximity Build\]: 100%|██████████| 32640/32640 \[00:00\<00:00, 80742.99it/s\]

\[prox\] distance stats (1 \- sim) over sampled pairs:  
  mean=0.0441  std=0.0390  median=0.0375  p90=0.0687  p99=0.1168  
  current top-sim=0.9947 (top-dist=0.0053)  
\[Setup\] Calibration (benefit magnitude): m\_floor=0.054688  
\[HB/20\]\[L8\] merges=20 | active=236 | last\_sim=0.9907  
\[BN/mini\] fired at L8 (iters≈2048) \[1/3\]  
\[HB/20\]\[L8\] merges=40 | active=216 | last\_sim=0.9884  
\[BN/mini\] fired at L8 (iters≈2048) \[2/3\]  
\[Tail\]\[L8\] entering last \~15% merges: ratio\_min→0.800  
\[HB/20\]\[L8\] merges=60 | active=196 | last\_sim=0.9896  
\[STOP\]\[L8\] floor reached: |S|=192 \<= 192  
\[HC\] Outcome: accepted\_merges=64 | survivors |S|=192  
\[surgery\] internal: kept=192 at features.17; sliced fan-in of features.20 to Cin=192

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 352.97it/s\]

══════════════════════════════════════════════════════════════════════  
PASS 9 — features.14 (bn=features.15, pool=features.23)  
══════════════════════════════════════════════════════════════════════

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:55\<00:00, 355.41it/s\]  
\[Collect GAP\]: 6016it \[00:16, 370.83it/s\]

\[Setup\] GAP: X\_gap.shape=(6016, 256\)

\[Proximity Build\]: 100%|██████████| 32640/32640 \[00:00\<00:00, 80065.64it/s\]

\[prox\] distance stats (1 \- sim) over sampled pairs:  
  mean=0.0407  std=0.0401  median=0.0349  p90=0.0630  p99=0.1056  
  current top-sim=0.9968 (top-dist=0.0032)  
\[Setup\] Calibration (benefit magnitude): m\_floor=0.038281  
\[HB/20\]\[L9\] merges=20 | active=236 | last\_sim=0.9924  
\[BN/mini\] fired at L9 (iters≈2048) \[1/3\]  
\[HB/20\]\[L9\] merges=40 | active=216 | last\_sim=0.9897  
\[BN/mini\] fired at L9 (iters≈2048) \[2/3\]  
\[Tail\]\[L9\] entering last \~15% merges: ratio\_min→0.800  
\[HB/20\]\[L9\] merges=60 | active=196 | last\_sim=0.9935  
\[STOP\]\[L9\] floor reached: |S|=192 \<= 192  
\[HC\] Outcome: accepted\_merges=64 | survivors |S|=192  
\[surgery\] internal: kept=192 at features.14; sliced fan-in of features.17 to Cin=192

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 354.40it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0309 \> 0.02 (ref: 0.9793)  
   Rolling back and retrying with fewer merges... (3 attempts left)  
   Merges reduced: 64 \-\> 51\. Survivors: 205  
\[surgery\] internal: kept=205 at features.14; sliced fan-in of features.17 to Cin=205

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 353.09it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0222 \> 0.02 (ref: 0.9793)  
   Rolling back and retrying with fewer merges... (2 attempts left)  
   Merges reduced: 51 \-\> 40\. Survivors: 216  
\[surgery\] internal: kept=216 at features.14; sliced fan-in of features.17 to Cin=216

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 353.74it/s\]

══════════════════════════════════════════════════════════════════════  
PASS 10 — features.10 (bn=features.11, pool=features.13)  
══════════════════════════════════════════════════════════════════════

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 350.62it/s\]  
\[Collect GAP\]: 6016it \[00:15, 385.18it/s\]

\[Setup\] GAP: X\_gap.shape=(6016, 128\)

\[Proximity Build\]: 100%|██████████| 8128/8128 \[00:00\<00:00, 79692.05it/s\]

\[prox\] distance stats (1 \- sim) over sampled pairs:  
  mean=0.1145  std=0.2577  median=0.0321  p90=0.1409  p99=1.0000  
  current top-sim=0.9976 (top-dist=0.0024)  
\[Setup\] Calibration (benefit magnitude): m\_floor=0.042969  
\[Tail\]\[L10\] entering last \~15% merges: ratio\_min→0.800  
\[STOP\]\[L10\] floor reached: |S|=112 \<= 112  
\[HC\] Outcome: accepted\_merges=16 | survivors |S|=112  
\[surgery\] internal: kept=112 at features.10; sliced fan-in of features.14 to Cin=112

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 353.45it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0291 \> 0.02 (ref: 0.9793)  
   Rolling back and retrying with fewer merges... (3 attempts left)  
   Merges reduced: 16 \-\> 12\. Survivors: 116  
\[surgery\] internal: kept=116 at features.10; sliced fan-in of features.14 to Cin=116

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 351.67it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0343 \> 0.02 (ref: 0.9793)  
   Rolling back and retrying with fewer merges... (2 attempts left)  
   Merges reduced: 12 \-\> 9\. Survivors: 119  
\[surgery\] internal: kept=119 at features.10; sliced fan-in of features.14 to Cin=119

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 350.83it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0252 \> 0.02 (ref: 0.9793)  
   Rolling back and retrying with fewer merges... (1 attempts left)  
   Merges reduced: 9 \-\> 7\. Survivors: 121  
\[surgery\] internal: kept=121 at features.10; sliced fan-in of features.14 to Cin=121

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:57\<00:00, 348.11it/s\]

❌ \[Retry\] All attempts failed. Reverting to original layer state.

\[Global Guard\] Layer exceeded global rails even after internal soft-rollback; Hard Revert.  
  Layer: features.10  
  Overall drop vs baseline: 0.0216 (max 0.0200)  
  Max per-class drop vs baseline: 0.0319 (max 0.0600)

══════════════════════════════════════════════════════════════════════  
PASS 11 — features.7 (bn=features.8, pool=features.13)  
══════════════════════════════════════════════════════════════════════

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 349.63it/s\]  
\[Collect GAP\]: 6016it \[00:15, 391.89it/s\]

\[Setup\] GAP: X\_gap.shape=(6016, 128\)

\[Proximity Build\]: 100%|██████████| 8128/8128 \[00:00\<00:00, 77167.18it/s\]

\[prox\] distance stats (1 \- sim) over sampled pairs:  
  mean=0.1145  std=0.2577  median=0.0321  p90=0.1409  p99=1.0000  
  current top-sim=0.9976 (top-dist=0.0024)  
\[Setup\] Calibration (benefit magnitude): m\_floor=0.066406  
\[Tail\]\[L11\] entering last \~15% merges: ratio\_min→0.800  
\[STOP\]\[L11\] floor reached: |S|=112 \<= 112  
\[HC\] Outcome: accepted\_merges=16 | survivors |S|=112  
\[surgery\] internal: kept=112 at features.7; sliced fan-in of features.10 to Cin=112

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:55\<00:00, 354.85it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0272 \> 0.02 (ref: 0.9793)  
   Rolling back and retrying with fewer merges... (3 attempts left)  
   Merges reduced: 16 \-\> 12\. Survivors: 116  
\[surgery\] internal: kept=116 at features.7; sliced fan-in of features.10 to Cin=116

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 351.08it/s\]

══════════════════════════════════════════════════════════════════════  
PASS 12 — features.3 (bn=features.4, pool=features.6)  
══════════════════════════════════════════════════════════════════════

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 350.61it/s\]  
\[Collect GAP\]: 6016it \[00:14, 408.86it/s\]

\[Setup\] GAP: X\_gap.shape=(6016, 64\)

\[Proximity Build\]: 100%|██████████| 2016/2016 \[00:00\<00:00, 79046.08it/s\]

\[prox\] distance stats (1 \- sim) over sampled pairs:  
  mean=0.2067  std=0.2622  median=0.0891  p90=0.5682  p99=1.0000  
  current top-sim=0.9996 (top-dist=0.0004)  
\[Setup\] Calibration (benefit magnitude): m\_floor=0.061719  
\[Tail\]\[L12\] entering last \~15% merges: ratio\_min→0.800  
\[STOP\]\[L12\] floor reached: |S|=60 \<= 60  
\[HC\] Outcome: accepted\_merges=4 | survivors |S|=60  
\[surgery\] internal: kept=60 at features.3; sliced fan-in of features.7 to Cin=60

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 351.91it/s\]

══════════════════════════════════════════════════════════════════════  
PASS 13 — features.0 (bn=features.1, pool=features.6)  
══════════════════════════════════════════════════════════════════════

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 349.67it/s\]  
\[Collect GAP\]: 6016it \[00:14, 419.71it/s\]

\[Setup\] GAP: X\_gap.shape=(6016, 60\)

\[Proximity Build\]: 100%|██████████| 1770/1770 \[00:00\<00:00, 78995.50it/s\]

\[prox\] distance stats (1 \- sim) over sampled pairs:  
  mean=0.2182  std=0.2667  median=0.0964  p90=0.5899  p99=1.0000  
  current top-sim=0.9996 (top-dist=0.0004)  
\[Setup\] Calibration (benefit magnitude): m\_floor=0.014844  
\[STOP\]\[L13\] floor reached: |S|=60 \<= 60  
\[HC\] Outcome: accepted\_merges=0 | survivors |S|=60  
\[surgery\] internal: kept=60 at features.0; sliced fan-in of features.3 to Cin=60

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 352.39it/s\]  
\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:54\<00:00, 362.57it/s\]

✅ Phase-3 run complete.

# Post Pruning 

══════════════════════════════════════════════════════════════════════  
BASELINE — BEFORE PRUNING  
══════════════════════════════════════════════════════════════════════  
Model                          VGG16-BN (eval compiled: ✅)  
Dataset (VAL size)             19,867  
Top-1 Accuracy                 97.93%  
──────────────────────────────────────────────────────────────────────  
Per-class Accuracy:  
  • class 0: 98.51%  
  • class 1: 97.15%  
──────────────────────────────────────────────────────────────────────

══════════════════════════════════════════════════════════════════════  
PASS 1 — features.40  
══════════════════════════════════════════════════════════════════════  
\[Eval Top1\]: 97.50%  
\[Setup\] GAP: X\_gap.shape=(≈6000, 512\)  
Kept/Pruned: 427 / 85  
Merges accepted: 85

══════════════════════════════════════════════════════════════════════  
L1 — CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Accuracy (Top-1)               97.50%  (Δ vs base: \-0.43 pp)  
──────────────────────────────────────────────────────────────────────  
Per-class Accuracy (Δ vs base):  
Class       Acc           Δ vs base       
────────────────────────────────────────  
class 0     98.71%        \+0.20 pp      
class 1     95.86%        \-1.29 pp    

Pruning (this layer)  
Metric          Before → After                Δ             %           
──────────────────────────────────────────────────────────────────────  
OutCh           512 → 427                      \-85           16.60%  
Conv FLOPs\*     115,605,504 → 96,413,184   \-19,192,320    
Linear1 FLOPs\*  102,760,448 → 85,700,608   \-17,059,840    
Params total    134,277,186 → 116,825,411  \-17,451,775  

Cumulative (up to L1 )  
Metric        Count                       %           
──────────────────────────────────────────────────────────────────────  
Channels      85 / 512                      16.60%  
──────────────────────────────────────────────────────────────────────

══════════════════════════════════════════════════════════════════════  
PASS 2 — features.37  
══════════════════════════════════════════════════════════════════════  
\[Eval Top1\]: 97.60%  
\[Setup\] GAP: X\_gap.shape=(≈6000, 512\)  
Kept/Pruned: 427 / 85  
Merges accepted: 0

══════════════════════════════════════════════════════════════════════  
L2 — CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Accuracy (Top-1)               97.60%  (Δ vs base: \-0.33 pp)  
──────────────────────────────────────────────────────────────────────  
Per-class Accuracy (Δ vs base):  
Class       Acc           Δ vs base       
────────────────────────────────────────  
class 0     98.21%        \-0.30 pp      
class 1     96.78%        \-0.37 pp    

Pruning (this layer)  
Metric          Before → After                Δ             %           
──────────────────────────────────────────────────────────────────────  
OutCh           512 → 427                      \-85           16.60%  
Conv FLOPs\*     115,605,504 → 96,413,184   \-19,192,320    
Linear1 FLOPs\*  85,700,608 → 85,700,608   0              
Params total    116,825,411 → 116,106,821  \-718,590     

Cumulative (up to L2 )  
Metric        Count                       %           
──────────────────────────────────────────────────────────────────────  
Channels      170 / 1024                     16.60%  
──────────────────────────────────────────────────────────────────────

══════════════════════════════════════════════════════════════════════  
PASS 3 — features.34  
══════════════════════════════════════════════════════════════════════  
\[Eval Top1\]: 97.51%  
\[Setup\] GAP: X\_gap.shape=(≈6000, 512\)  
Kept/Pruned: 424 / 88  
Merges accepted: 3

══════════════════════════════════════════════════════════════════════  
L3 — CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Accuracy (Top-1)               97.51%  (Δ vs base: \-0.42 pp)  
──────────────────────────────────────────────────────────────────────  
Per-class Accuracy (Δ vs base):  
Class       Acc           Δ vs base       
────────────────────────────────────────  
class 0     98.06%        \-0.45 pp      
class 1     96.77%        \-0.38 pp    

Pruning (this layer)  
Metric          Before → After                Δ             %           
──────────────────────────────────────────────────────────────────────  
OutCh           512 → 424                      \-88           17.19%  
Conv FLOPs\*     115,605,504 → 95,735,808   \-19,869,696    
Linear1 FLOPs\*  85,700,608 → 85,700,608   0              
Params total    116,106,821 → 115,362,869  \-743,952     

Cumulative (up to L3 )  
Metric        Count                       %           
──────────────────────────────────────────────────────────────────────  
Channels      258 / 1536                     16.80%  
──────────────────────────────────────────────────────────────────────

══════════════════════════════════════════════════════════════════════  
PASS 4 — features.30  
══════════════════════════════════════════════════════════════════════  
\[Eval Top1\]: 97.23%  
\[Setup\] GAP: X\_gap.shape=(≈6000, 512\)  
Kept/Pruned: 337 / 175  
Merges accepted: 175

══════════════════════════════════════════════════════════════════════  
L4 — CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Accuracy (Top-1)               97.23%  (Δ vs base: \-0.70 pp)  
──────────────────────────────────────────────────────────────────────  
Per-class Accuracy (Δ vs base):  
Class       Acc           Δ vs base       
────────────────────────────────────────  
class 0     97.52%        \-0.99 pp      
class 1     96.83%        \-0.32 pp    

Pruning (this layer)  
Metric          Before → After                Δ             %           
──────────────────────────────────────────────────────────────────────  
OutCh           512 → 337                      \-175          34.18%  
Conv FLOPs\*     462,422,016 → 304,367,616  \-158,054,400   
Linear1 FLOPs\*  85,700,608 → 85,700,608   0              
Params total    115,362,869 → 113,888,144  \-1,474,725   

Cumulative (up to L4 )  
Metric        Count                       %           
──────────────────────────────────────────────────────────────────────  
Channels      433 / 2048                     21.14%  
──────────────────────────────────────────────────────────────────────

══════════════════════════════════════════════════════════════════════  
PASS 8 — features.17  
══════════════════════════════════════════════════════════════════════  
\[Eval Top1\]: 96.81%  
\[Setup\] GAP: X\_gap.shape=(≈6000, 256\)  
Kept/Pruned: 192 / 64  
Merges accepted: 64

══════════════════════════════════════════════════════════════════════  
L8 — CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Accuracy (Top-1)               96.81%  (Δ vs base: \-1.12 pp)  
──────────────────────────────────────────────────────────────────────  
Per-class Accuracy (Δ vs base):  
Class       Acc           Δ vs base       
────────────────────────────────────────  
class 0     96.70%        \-1.81 pp      
class 1     96.96%        \-0.19 pp    

Pruning (this layer)  
Metric          Before → After                Δ             %           
──────────────────────────────────────────────────────────────────────  
OutCh           256 → 192                      \-64           25.00%  
Conv FLOPs\*     462,422,016 → 346,816,512  \-115,605,504   
Linear1 FLOPs\*  85,700,608 → 85,700,608   0              
Params total    113,888,144 → 113,593,040  \-295,104     

Cumulative (up to L8 )  
Metric        Count                       %           
──────────────────────────────────────────────────────────────────────  
Channels      497 / 2304                     21.57%  
──────────────────────────────────────────────────────────────────────

══════════════════════════════════════════════════════════════════════  
PASS 9 — features.14  
══════════════════════════════════════════════════════════════════════  
\[Eval Top1\]: 96.29%  
\[Setup\] GAP: X\_gap.shape=(≈6000, 256\)  
Kept/Pruned: 216 / 40  
Merges accepted: 40

══════════════════════════════════════════════════════════════════════  
L9 — CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Accuracy (Top-1)               96.29%  (Δ vs base: \-1.65 pp)  
──────────────────────────────────────────────────────────────────────  
Per-class Accuracy (Δ vs base):  
Class       Acc           Δ vs base       
────────────────────────────────────────  
class 0     97.97%        \-0.54 pp      
class 1     94.02%        \-3.13 pp    

Pruning (this layer)  
Metric          Before → After                Δ             %           
──────────────────────────────────────────────────────────────────────  
OutCh           256 → 216                      \-40           15.62%  
Conv FLOPs\*     231,211,008 → 195,084,288  \-36,126,720    
Linear1 FLOPs\*  85,700,608 → 85,700,608   0              
Params total    113,593,040 → 113,477,720  \-115,320     

Cumulative (up to L9 )  
Metric        Count                       %           
──────────────────────────────────────────────────────────────────────  
Channels      537 / 2560                     20.98%  
──────────────────────────────────────────────────────────────────────

══════════════════════════════════════════════════════════════════════  
PASS 11 — features.7  
══════════════════════════════════════════════════════════════════════  
\[Eval Top1\]: 96.21%  
\[Setup\] GAP: X\_gap.shape=(≈6000, 128\)  
Kept/Pruned: 116 / 12  
Merges accepted: 12

══════════════════════════════════════════════════════════════════════  
L11 — CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Accuracy (Top-1)               96.21%  (Δ vs base: \-1.72 pp)  
──────────────────────────────────────────────────────────────────────  
Per-class Accuracy (Δ vs base):  
Class       Acc           Δ vs base       
────────────────────────────────────────  
class 0     97.69%        \-0.82 pp      
class 1     94.22%        \-2.93 pp    

Pruning (this layer)  
Metric          Before → After                Δ             %           
──────────────────────────────────────────────────────────────────────  
OutCh           128 → 116                      \-12           9.38%  
Conv FLOPs\*     231,211,008 → 209,534,976  \-21,676,032    
Linear1 FLOPs\*  85,700,608 → 85,700,608   0              
Params total    113,477,720 → 113,456,948  \-20,772      

Cumulative (up to L11 )  
Metric        Count                       %           
──────────────────────────────────────────────────────────────────────  
Channels      549 / 2688                     20.42%  
──────────────────────────────────────────────────────────────────────

══════════════════════════════════════════════════════════════════════  
PASS 12 — features.3  
══════════════════════════════════════════════════════════════════════  
\[Eval Top1\]: 96.06%  
\[Setup\] GAP: X\_gap.shape=(≈6000, 64\)  
Kept/Pruned: 60 / 4  
Merges accepted: 4

══════════════════════════════════════════════════════════════════════  
L12 — CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Accuracy (Top-1)               96.06%  (Δ vs base: \-1.87 pp)  
──────────────────────────────────────────────────────────────────────  
Per-class Accuracy (Δ vs base):  
Class       Acc           Δ vs base       
────────────────────────────────────────  
class 0     96.69%        \-1.82 pp      
class 1     95.21%        \-1.94 pp    

Pruning (this layer)  
Metric          Before → After                Δ             %           
──────────────────────────────────────────────────────────────────────  
OutCh           64 → 60                       \-4            6.25%  
Conv FLOPs\*     462,422,016 → 433,520,640  \-28,901,376    
Linear1 FLOPs\*  85,700,608 → 85,700,608   0              
Params total    113,456,948 → 113,450,456  \-6,492       

Cumulative (up to L12 )  
Metric        Count                       %           
──────────────────────────────────────────────────────────────────────  
Channels      553 / 2752                     20.09%  
──────────────────────────────────────────────────────────────────────

══════════════════════════════════════════════════════════════════════  
PASS 13 — features.0  
══════════════════════════════════════════════════════════════════════  
\[Eval Top1\]: 96.30%  
\[Setup\] GAP: X\_gap.shape=(≈6000, 64\)  
Kept/Pruned: 60 / 4  
Merges accepted: 0

══════════════════════════════════════════════════════════════════════  
L13 — CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Accuracy (Top-1)               96.30%  (Δ vs base: \-1.63 pp)  
──────────────────────────────────────────────────────────────────────  
Per-class Accuracy (Δ vs base):  
Class       Acc           Δ vs base       
────────────────────────────────────────  
class 0     96.06%        \-2.45 pp      
class 1     96.62%        \-0.53 pp    

Pruning (this layer)  
Metric          Before → After                Δ             %           
──────────────────────────────────────────────────────────────────────  
OutCh           64 → 60                       \-4            6.25%  
Conv FLOPs\*     21,676,032 → 20,321,280   \-1,354,752     
Linear1 FLOPs\*  85,700,608 → 85,700,608   0              
Params total    113,450,456 → 113,448,176  \-2,280       

Cumulative (up to L13 )  
Metric        Count                       %           
──────────────────────────────────────────────────────────────────────  
Channels      557 / 2816                     19.78%  
──────────────────────────────────────────────────────────────────────

══════════════════════════════════════════════════════════════════════  
FINAL — AFTER PRUNING  
══════════════════════════════════════════════════════════════════════  
Top-1 Accuracy: 96.45%  
Per-class:  
  • class 0: 96.08%  
  • class 1: 96.95%  
──────────────────────────────────────────────────────────────────────  
ACCURACY TRAJECTORY  
Stage           Top-1       Δ vs Base     Δ vs Prev     
────────────────────────────────────────────────────────────  
Baseline        97.93%     \+0.00 pp      —           
After features.40 97.50%     \-0.43 pp      \-0.43 pp    
After features.37 97.60%     \-0.33 pp      \+0.11 pp    
After features.34 97.51%     \-0.42 pp      \-0.09 pp    
After features.30 97.23%     \-0.70 pp      \-0.29 pp    
Rejected features.27 (global guard) 97.23%     \-0.70 pp      \+0.00 pp    
Rejected features.24 (global guard) 97.23%     \-0.70 pp      \+0.00 pp    
Rejected features.20 (global guard) 97.23%     \-0.70 pp      \+0.00 pp    
After features.17 96.81%     \-1.12 pp      \-0.42 pp    
After features.14 96.29%     \-1.65 pp      \-0.52 pp    
Rejected features.10 (global guard) 96.29%     \-1.65 pp      \+0.00 pp    
After features.7 96.21%     \-1.72 pp      \-0.07 pp    
After features.3 96.06%     \-1.87 pp      \-0.16 pp    
After features.0 96.30%     \-1.63 pp      \+0.24 pp    
──────────────────────────────────────────────────────────────────────  
TIMING  
  baseline\_eval\_s: 56.63  
  eval\_cache\_s: 8.24  
  bn\_recalibrate\_s: 0.01  
  post\_eval\_s: 54.80  
  total\_s: 4060.92  
──────────────────────────────────────────────────────────────────────  
PERF SUMMARY  
Latency per sample             2.850 ms → 2.758 ms (1.03×)  
Optimization overhead (s)      3949.49  
FLOPs\* note                    per-image MACs proxy  
──────────────────────────────────────────────────────────────────────  
HC COST PROFILE  
  heap\_pops: 13846  
  heap\_pushes: 922709  
  pairs\_sim\_recomputed: 0  
  benefit\_evals: 3112  
  benefit\_eval\_s: 3263.9151002450126  
  sim\_update\_s: 9.965544499105931  
──────────────────────────────────────────────────────────────────────  
💾 Saved JSON → ./output/phase\_2-vgg16\_bn-celeba-eff98f41/checkpoints/phase3\_summary.json  
💾 Saved merges → ./output/phase\_2-vgg16\_bn-celeba-eff98f41/checkpoints/L1\_merges.csv  
💾 Saved merges → ./output/phase\_2-vgg16\_bn-celeba-eff98f41/checkpoints/L2\_merges.csv  
💾 Saved merges → ./output/phase\_2-vgg16\_bn-celeba-eff98f41/checkpoints/L3\_merges.csv  
💾 Saved merges → ./output/phase\_2-vgg16\_bn-celeba-eff98f41/checkpoints/L4\_merges.csv  
💾 Saved merges → ./output/phase\_2-vgg16\_bn-celeba-eff98f41/checkpoints/L8\_merges.csv  
💾 Saved merges → ./output/phase\_2-vgg16\_bn-celeba-eff98f41/checkpoints/L9\_merges.csv  
💾 Saved merges → ./output/phase\_2-vgg16\_bn-celeba-eff98f41/checkpoints/L11\_merges.csv  
💾 Saved merges → ./output/phase\_2-vgg16\_bn-celeba-eff98f41/checkpoints/L12\_merges.csv  
💾 Saved merges → ./output/phase\_2-vgg16\_bn-celeba-eff98f41/checkpoints/L13\_merges.csv