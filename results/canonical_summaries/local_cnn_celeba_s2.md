# Round Logs

✅ torch.compile enabled for EVAL (forward wrapper)  
\[B2\] multi-layer pass enabled: True  
\[B2\] Alternating order (one-pass):  
   1\. conv=features.16 | bn=features.17 | pool=features.19 | quota=None  
   2\. conv=features.12 | bn=features.13 | pool=features.15 | quota=None  
   3\. conv=features.8 | bn=features.9 | pool=features.11 | quota=None  
   4\. conv=features.4 | bn=features.5 | pool=features.7 | quota=None  
   5\. conv=features.0 | bn=features.1 | pool=features.3 | quota=None

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:57\<00:00, 344.01it/s\]

\[hb\] after baseline | \+57.8s elapsed

\[Build Eval Cache\]: 100%|██████████| 4000/4000 \[00:10\<00:00, 386.39it/s\]

\[active\] N\_eff=1024 (stratified=True, refresh\_every=150)

══════════════════════════════════════════════════════════════════════  
PASS 1 — features.16 (bn=features.17, pool=features.19)  
══════════════════════════════════════════════════════════════════════

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:57\<00:00, 347.33it/s\]  
\[Collect GAP\]: 6016it \[00:17, 345.41it/s\]

\[Setup\] GAP: X\_gap.shape=(6016, 512\)

\[Proximity Build\]: 100%|██████████| 130816/130816 \[00:01\<00:00, 81453.44it/s\]

\[prox\] distance stats (1 \- sim) over sampled pairs:  
  mean=0.1870  std=0.1413  median=0.1689  p90=0.3905  p99=0.5451  
  current top-sim=0.9996 (top-dist=0.0004)  
\[Setup\] Calibration (benefit magnitude): m\_floor=0.003906  
\[HB/20\]\[L1\] merges=20 | active=492 | last\_sim=0.9991  
\[BN/mini\] fired at L1 (iters≈2048) \[1/3\]  
\[HB/20\]\[L1\] merges=40 | active=472 | last\_sim=0.9989  
\[BN/mini\] fired at L1 (iters≈2048) \[2/3\]  
\[HB/20\]\[L1\] merges=60 | active=452 | last\_sim=0.9988  
\[BN/mini\] fired at L1 (iters≈2048) \[3/3\]  
\[HB/20\]\[L1\] merges=80 | active=432 | last\_sim=0.9985  
\[HB/20\]\[L1\] merges=100 | active=412 | last\_sim=0.9984  
\[HB/20\]\[L1\] merges=120 | active=392 | last\_sim=0.9980  
\[HB/20\]\[L1\] merges=140 | active=372 | last\_sim=0.9981  
\[HB/20\]\[L1\] merges=160 | active=352 | last\_sim=0.9980  
\[HB/20\]\[L1\] merges=180 | active=332 | last\_sim=0.9976  
\[HB/20\]\[L1\] merges=200 | active=312 | last\_sim=0.9952  
\[Tail\]\[L1\] entering last \~15% merges: ratio\_min→0.800  
\[HB/20\]\[L1\] merges=220 | active=292 | last\_sim=0.9970  
\[HB/20\]\[L1\] merges=240 | active=272 | last\_sim=0.9940  
\[STOP\]\[L1\] floor reached: |S|=256 \<= 256  
\[HC\] Outcome: accepted\_merges=256 | survivors |S|=256  
\[surgery\] terminal: kept=256 channels; lin1.in\_features=12544

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:57\<00:00, 347.67it/s\]

⚠️ \[Retry\] Layer attempt failed: Layer Drop 0.0168 \> 0.0100 (Budget Sharing)  
   Rolling back and retrying with fewer merges... (3 attempts left)  
   Merges reduced: 256 \-\> 204\. Survivors: 308  
\[surgery\] terminal: kept=308 channels; lin1.in\_features=15092

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:57\<00:00, 348.41it/s\]

⚠️ \[Retry\] Layer attempt failed: Layer Drop 0.0119 \> 0.0100 (Budget Sharing)  
   Rolling back and retrying with fewer merges... (2 attempts left)  
   Merges reduced: 204 \-\> 163\. Survivors: 349  
\[surgery\] terminal: kept=349 channels; lin1.in\_features=17101

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:58\<00:00, 342.51it/s\]

══════════════════════════════════════════════════════════════════════  
PASS 2 — features.12 (bn=features.13, pool=features.15)  
══════════════════════════════════════════════════════════════════════

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:53\<00:00, 372.33it/s\]  
\[Collect GAP\]: 6016it \[00:15, 376.31it/s\]

\[Setup\] GAP: X\_gap.shape=(6016, 512\)

\[Proximity Build\]: 100%|██████████| 130816/130816 \[00:01\<00:00, 80203.69it/s\]

\[prox\] distance stats (1 \- sim) over sampled pairs:  
  mean=0.1945  std=0.1270  median=0.1719  p90=0.3831  p99=0.4878  
  current top-sim=0.9982 (top-dist=0.0018)  
\[Setup\] Calibration (benefit magnitude): m\_floor=0.019531  
\[HB/20\]\[L2\] merges=20 | active=492 | last\_sim=0.9959  
\[BN/mini\] fired at L2 (iters≈2048) \[1/3\]  
\[HB/20\]\[L2\] merges=40 | active=472 | last\_sim=0.9963  
\[BN/mini\] fired at L2 (iters≈2048) \[2/3\]  
\[HB/20\]\[L2\] merges=60 | active=452 | last\_sim=0.9931  
\[REJECT\]\[L2\] none in top-32 passed gate. |S|=451  
\[HC\] Outcome: accepted\_merges=61 | survivors |S|=451  
\[surgery\] internal: kept=451 at features.12; sliced fan-in of features.16 to Cin=451

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 353.04it/s\]

══════════════════════════════════════════════════════════════════════  
PASS 3 — features.8 (bn=features.9, pool=features.11)  
══════════════════════════════════════════════════════════════════════

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:55\<00:00, 354.89it/s\]  
\[Collect GAP\]: 6016it \[00:15, 380.53it/s\]

\[Setup\] GAP: X\_gap.shape=(6016, 256\)

\[Proximity Build\]: 100%|██████████| 32640/32640 \[00:00\<00:00, 80891.22it/s\]

\[prox\] distance stats (1 \- sim) over sampled pairs:  
  mean=0.2116  std=0.1122  median=0.2000  p90=0.3712  p99=0.4783  
  current top-sim=0.9971 (top-dist=0.0029)  
\[Setup\] Calibration (benefit magnitude): m\_floor=0.039062  
\[REJECT\]\[L3\] none in top-32 passed gate. |S|=253  
\[HC\] Outcome: accepted\_merges=3 | survivors |S|=253  
\[surgery\] internal: kept=253 at features.8; sliced fan-in of features.12 to Cin=253

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 349.20it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0226 \> 0.02 (ref: 0.9415)  
   Rolling back and retrying with fewer merges... (3 attempts left)  
   Merges reduced: 3 \-\> 2\. Survivors: 254  
\[surgery\] internal: kept=254 at features.8; sliced fan-in of features.12 to Cin=254

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 352.54it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0213 \> 0.02 (ref: 0.9415)  
   Rolling back and retrying with fewer merges... (2 attempts left)  
   Merges reduced: 2 \-\> 1\. Survivors: 255  
\[surgery\] internal: kept=255 at features.8; sliced fan-in of features.12 to Cin=255

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 349.28it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0210 \> 0.02 (ref: 0.9415)  
   Rolling back and retrying with fewer merges... (1 attempts left)  
   Merges reduced: 1 \-\> 0\. Survivors: 256  
\[surgery\] no-op: keep=256 equals current out\_channels

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 353.91it/s\]

══════════════════════════════════════════════════════════════════════  
PASS 4 — features.4 (bn=features.5, pool=features.7)  
══════════════════════════════════════════════════════════════════════

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:55\<00:00, 358.00it/s\]  
\[Collect GAP\]: 6016it \[00:15, 387.60it/s\]

\[Setup\] GAP: X\_gap.shape=(6016, 128\)

\[Proximity Build\]: 100%|██████████| 8128/8128 \[00:00\<00:00, 80707.81it/s\]

\[prox\] distance stats (1 \- sim) over sampled pairs:  
  mean=0.2270  std=0.1354  median=0.2114  p90=0.4229  p99=0.4968  
  current top-sim=0.9973 (top-dist=0.0027)  
\[Setup\] Calibration (benefit magnitude): m\_floor=0.061719  
\[Tail\]\[L4\] entering last \~15% merges: ratio\_min→0.800  
\[STOP\]\[L4\] floor reached: |S|=112 \<= 112  
\[HC\] Outcome: accepted\_merges=16 | survivors |S|=112  
\[surgery\] internal: kept=112 at features.4; sliced fan-in of features.8 to Cin=112

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:54\<00:00, 365.66it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0246 \> 0.02 (ref: 0.9415)  
   Rolling back and retrying with fewer merges... (3 attempts left)  
   Merges reduced: 16 \-\> 12\. Survivors: 116  
\[surgery\] internal: kept=116 at features.4; sliced fan-in of features.8 to Cin=116

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:54\<00:00, 366.58it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0302 \> 0.02 (ref: 0.9415)  
   Rolling back and retrying with fewer merges... (2 attempts left)  
   Merges reduced: 12 \-\> 9\. Survivors: 119  
\[surgery\] internal: kept=119 at features.4; sliced fan-in of features.8 to Cin=119

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:54\<00:00, 362.98it/s\]

══════════════════════════════════════════════════════════════════════  
PASS 5 — features.0 (bn=features.1, pool=features.3)  
══════════════════════════════════════════════════════════════════════

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:55\<00:00, 355.33it/s\]  
\[Collect GAP\]: 6016it \[00:15, 397.05it/s\]

\[Setup\] GAP: X\_gap.shape=(6016, 64\)

\[Proximity Build\]: 100%|██████████| 2016/2016 \[00:00\<00:00, 73997.70it/s\]

\[prox\] distance stats (1 \- sim) over sampled pairs:  
  mean=0.2520  std=0.1689  median=0.2748  p90=0.4664  p99=0.4994  
  current top-sim=0.9998 (top-dist=0.0002)  
\[Setup\] Calibration (benefit magnitude): m\_floor=0.116406  
\[Tail\]\[L5\] entering last \~15% merges: ratio\_min→0.800  
\[STOP\]\[L5\] floor reached: |S|=60 \<= 60  
\[HC\] Outcome: accepted\_merges=4 | survivors |S|=60  
\[surgery\] internal: kept=60 at features.0; sliced fan-in of features.4 to Cin=60

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:57\<00:00, 347.91it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0235 \> 0.02 (ref: 0.9415)  
   Rolling back and retrying with fewer merges... (3 attempts left)  
   Merges reduced: 4 \-\> 3\. Survivors: 61  
\[surgery\] internal: kept=61 at features.0; sliced fan-in of features.4 to Cin=61

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:58\<00:00, 341.81it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0258 \> 0.02 (ref: 0.9415)  
   Rolling back and retrying with fewer merges... (2 attempts left)  
   Merges reduced: 3 \-\> 2\. Survivors: 62  
\[surgery\] internal: kept=62 at features.0; sliced fan-in of features.4 to Cin=62

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:55\<00:00, 356.87it/s\]

⚠️ \[Retry\] Layer attempt failed: Drop 0.0241 \> 0.02 (ref: 0.9415)  
   Rolling back and retrying with fewer merges... (1 attempts left)  
   Merges reduced: 2 \-\> 1\. Survivors: 63  
\[surgery\] internal: kept=63 at features.0; sliced fan-in of features.4 to Cin=63

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:56\<00:00, 354.14it/s\]

❌ \[Retry\] All attempts failed. Reverting to original layer state.

\[Global Guard\] Layer exceeded global rails even after internal soft-rollback; Hard Revert.  
  Layer: features.0  
  Overall drop vs baseline: 0.0220 (max 0.0200)  
  Max per-class drop vs baseline: 0.0633 (max 0.0600)

\[Eval Top1\]: 100%|██████████| 19867/19867 \[00:54\<00:00, 363.17it/s\]

✅ Phase-3 run complete.

# Post Pruning 

══════════════════════════════════════════════════════════════════════  
BASELINE — BEFORE PRUNING  
══════════════════════════════════════════════════════════════════════  
Model                          CNN\_V1 (eval compiled: ✅)  
Dataset (VAL size)             19,867  
Top-1 Accuracy                 94.15%  
──────────────────────────────────────────────────────────────────────  
Per-class Accuracy:  
  • class 0: 93.86%  
  • class 1: 94.53%  
──────────────────────────────────────────────────────────────────────

══════════════════════════════════════════════════════════════════════  
PASS 1 — features.16  
══════════════════════════════════════════════════════════════════════  
\[Eval Top1\]: 93.27%  
\[Setup\] GAP: X\_gap.shape=(≈6000, 512\)  
Kept/Pruned: 349 / 163  
Merges accepted: 163

══════════════════════════════════════════════════════════════════════  
L1 — CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Accuracy (Top-1)               93.27%  (Δ vs base: \-0.88 pp)  
──────────────────────────────────────────────────────────────────────  
Per-class Accuracy (Δ vs base):  
Class       Acc           Δ vs base       
────────────────────────────────────────  
class 0     90.60%        \-3.26 pp      
class 1     96.86%        \+2.33 pp    

Pruning (this layer)  
Metric          Before → After                Δ             %           
──────────────────────────────────────────────────────────────────────  
OutCh           512 → 349                      \-163          31.84%  
Conv FLOPs\*     115,605,504 → 78,801,408   \-36,804,096    
Linear1 FLOPs\*  25,690,112 → 17,511,424   \-8,178,688     
Params total    29,606,914 → 20,676,633   \-8,930,281   

Cumulative (up to L1 )  
Metric        Count                       %           
──────────────────────────────────────────────────────────────────────  
Channels      163 / 512                      31.84%  
──────────────────────────────────────────────────────────────────────

══════════════════════════════════════════════════════════════════════  
PASS 2 — features.12  
══════════════════════════════════════════════════════════════════════  
\[Eval Top1\]: 92.41%  
\[Setup\] GAP: X\_gap.shape=(≈6000, 512\)  
Kept/Pruned: 451 / 61  
Merges accepted: 61

══════════════════════════════════════════════════════════════════════  
L2 — CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Accuracy (Top-1)               92.41%  (Δ vs base: \-1.73 pp)  
──────────────────────────────────────────────────────────────────────  
Per-class Accuracy (Δ vs base):  
Class       Acc           Δ vs base       
────────────────────────────────────────  
class 0     88.66%        \-5.21 pp      
class 1     97.48%        \+2.96 pp    

Pruning (this layer)  
Metric          Before → After                Δ             %           
──────────────────────────────────────────────────────────────────────  
OutCh           512 → 451                      \-61           11.91%  
Conv FLOPs\*     231,211,008 → 203,664,384  \-27,546,624    
Linear1 FLOPs\*  17,511,424 → 17,511,424   0              
Params total    20,676,633 → 20,344,305   \-332,328     

Cumulative (up to L2 )  
Metric        Count                       %           
──────────────────────────────────────────────────────────────────────  
Channels      224 / 1024                     21.88%  
──────────────────────────────────────────────────────────────────────

══════════════════════════════════════════════════════════════════════  
PASS 3 — features.8  
══════════════════════════════════════════════════════════════════════  
\[Eval Top1\]: 92.44%  
\[Setup\] GAP: X\_gap.shape=(≈6000, 256\)  
Kept/Pruned: 256 / 0  
Merges accepted: 0

══════════════════════════════════════════════════════════════════════  
L3 — CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Accuracy (Top-1)               92.44%  (Δ vs base: \-1.71 pp)  
──────────────────────────────────────────────────────────────────────  
Per-class Accuracy (Δ vs base):  
Class       Acc           Δ vs base       
────────────────────────────────────────  
class 0     88.71%        \-5.15 pp      
class 1     97.47%        \+2.94 pp    

Pruning (this layer)  
Metric          Before → After                Δ             %           
──────────────────────────────────────────────────────────────────────  
OutCh           256 → 256                      0             0.00%  
Conv FLOPs\*     231,211,008 → 231,211,008  0              
Linear1 FLOPs\*  17,511,424 → 17,511,424   0              
Params total    20,344,305 → 20,344,305   0            

Cumulative (up to L3 )  
Metric        Count                       %           
──────────────────────────────────────────────────────────────────────  
Channels      224 / 1280                     17.50%  
──────────────────────────────────────────────────────────────────────

══════════════════════════════════════════════════════════════════════  
PASS 4 — features.4  
══════════════════════════════════════════════════════════════════════  
\[Eval Top1\]: 92.45%  
\[Setup\] GAP: X\_gap.shape=(≈6000, 128\)  
Kept/Pruned: 119 / 9  
Merges accepted: 9

══════════════════════════════════════════════════════════════════════  
L4 — CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Accuracy (Top-1)               92.45%  (Δ vs base: \-1.69 pp)  
──────────────────────────────────────────────────────────────────────  
Per-class Accuracy (Δ vs base):  
Class       Acc           Δ vs base       
────────────────────────────────────────  
class 0     88.53%        \-5.34 pp      
class 1     97.75%        \+3.23 pp    

Pruning (this layer)  
Metric          Before → After                Δ             %           
──────────────────────────────────────────────────────────────────────  
OutCh           128 → 119                      \-9            7.03%  
Conv FLOPs\*     231,211,008 → 214,953,984  \-16,257,024    
Linear1 FLOPs\*  17,511,424 → 17,511,424   0              
Params total    20,344,305 → 20,318,358   \-25,947      

Cumulative (up to L4 )  
Metric        Count                       %           
──────────────────────────────────────────────────────────────────────  
Channels      233 / 1408                     16.55%  
──────────────────────────────────────────────────────────────────────

══════════════════════════════════════════════════════════════════════  
FINAL — AFTER PRUNING  
══════════════════════════════════════════════════════════════════════  
Top-1 Accuracy: 92.41%  
Per-class:  
  • class 0: 88.43%  
  • class 1: 97.78%  
──────────────────────────────────────────────────────────────────────  
ACCURACY TRAJECTORY  
Stage           Top-1       Δ vs Base     Δ vs Prev     
────────────────────────────────────────────────────────────  
Baseline        94.15%     \+0.00 pp      —           
After features.16 93.27%     \-0.88 pp      \-0.88 pp    
After features.12 92.41%     \-1.73 pp      \-0.85 pp    
After features.8 92.44%     \-1.71 pp      \+0.03 pp    
After features.4 92.45%     \-1.69 pp      \+0.02 pp    
Rejected features.0 (global guard) 92.45%     \-1.69 pp      \+0.00 pp    
──────────────────────────────────────────────────────────────────────  
TIMING  
  baseline\_eval\_s: 57.77  
  eval\_cache\_s: 10.37  
  bn\_recalibrate\_s: 0.01  
  post\_eval\_s: 54.71  
  total\_s: 1744.88  
──────────────────────────────────────────────────────────────────────  
PERF SUMMARY  
Latency per sample             2.908 ms → 2.754 ms (1.06×)  
Optimization overhead (s)      1632.40  
FLOPs\* note                    per-image MACs proxy  
──────────────────────────────────────────────────────────────────────  
HC COST PROFILE  
  heap\_pops: 13353  
  heap\_pushes: 459513  
  pairs\_sim\_recomputed: 0  
  benefit\_evals: 1444  
  benefit\_eval\_s: 563.3105743700015  
  sim\_update\_s: 5.04562856902578  
──────────────────────────────────────────────────────────────────────  
💾 Saved JSON → ./output/phase\_2-cnn-celeba-a6cb478a/checkpoints/phase3\_summary.json  
💾 Saved merges → ./output/phase\_2-cnn-celeba-a6cb478a/checkpoints/L1\_merges.csv  
💾 Saved merges → ./output/phase\_2-cnn-celeba-a6cb478a/checkpoints/L2\_merges.csv  
💾 Saved merges → ./output/phase\_2-cnn-celeba-a6cb478a/checkpoints/L3\_merges.csv  
💾 Saved merges → ./output/phase\_2-cnn-celeba-a6cb478a/checkpoints/L4\_merges.csv

# Summary 1