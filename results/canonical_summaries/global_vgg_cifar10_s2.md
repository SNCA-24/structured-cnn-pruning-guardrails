# Round Logs 

**Streaming output truncated to the last 5000 lines.**  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 27 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             240 → 231               −9          3.75%     9         128     
features.24             431 → 416               −15         3.48%     15        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             281           281           
features.24             96            98            
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 27...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 27 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 28 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2167/2167 candidates from whitelist layers.  
  \[Budget\] H\_global=1671, pct=5.0%, pace=84, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 541 (25.0% of 2167). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 58: score=0.283995, benefit=3319142.250000  
  \[Prune\] features.27 filter 49: score=0.294296, benefit=3319142.250000  
  \[Prune\] features.24 filter 374: score=0.161512, benefit=2072770.500000  
  \[Prune\] features.24 filter 276: score=0.183534, benefit=2072770.500000  
  \[Prune\] features.24 filter 302: score=0.184830, benefit=2072770.500000  
  \[Prune\] features.24 filter 282: score=0.187413, benefit=2072770.500000  
  \[Prune\] features.24 filter 273: score=0.188711, benefit=2072770.500000  
  \[Prune\] features.24 filter 269: score=0.189699, benefit=2072770.500000  
  \[Prune\] features.24 filter 381: score=0.190967, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.193951, benefit=2072770.500000  
\[Global\] Round 28: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 229 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0255 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0490 \< threshold 0.0500 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9540 (Δ: \+0.0040)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 414 channels at features.24  
  \> Chunk 2/16: PASSED. Acc: 0.9520 (Δ: \-0.0020)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 412 channels at features.24  
  \> Chunk 3/16: PASSED. Acc: 0.9515 (Δ: \-0.0005)  
  \> Chunk 4/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 410 channels at features.24  
  \> Chunk 4/16: PASSED. Acc: 0.9500 (Δ: \-0.0015)  
  \> Chunk 5/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 408 channels at features.24  
  \> Chunk 5/16: PASSED. Acc: 0.9520 (Δ: \+0.0020)  
  \> Chunk 6/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 406 channels at features.24  
  \> Chunk 6/16: PASSED. Acc: 0.9520 (Δ: \+0.0000)  
  \> Chunk 7/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 404 channels at features.24  
  \> Chunk 7/16: PASSED. Acc: 0.9535 (Δ: \+0.0015)  
  \> Chunk 8/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 402 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0335 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0670 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9460  
     Per-class: {0: 0.9089999794960022, 1: 0.9829999804496765}  
     Total rounds completed: 28  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 28 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             231 → 229               −2          0.87%     2         128     
features.24             416 → 404               −12         2.88%     12        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             283           283           
features.24             108           110           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 28...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 28 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 29 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2153/2153 candidates from whitelist layers.  
  \[Budget\] H\_global=1657, pct=5.0%, pace=83, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 538 (25.0% of 2153). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 294: score=0.184986, benefit=2072770.500000  
  \[Prune\] features.24 filter 275: score=0.187202, benefit=2072770.500000  
  \[Prune\] features.24 filter 371: score=0.190573, benefit=2072770.500000  
  \[Prune\] features.24 filter 110: score=0.194213, benefit=2072770.500000  
  \[Prune\] features.24 filter 162: score=0.194230, benefit=2072770.500000  
  \[Prune\] features.24 filter 124: score=0.196863, benefit=2072770.500000  
  \[Prune\] features.24 filter 383: score=0.197019, benefit=2072770.500000  
  \[Prune\] features.24 filter 91: score=0.200098, benefit=2072770.500000  
  \[Prune\] features.24 filter 189: score=0.200242, benefit=2072770.500000  
  \[Prune\] features.24 filter 215: score=0.201490, benefit=2072770.500000  
\[Global\] Round 29: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 402 channels at features.24  
  \> Chunk 1/16: PASSED. Acc: 0.9555 (Δ: \+0.0020)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 400 channels at features.24  
  \> Chunk 2/16: PASSED. Acc: 0.9550 (Δ: \-0.0005)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 398 channels at features.24  
  \> Chunk 3/16: PASSED. Acc: 0.9550 (Δ: \+0.0000)  
  \> Chunk 4/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 396 channels at features.24  
  \> Chunk 4/16: PASSED. Acc: 0.9570 (Δ: \+0.0020)  
  \> Chunk 5/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 394 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0290 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0580 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 5/16: PASSED. Acc: 0.9505 (Δ: \-0.0065)  
  \> Chunk 6/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 392 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0335 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0670 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9460  
     Per-class: {0: 0.9089999794960022, 1: 0.9829999804496765}  
     Total rounds completed: 29  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 29 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             404 → 394               −10         2.48%     10        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             283           283           
features.24             118           120           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 29...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 29 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 30 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2143/2143 candidates from whitelist layers.  
  \[Budget\] H\_global=1647, pct=5.0%, pace=83, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2143). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 167: score=0.283985, benefit=3156148.750000  
  \[Prune\] features.27 filter 225: score=0.305065, benefit=3156148.750000  
  \[Prune\] features.27 filter 205: score=0.305418, benefit=3156148.750000  
  \[Prune\] features.27 filter 188: score=0.305734, benefit=3156148.750000  
  \[Prune\] features.27 filter 185: score=0.311869, benefit=3156148.750000  
  \[Prune\] features.24 filter 363: score=0.190669, benefit=2072770.500000  
  \[Prune\] features.24 filter 159: score=0.194317, benefit=2072770.500000  
  \[Prune\] features.24 filter 122: score=0.196568, benefit=2072770.500000  
  \[Prune\] features.24 filter 374: score=0.197019, benefit=2072770.500000  
  \[Prune\] features.24 filter 185: score=0.199282, benefit=2072770.500000  
\[Global\] Round 30: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 227 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0250 \< threshold 0.0250 ✓  
       \- Per-class drop: 0.0500 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9545 (Δ: \+0.0040)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 225 channels at features.27  
  \> Chunk 2/16: PASSED. Acc: 0.9500 (Δ: \-0.0045)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 224 channels at features.27  
\[surgery\] Resized ChannelGate mask: 393 channels at features.24  
  \> Chunk 3/16: PASSED. Acc: 0.9500 (Δ: \+0.0000)  
  \> Chunk 4/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 391 channels at features.24  
  \> Chunk 4/16: PASSED. Acc: 0.9505 (Δ: \+0.0005)  
  \> Chunk 5/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 389 channels at features.24  
  \> Chunk 5/16: PASSED. Acc: 0.9525 (Δ: \+0.0020)  
  \> Chunk 6/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 387 channels at features.24  
  \> Chunk 6/16: PASSED. Acc: 0.9525 (Δ: \+0.0000)  
  \> Chunk 7/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 385 channels at features.24  
  \> Chunk 7/16: PASSED. Acc: 0.9535 (Δ: \+0.0010)  
  \> Chunk 8/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 383 channels at features.24  
  \> Chunk 8/16: PASSED. Acc: 0.9500 (Δ: \-0.0035)  
  \> Chunk 9/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 381 channels at features.24  
  \> Chunk 9/16: PASSED. Acc: 0.9495 (Δ: \-0.0005)  
  \> Chunk 10/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 379 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0315 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0660 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9480  
     Per-class: {0: 0.9100000262260437, 1: 0.9860000014305115}  
     Total rounds completed: 30  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 30 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             229 → 224               −5          2.18%     5         128     
features.24             394 → 381               −13         3.30%     13        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             288           288           
features.24             131           133           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 30...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 30 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 31 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2125/2125 candidates from whitelist layers.  
  \[Budget\] H\_global=1629, pct=5.0%, pace=82, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 531 (25.0% of 2125). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 190: score=0.196107, benefit=3059834.250000  
  \[Prune\] features.27 filter 91: score=0.204329, benefit=3059834.250000  
  \[Prune\] features.27 filter 202: score=0.220265, benefit=3059834.250000  
  \[Prune\] features.27 filter 178: score=0.224634, benefit=3059834.250000  
  \[Prune\] features.27 filter 184: score=0.226760, benefit=3059834.250000  
  \[Prune\] features.27 filter 180: score=0.238490, benefit=3059834.250000  
  \[Prune\] features.27 filter 106: score=0.239592, benefit=3059834.250000  
  \[Prune\] features.27 filter 205: score=0.246243, benefit=3059834.250000  
  \[Prune\] features.27 filter 186: score=0.249735, benefit=3059834.250000  
  \[Prune\] features.27 filter 32: score=0.250244, benefit=3059834.250000  
\[Global\] Round 31: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 222 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0320 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0670 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0320 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0670 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9475  
     Per-class: {0: 0.9089999794960022, 1: 0.9860000014305115}  
     Total rounds completed: 31  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 31 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             224 → 224               −0          0.00%     31        128     
features.24             381 → 381               −0          0.00%     1         128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             288           319           
features.24             131           134           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 31 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 32 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2125/2125 candidates from whitelist layers.  
  \[Budget\] H\_global=1629, pct=5.0%, pace=82, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 531 (25.0% of 2125). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 91: score=0.214742, benefit=3059834.250000  
  \[Prune\] features.27 filter 190: score=0.215733, benefit=3059834.250000  
  \[Prune\] features.27 filter 178: score=0.234501, benefit=3059834.250000  
  \[Prune\] features.27 filter 202: score=0.235001, benefit=3059834.250000  
  \[Prune\] features.27 filter 184: score=0.243465, benefit=3059834.250000  
  \[Prune\] features.27 filter 180: score=0.250881, benefit=3059834.250000  
  \[Prune\] features.27 filter 106: score=0.256093, benefit=3059834.250000  
  \[Prune\] features.27 filter 205: score=0.259844, benefit=3059834.250000  
  \[Prune\] features.27 filter 186: score=0.260676, benefit=3059834.250000  
  \[Prune\] features.27 filter 32: score=0.271853, benefit=3059834.250000  
\[Global\] Round 32: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 222 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0285 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0590 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9510 (Δ: \+0.0015)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 220 channels at features.27  
  \> Chunk 2/16: PASSED. Acc: 0.9560 (Δ: \+0.0050)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 218 channels at features.27  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0355 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0710 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9440  
     Per-class: {0: 0.9049999713897705, 1: 0.9829999804496765}  
     Total rounds completed: 32  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 32 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             224 → 220               −4          1.79%     4         128     
features.24             381 → 381               −0          0.00%     6         128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             292           323           
features.24             131           140           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 32...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 32 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 33 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2121/2121 candidates from whitelist layers.  
  \[Budget\] H\_global=1625, pct=5.0%, pace=82, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 530 (25.0% of 2121). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 177: score=0.243367, benefit=3059834.250000  
  \[Prune\] features.27 filter 199: score=0.249026, benefit=3059834.250000  
  \[Prune\] features.27 filter 182: score=0.259165, benefit=3059834.250000  
  \[Prune\] features.27 filter 178: score=0.262603, benefit=3059834.250000  
  \[Prune\] features.27 filter 184: score=0.270474, benefit=3059834.250000  
  \[Prune\] features.27 filter 105: score=0.270948, benefit=3059834.250000  
  \[Prune\] features.27 filter 201: score=0.272449, benefit=3059834.250000  
  \[Prune\] features.27 filter 122: score=0.289508, benefit=3059834.250000  
  \[Prune\] features.27 filter 32: score=0.291741, benefit=3059834.250000  
  \[Prune\] features.27 filter 119: score=0.292705, benefit=3059834.250000  
\[Global\] Round 33: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 218 channels at features.27  
  \> Chunk 1/16: PASSED. Acc: 0.9545 (Δ: \-0.0015)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 216 channels at features.27  
  \> Chunk 2/16: PASSED. Acc: 0.9545 (Δ: \+0.0000)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 214 channels at features.27  
  \> Chunk 3/16: PASSED. Acc: 0.9550 (Δ: \+0.0005)  
  \> Chunk 4/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 212 channels at features.27  
  \> Chunk 4/16: PASSED. Acc: 0.9560 (Δ: \+0.0010)  
  \> Chunk 5/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 210 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0265 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0500 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 5/16: PASSED. Acc: 0.9530 (Δ: \-0.0030)  
  \> Chunk 6/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 208 channels at features.27  
  \> Chunk 6/16: PASSED. Acc: 0.9560 (Δ: \+0.0030)  
  \> Chunk 7/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 206 channels at features.27  
  \> Chunk 7/16: PASSED. Acc: 0.9540 (Δ: \-0.0020)  
  \> Chunk 8/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 204 channels at features.27  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0330 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0670 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9465  
     Per-class: {0: 0.9089999794960022, 1: 0.984000027179718}  
     Total rounds completed: 33  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 33 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             220 → 206               −14         6.36%     14        128     
features.24             381 → 381               −0          0.00%     11        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             306           337           
features.24             131           151           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 33...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 33 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 34 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2107/2107 candidates from whitelist layers.  
  \[Budget\] H\_global=1611, pct=5.0%, pace=81, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 526 (25.0% of 2107). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 169: score=0.283581, benefit=3059834.250000  
  \[Prune\] features.27 filter 173: score=0.288137, benefit=3059834.250000  
  \[Prune\] features.27 filter 172: score=0.288764, benefit=3059834.250000  
  \[Prune\] features.24 filter 365: score=0.197019, benefit=2072770.500000  
  \[Prune\] features.24 filter 204: score=0.199169, benefit=2072770.500000  
  \[Prune\] features.24 filter 316: score=0.200636, benefit=2072770.500000  
  \[Prune\] features.24 filter 369: score=0.204991, benefit=2072770.500000  
  \[Prune\] features.24 filter 178: score=0.210013, benefit=2072770.500000  
  \[Prune\] features.24 filter 370: score=0.213961, benefit=2072770.500000  
  \[Prune\] features.24 filter 251: score=0.214355, benefit=2072770.500000  
\[Global\] Round 34: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 204 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0310 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0610 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0310 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0610 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9485  
     Per-class: {0: 0.9150000214576721, 1: 0.9819999933242798}  
     Total rounds completed: 34  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 34 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             206 → 206               −0          0.00%     3         128     
features.24             381 → 381               −0          0.00%     29        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             306           340           
features.24             131           180           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 34 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 35 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2107/2107 candidates from whitelist layers.  
  \[Budget\] H\_global=1611, pct=5.0%, pace=81, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 526 (25.0% of 2107). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 169: score=0.292770, benefit=3059834.250000  
  \[Prune\] features.27 filter 173: score=0.296365, benefit=3059834.250000  
  \[Prune\] features.24 filter 365: score=0.197019, benefit=2072770.500000  
  \[Prune\] features.24 filter 204: score=0.198167, benefit=2072770.500000  
  \[Prune\] features.24 filter 316: score=0.200540, benefit=2072770.500000  
  \[Prune\] features.24 filter 369: score=0.204069, benefit=2072770.500000  
  \[Prune\] features.24 filter 178: score=0.209701, benefit=2072770.500000  
  \[Prune\] features.24 filter 370: score=0.214029, benefit=2072770.500000  
  \[Prune\] features.24 filter 251: score=0.214235, benefit=2072770.500000  
  \[Prune\] features.24 filter 367: score=0.215438, benefit=2072770.500000  
\[Global\] Round 35: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 204 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0310 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0610 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0310 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0610 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9485  
     Per-class: {0: 0.9150000214576721, 1: 0.9819999933242798}  
     Total rounds completed: 35  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 35 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             206 → 206               −0          0.00%     2         128     
features.24             381 → 381               −0          0.00%     30        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             306           342           
features.24             131           210           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 35 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 36 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2107/2107 candidates from whitelist layers.  
  \[Budget\] H\_global=1611, pct=5.0%, pace=81, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 526 (25.0% of 2107). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 169: score=0.300946, benefit=3059834.250000  
  \[Prune\] features.27 filter 117: score=0.301361, benefit=3059834.250000  
  \[Prune\] features.24 filter 365: score=0.197019, benefit=2072770.500000  
  \[Prune\] features.24 filter 204: score=0.197056, benefit=2072770.500000  
  \[Prune\] features.24 filter 316: score=0.200140, benefit=2072770.500000  
  \[Prune\] features.24 filter 369: score=0.202830, benefit=2072770.500000  
  \[Prune\] features.24 filter 178: score=0.208232, benefit=2072770.500000  
  \[Prune\] features.24 filter 370: score=0.213250, benefit=2072770.500000  
  \[Prune\] features.24 filter 251: score=0.213877, benefit=2072770.500000  
  \[Prune\] features.24 filter 367: score=0.214802, benefit=2072770.500000  
\[Global\] Round 36: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 204 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0265 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0480 \< threshold 0.0500 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9530 (Δ: \-0.0010)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 379 channels at features.24  
  \> Chunk 2/16: PASSED. Acc: 0.9545 (Δ: \+0.0015)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 377 channels at features.24  
  \> Chunk 3/16: PASSED. Acc: 0.9510 (Δ: \-0.0035)  
  \> Chunk 4/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 375 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0310 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0590 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9485  
     Per-class: {0: 0.9169999957084656, 1: 0.9800000190734863}  
     Total rounds completed: 36  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 36 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             206 → 204               −2          0.97%     2         128     
features.24             381 → 377               −4          1.05%     4         128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             308           344           
features.24             135           214           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 36...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 36 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 37 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2101/2101 candidates from whitelist layers.  
  \[Budget\] H\_global=1605, pct=5.0%, pace=81, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 525 (25.0% of 2101). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 69: score=0.232787, benefit=3030199.000000  
  \[Prune\] features.27 filter 112: score=0.283890, benefit=3030199.000000  
  \[Prune\] features.27 filter 33: score=0.284861, benefit=3030199.000000  
  \[Prune\] features.27 filter 143: score=0.288993, benefit=3030199.000000  
  \[Prune\] features.27 filter 43: score=0.289077, benefit=3030199.000000  
  \[Prune\] features.24 filter 315: score=0.180961, benefit=2072770.500000  
  \[Prune\] features.24 filter 366: score=0.182867, benefit=2072770.500000  
  \[Prune\] features.24 filter 178: score=0.188312, benefit=2072770.500000  
  \[Prune\] features.24 filter 367: score=0.192866, benefit=2072770.500000  
  \[Prune\] features.24 filter 250: score=0.193745, benefit=2072770.500000  
\[Global\] Round 37: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 202 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0300 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0570 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9495 (Δ: \-0.0015)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 200 channels at features.27  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0340 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0650 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9455  
     Per-class: {0: 0.9110000133514404, 1: 0.9800000190734863}  
     Total rounds completed: 37  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 37 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             204 → 202               −2          0.98%     2         128     
features.24             377 → 377               −0          0.00%     27        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             310           346           
features.24             135           241           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 37...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 37 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 38 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2099/2099 candidates from whitelist layers.  
  \[Budget\] H\_global=1603, pct=5.0%, pace=81, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 524 (25.0% of 2099). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 43: score=0.294802, benefit=3030199.000000  
  \[Prune\] features.27 filter 33: score=0.295025, benefit=3030199.000000  
  \[Prune\] features.24 filter 315: score=0.182027, benefit=2072770.500000  
  \[Prune\] features.24 filter 366: score=0.183328, benefit=2072770.500000  
  \[Prune\] features.24 filter 178: score=0.188076, benefit=2072770.500000  
  \[Prune\] features.24 filter 367: score=0.193707, benefit=2072770.500000  
  \[Prune\] features.24 filter 148: score=0.194008, benefit=2072770.500000  
  \[Prune\] features.24 filter 250: score=0.194103, benefit=2072770.500000  
  \[Prune\] features.24 filter 6: score=0.196336, benefit=2072770.500000  
  \[Prune\] features.24 filter 364: score=0.197155, benefit=2072770.500000  
\[Global\] Round 38: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 200 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0285 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0540 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9510 (Δ: \+0.0015)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 375 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0320 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0650 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9475  
     Per-class: {0: 0.9110000133514404, 1: 0.984000027179718}  
     Total rounds completed: 38  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 38 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             202 → 200               −2          0.99%     2         128     
features.24             377 → 377               −0          0.00%     30        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             312           348           
features.24             135           271           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 38...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 38 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 39 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2097/2097 candidates from whitelist layers.  
  \[Budget\] H\_global=1601, pct=5.0%, pace=81, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 524 (25.0% of 2097). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 315: score=0.181891, benefit=2072770.500000  
  \[Prune\] features.24 filter 366: score=0.183371, benefit=2072770.500000  
  \[Prune\] features.24 filter 178: score=0.188269, benefit=2072770.500000  
  \[Prune\] features.24 filter 148: score=0.194161, benefit=2072770.500000  
  \[Prune\] features.24 filter 250: score=0.194268, benefit=2072770.500000  
  \[Prune\] features.24 filter 367: score=0.194462, benefit=2072770.500000  
  \[Prune\] features.24 filter 6: score=0.196066, benefit=2072770.500000  
  \[Prune\] features.24 filter 312: score=0.197014, benefit=2072770.500000  
  \[Prune\] features.24 filter 346: score=0.197497, benefit=2072770.500000  
  \[Prune\] features.24 filter 364: score=0.197501, benefit=2072770.500000  
\[Global\] Round 39: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 375 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0300 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0610 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9495 (Δ: \-0.0015)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 373 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0315 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0640 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9480  
     Per-class: {0: 0.9120000004768372, 1: 0.984000027179718}  
     Total rounds completed: 39  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 39 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             200 → 200               −0          0.00%     0         128     
features.24             377 → 375               −2          0.53%     2         128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             312           348           
features.24             137           273           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 39...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 39 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 40 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2095/2095 candidates from whitelist layers.  
  \[Budget\] H\_global=1599, pct=5.0%, pace=80, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 523 (25.0% of 2095). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 132: score=0.255859, benefit=3015381.500000  
  \[Prune\] features.27 filter 140: score=0.287157, benefit=3015381.500000  
  \[Prune\] features.27 filter 139: score=0.293693, benefit=3015381.500000  
  \[Prune\] features.27 filter 152: score=0.303909, benefit=3015381.500000  
  \[Prune\] features.27 filter 101: score=0.305993, benefit=3015381.500000  
  \[Prune\] features.24 filter 178: score=0.188580, benefit=2072770.500000  
  \[Prune\] features.24 filter 365: score=0.193711, benefit=2072770.500000  
  \[Prune\] features.24 filter 250: score=0.193934, benefit=2072770.500000  
  \[Prune\] features.24 filter 148: score=0.194272, benefit=2072770.500000  
  \[Prune\] features.24 filter 6: score=0.196014, benefit=2072770.500000  
\[Global\] Round 40: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 198 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0295 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0590 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9500 (Δ: \+0.0005)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 196 channels at features.27  
  \> Chunk 2/16: PASSED. Acc: 0.9515 (Δ: \+0.0015)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 195 channels at features.27  
\[surgery\] Resized ChannelGate mask: 374 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0320 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0640 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9475  
     Per-class: {0: 0.9120000004768372, 1: 0.9829999804496765}  
     Total rounds completed: 40  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 40 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             200 → 196               −4          2.00%     4         128     
features.24             375 → 375               −0          0.00%     27        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             316           352           
features.24             137           300           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 40...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 40 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 41 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2091/2091 candidates from whitelist layers.  
  \[Budget\] H\_global=1595, pct=5.0%, pace=80, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 522 (25.0% of 2091). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 178: score=0.189110, benefit=2072770.500000  
  \[Prune\] features.24 filter 365: score=0.193488, benefit=2072770.500000  
  \[Prune\] features.24 filter 250: score=0.193971, benefit=2072770.500000  
  \[Prune\] features.24 filter 148: score=0.194163, benefit=2072770.500000  
  \[Prune\] features.24 filter 185: score=0.196076, benefit=2072770.500000  
  \[Prune\] features.24 filter 6: score=0.196265, benefit=2072770.500000  
  \[Prune\] features.24 filter 363: score=0.196277, benefit=2072770.500000  
  \[Prune\] features.24 filter 312: score=0.197120, benefit=2072770.500000  
  \[Prune\] features.24 filter 345: score=0.197497, benefit=2072770.500000  
  \[Prune\] features.24 filter 56: score=0.198346, benefit=2072770.500000  
\[Global\] Round 41: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 373 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0295 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0580 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9500 (Δ: \-0.0015)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 371 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0305 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0610 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9490  
     Per-class: {0: 0.9150000214576721, 1: 0.9829999804496765}  
     Total rounds completed: 41  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 41 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             196 → 196               −0          0.00%     0         128     
features.24             375 → 373               −2          0.53%     2         128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             316           352           
features.24             139           302           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 41...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 41 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 42 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2089/2089 candidates from whitelist layers.  
  \[Budget\] H\_global=1593, pct=5.0%, pace=80, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 522 (25.0% of 2089). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 111: score=0.295441, benefit=3000563.750000  
  \[Prune\] features.24 filter 249: score=0.194035, benefit=2072770.500000  
  \[Prune\] features.24 filter 148: score=0.194121, benefit=2072770.500000  
  \[Prune\] features.24 filter 184: score=0.196072, benefit=2072770.500000  
  \[Prune\] features.24 filter 6: score=0.196331, benefit=2072770.500000  
  \[Prune\] features.24 filter 362: score=0.196529, benefit=2072770.500000  
  \[Prune\] features.24 filter 311: score=0.197040, benefit=2072770.500000  
  \[Prune\] features.24 filter 344: score=0.197497, benefit=2072770.500000  
  \[Prune\] features.24 filter 158: score=0.198079, benefit=2072770.500000  
  \[Prune\] features.24 filter 56: score=0.198405, benefit=2072770.500000  
\[Global\] Round 42: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 195 channels at features.27  
\[surgery\] Resized ChannelGate mask: 372 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0290 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0580 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9505 (Δ: \+0.0005)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 370 channels at features.24  
  \> Chunk 2/16: PASSED. Acc: 0.9495 (Δ: \-0.0010)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 368 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0325 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0660 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9470  
     Per-class: {0: 0.9100000262260437, 1: 0.984000027179718}  
     Total rounds completed: 42  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 42 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             196 → 195               −1          0.51%     1         128     
features.24             373 → 370               −3          0.80%     3         128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             317           353           
features.24             142           305           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 42...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 42 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 43 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2085/2085 candidates from whitelist layers.  
  \[Budget\] H\_global=1589, pct=5.0%, pace=80, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 521 (25.0% of 2085). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 173: score=0.274440, benefit=2978337.500000  
  \[Prune\] features.27 filter 137: score=0.297953, benefit=2978337.500000  
  \[Prune\] features.27 filter 133: score=0.300009, benefit=2978337.500000  
  \[Prune\] features.24 filter 359: score=0.196286, benefit=2072770.500000  
  \[Prune\] features.24 filter 6: score=0.196357, benefit=2072770.500000  
  \[Prune\] features.24 filter 308: score=0.196892, benefit=2072770.500000  
  \[Prune\] features.24 filter 341: score=0.197497, benefit=2072770.500000  
  \[Prune\] features.24 filter 56: score=0.198041, benefit=2072770.500000  
  \[Prune\] features.24 filter 157: score=0.198135, benefit=2072770.500000  
  \[Prune\] features.24 filter 319: score=0.201734, benefit=2072770.500000  
\[Global\] Round 43: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 193 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0295 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0570 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9500 (Δ: \+0.0005)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 192 channels at features.27  
\[surgery\] Resized ChannelGate mask: 369 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0305 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0610 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9490  
     Per-class: {0: 0.9150000214576721, 1: 0.9829999804496765}  
     Total rounds completed: 43  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 43 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             195 → 193               −2          1.03%     2         128     
features.24             370 → 370               −0          0.00%     29        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             319           355           
features.24             142           334           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 43...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 43 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 44 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2083/2083 candidates from whitelist layers.  
  \[Budget\] H\_global=1587, pct=5.0%, pace=80, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 520 (25.0% of 2083). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 359: score=0.196445, benefit=2072770.500000  
  \[Prune\] features.24 filter 308: score=0.196454, benefit=2072770.500000  
  \[Prune\] features.24 filter 6: score=0.196816, benefit=2072770.500000  
  \[Prune\] features.24 filter 341: score=0.197497, benefit=2072770.500000  
  \[Prune\] features.24 filter 56: score=0.197659, benefit=2072770.500000  
  \[Prune\] features.24 filter 157: score=0.197855, benefit=2072770.500000  
  \[Prune\] features.24 filter 319: score=0.201892, benefit=2072770.500000  
  \[Prune\] features.24 filter 42: score=0.205926, benefit=2072770.500000  
  \[Prune\] features.24 filter 136: score=0.208259, benefit=2072770.500000  
  \[Prune\] features.24 filter 149: score=0.211484, benefit=2072770.500000  
\[Global\] Round 44: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 368 channels at features.24  
  \> Chunk 1/16: PASSED. Acc: 0.9545 (Δ: \+0.0045)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 366 channels at features.24  
  \> Chunk 2/16: PASSED. Acc: 0.9555 (Δ: \+0.0010)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 364 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0255 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0410 \< threshold 0.0500 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 3/16: PASSED. Acc: 0.9540 (Δ: \-0.0015)  
  \> Chunk 4/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 362 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0320 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0600 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9475  
     Per-class: {0: 0.9160000085830688, 1: 0.9789999723434448}  
     Total rounds completed: 44  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 44 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             193 → 193               −0          0.00%     0         128     
features.24             370 → 364               −6          1.62%     6         128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             319           355           
features.24             148           340           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 44...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 44 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 45 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2077/2077 candidates from whitelist layers.  
  \[Budget\] H\_global=1581, pct=5.0%, pace=80, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 519 (25.0% of 2077). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 12: score=0.213313, benefit=2933884.750000  
  \[Prune\] features.27 filter 175: score=0.294639, benefit=2933884.750000  
  \[Prune\] features.24 filter 337: score=0.197497, benefit=2072770.500000  
  \[Prune\] features.24 filter 155: score=0.197759, benefit=2072770.500000  
  \[Prune\] features.24 filter 55: score=0.198050, benefit=2072770.500000  
  \[Prune\] features.24 filter 315: score=0.202391, benefit=2072770.500000  
  \[Prune\] features.24 filter 41: score=0.206243, benefit=2072770.500000  
  \[Prune\] features.24 filter 134: score=0.207718, benefit=2072770.500000  
  \[Prune\] features.24 filter 147: score=0.210191, benefit=2072770.500000  
  \[Prune\] features.24 filter 297: score=0.212164, benefit=2072770.500000  
\[Global\] Round 45: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 191 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0280 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0390 \< threshold 0.0500 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9515 (Δ: \-0.0025)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 362 channels at features.24  
  \> Chunk 2/16: PASSED. Acc: 0.9525 (Δ: \+0.0010)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 360 channels at features.24  
  \> Chunk 3/16: PASSED. Acc: 0.9500 (Δ: \-0.0025)  
  \> Chunk 4/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 358 channels at features.24  
  \> Chunk 4/16: PASSED. Acc: 0.9525 (Δ: \+0.0025)  
  \> Chunk 5/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 356 channels at features.24  
  \> Chunk 5/16: PASSED. Acc: 0.9525 (Δ: \+0.0000)  
  \> Chunk 6/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 354 channels at features.24  
  \> Chunk 6/16: PASSED. Acc: 0.9530 (Δ: \+0.0005)  
  \> Chunk 7/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 352 channels at features.24  
  \> Chunk 7/16: PASSED. Acc: 0.9530 (Δ: \+0.0000)  
  \> Chunk 8/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 350 channels at features.24  
  \> Chunk 8/16: PASSED. Acc: 0.9525 (Δ: \-0.0005)  
  \> Chunk 9/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 348 channels at features.24  
  \> Chunk 9/16: PASSED. Acc: 0.9520 (Δ: \-0.0005)  
  \> Chunk 10/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 346 channels at features.24  
  \> Chunk 10/16: PASSED. Acc: 0.9510 (Δ: \-0.0010)  
  \> Chunk 11/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 344 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0305 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0600 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9490  
     Per-class: {0: 0.9160000085830688, 1: 0.9819999933242798}  
     Total rounds completed: 45  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 45 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             193 → 191               −2          1.04%     2         128     
features.24             364 → 346               −18         4.95%     18        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             321           357           
features.24             166           358           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 45...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 45 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 46 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2057/2057 candidates from whitelist layers.  
  \[Budget\] H\_global=1561, pct=5.0%, pace=79, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 514 (25.0% of 2057). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 100: score=0.224623, benefit=2800526.250000  
  \[Prune\] features.27 filter 181: score=0.233459, benefit=2800526.250000  
  \[Prune\] features.27 filter 167: score=0.234149, benefit=2800526.250000  
  \[Prune\] features.27 filter 37: score=0.234762, benefit=2800526.250000  
  \[Prune\] features.27 filter 13: score=0.239696, benefit=2800526.250000  
  \[Prune\] features.27 filter 160: score=0.247765, benefit=2800526.250000  
  \[Prune\] features.27 filter 84: score=0.252421, benefit=2800526.250000  
  \[Prune\] features.27 filter 76: score=0.253445, benefit=2800526.250000  
  \[Prune\] features.27 filter 146: score=0.260546, benefit=2800526.250000  
  \[Prune\] features.27 filter 166: score=0.269434, benefit=2800526.250000  
\[Global\] Round 46: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 189 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0305 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0420 \< threshold 0.0500 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0305 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0420 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9490  
     Per-class: {0: 0.9340000152587891, 1: 0.9639999866485596}  
     Total rounds completed: 46  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 46 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             191 → 191               −0          0.00%     14        128     
features.24             346 → 346               −0          0.00%     18        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             321           371           
features.24             166           376           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 46 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 47 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2057/2057 candidates from whitelist layers.  
  \[Budget\] H\_global=1561, pct=5.0%, pace=79, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 514 (25.0% of 2057). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 100: score=0.237801, benefit=2800526.250000  
  \[Prune\] features.27 filter 181: score=0.244949, benefit=2800526.250000  
  \[Prune\] features.27 filter 167: score=0.246513, benefit=2800526.250000  
  \[Prune\] features.27 filter 37: score=0.248514, benefit=2800526.250000  
  \[Prune\] features.27 filter 13: score=0.249529, benefit=2800526.250000  
  \[Prune\] features.27 filter 160: score=0.260759, benefit=2800526.250000  
  \[Prune\] features.27 filter 84: score=0.263014, benefit=2800526.250000  
  \[Prune\] features.27 filter 76: score=0.265316, benefit=2800526.250000  
  \[Prune\] features.27 filter 146: score=0.269637, benefit=2800526.250000  
  \[Prune\] features.27 filter 121: score=0.284855, benefit=2800526.250000  
\[Global\] Round 47: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 189 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0285 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0400 \< threshold 0.0500 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9510 (Δ: \+0.0000)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 187 channels at features.27  
  \> Chunk 2/16: PASSED. Acc: 0.9510 (Δ: \+0.0000)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 185 channels at features.27  
  \> Chunk 3/16: PASSED. Acc: 0.9530 (Δ: \+0.0020)  
  \> Chunk 4/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 183 channels at features.27  
  \> Chunk 4/16: PASSED. Acc: 0.9500 (Δ: \-0.0030)  
  \> Chunk 5/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 181 channels at features.27  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0340 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0560 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9455  
     Per-class: {0: 0.9200000166893005, 1: 0.9710000157356262}  
     Total rounds completed: 47  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 47 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             191 → 183               −8          4.19%     8         128     
features.24             346 → 346               −0          0.00%     20        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             329           379           
features.24             166           396           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 47...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 47 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 48 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2049/2049 candidates from whitelist layers.  
  \[Budget\] H\_global=1553, pct=5.0%, pace=78, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 512 (25.0% of 2049). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 161: score=0.259210, benefit=2800526.250000  
  \[Prune\] features.27 filter 81: score=0.273850, benefit=2800526.250000  
  \[Prune\] features.27 filter 155: score=0.273912, benefit=2800526.250000  
  \[Prune\] features.27 filter 74: score=0.277478, benefit=2800526.250000  
  \[Prune\] features.27 filter 141: score=0.278586, benefit=2800526.250000  
  \[Prune\] features.24 filter 129: score=0.170534, benefit=2072770.500000  
  \[Prune\] features.24 filter 141: score=0.171775, benefit=2072770.500000  
  \[Prune\] features.24 filter 299: score=0.171973, benefit=2072770.500000  
  \[Prune\] features.24 filter 140: score=0.178071, benefit=2072770.500000  
  \[Prune\] features.24 filter 282: score=0.179331, benefit=2072770.500000  
\[Global\] Round 48: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 181 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0295 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0430 \< threshold 0.0500 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9500 (Δ: \+0.0000)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 179 channels at features.27  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0315 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0460 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9480  
     Per-class: {0: 0.9300000071525574, 1: 0.9660000205039978}  
     Total rounds completed: 48  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 48 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             183 → 181               −2          1.09%     2         128     
features.24             346 → 346               −0          0.00%     27        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             331           381           
features.24             166           423           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 48...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 48 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 49 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2047/2047 candidates from whitelist layers.  
  \[Budget\] H\_global=1551, pct=5.0%, pace=78, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 511 (25.0% of 2047). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 154: score=0.286725, benefit=2800526.250000  
  \[Prune\] features.27 filter 140: score=0.287290, benefit=2800526.250000  
  \[Prune\] features.27 filter 74: score=0.288947, benefit=2800526.250000  
  \[Prune\] features.24 filter 129: score=0.171112, benefit=2072770.500000  
  \[Prune\] features.24 filter 141: score=0.171690, benefit=2072770.500000  
  \[Prune\] features.24 filter 299: score=0.172043, benefit=2072770.500000  
  \[Prune\] features.24 filter 140: score=0.178819, benefit=2072770.500000  
  \[Prune\] features.24 filter 282: score=0.179452, benefit=2072770.500000  
  \[Prune\] features.24 filter 168: score=0.181312, benefit=2072770.500000  
  \[Prune\] features.24 filter 213: score=0.181480, benefit=2072770.500000  
\[Global\] Round 49: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 179 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0295 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0490 \< threshold 0.0500 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9500 (Δ: \+0.0000)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 178 channels at features.27  
\[surgery\] Resized ChannelGate mask: 345 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0320 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0550 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9475  
     Per-class: {0: 0.9210000038146973, 1: 0.9739999771118164}  
     Total rounds completed: 49  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 49 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             181 → 179               −2          1.10%     2         128     
features.24             346 → 346               −0          0.00%     29        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             333           383           
features.24             166           452           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 49...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 49 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 50 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2045/2045 candidates from whitelist layers.  
  \[Budget\] H\_global=1549, pct=5.0%, pace=78, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 511 (25.0% of 2045). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 74: score=0.299271, benefit=2800526.250000  
  \[Prune\] features.24 filter 129: score=0.170944, benefit=2072770.500000  
  \[Prune\] features.24 filter 299: score=0.172164, benefit=2072770.500000  
  \[Prune\] features.24 filter 141: score=0.172322, benefit=2072770.500000  
  \[Prune\] features.24 filter 140: score=0.178671, benefit=2072770.500000  
  \[Prune\] features.24 filter 282: score=0.178729, benefit=2072770.500000  
  \[Prune\] features.24 filter 168: score=0.180386, benefit=2072770.500000  
  \[Prune\] features.24 filter 213: score=0.181558, benefit=2072770.500000  
  \[Prune\] features.24 filter 103: score=0.182435, benefit=2072770.500000  
  \[Prune\] features.24 filter 273: score=0.182901, benefit=2072770.500000  
\[Global\] Round 50: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 178 channels at features.27  
\[surgery\] Resized ChannelGate mask: 345 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0320 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0550 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0320 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0550 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9475  
     Per-class: {0: 0.9210000038146973, 1: 0.9739999771118164}  
     Total rounds completed: 50  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 50 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             179 → 179               −0          0.00%     1         128     
features.24             346 → 346               −0          0.00%     31        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             333           384           
features.24             166           483           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 50 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 51 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2045/2045 candidates from whitelist layers.  
  \[Budget\] H\_global=1549, pct=5.0%, pace=78, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 511 (25.0% of 2045). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 129: score=0.170455, benefit=2072770.500000  
  \[Prune\] features.24 filter 299: score=0.172099, benefit=2072770.500000  
  \[Prune\] features.24 filter 141: score=0.172293, benefit=2072770.500000  
  \[Prune\] features.24 filter 140: score=0.178152, benefit=2072770.500000  
  \[Prune\] features.24 filter 282: score=0.178515, benefit=2072770.500000  
  \[Prune\] features.24 filter 168: score=0.179832, benefit=2072770.500000  
  \[Prune\] features.24 filter 213: score=0.181468, benefit=2072770.500000  
  \[Prune\] features.24 filter 103: score=0.181964, benefit=2072770.500000  
  \[Prune\] features.24 filter 164: score=0.182308, benefit=2072770.500000  
  \[Prune\] features.24 filter 273: score=0.182311, benefit=2072770.500000  
\[Global\] Round 51: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 344 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0270 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0430 \< threshold 0.0500 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9525 (Δ: \+0.0025)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 342 channels at features.24  
  \> Chunk 2/16: PASSED. Acc: 0.9530 (Δ: \+0.0005)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 340 channels at features.24  
  \> Chunk 3/16: PASSED. Acc: 0.9500 (Δ: \-0.0030)  
  \> Chunk 4/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 338 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0355 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0610 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9440  
     Per-class: {0: 0.9150000214576721, 1: 0.9729999899864197}  
     Total rounds completed: 51  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 51 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             179 → 179               −0          0.00%     0         128     
features.24             346 → 340               −6          1.73%     6         128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             333           384           
features.24             172           489           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 51...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 51 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 52 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2039/2039 candidates from whitelist layers.  
  \[Budget\] H\_global=1543, pct=5.0%, pace=78, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 509 (25.0% of 2039). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 108: score=0.261557, benefit=2756073.500000  
  \[Prune\] features.27 filter 157: score=0.275486, benefit=2756073.500000  
  \[Prune\] features.27 filter 42: score=0.279645, benefit=2756073.500000  
  \[Prune\] features.27 filter 89: score=0.283299, benefit=2756073.500000  
  \[Prune\] features.27 filter 15: score=0.283639, benefit=2756073.500000  
  \[Prune\] features.27 filter 111: score=0.287113, benefit=2756073.500000  
  \[Prune\] features.27 filter 13: score=0.288199, benefit=2756073.500000  
  \[Prune\] features.27 filter 115: score=0.288421, benefit=2756073.500000  
  \[Prune\] features.27 filter 32: score=0.300254, benefit=2756073.500000  
  \[Prune\] features.27 filter 35: score=0.300967, benefit=2756073.500000  
\[Global\] Round 52: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 177 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0280 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0450 \< threshold 0.0500 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9515 (Δ: \+0.0015)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 175 channels at features.27  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0310 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0500 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9485  
     Per-class: {0: 0.9259999990463257, 1: 0.9710000157356262}  
     Total rounds completed: 52  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 52 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             179 → 177               −2          1.12%     2         128     
features.24             340 → 340               −0          0.00%     21        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             335           386           
features.24             172           510           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 52...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 52 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 53 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2037/2037 candidates from whitelist layers.  
  \[Budget\] H\_global=1541, pct=5.0%, pace=78, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 509 (25.0% of 2037). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 42: score=0.287233, benefit=2756073.500000  
  \[Prune\] features.27 filter 89: score=0.289230, benefit=2756073.500000  
  \[Prune\] features.27 filter 15: score=0.293045, benefit=2756073.500000  
  \[Prune\] features.27 filter 110: score=0.293544, benefit=2756073.500000  
  \[Prune\] features.27 filter 114: score=0.295813, benefit=2756073.500000  
  \[Prune\] features.27 filter 13: score=0.301873, benefit=2756073.500000  
  \[Prune\] features.27 filter 32: score=0.304066, benefit=2756073.500000  
  \[Prune\] features.27 filter 35: score=0.308993, benefit=2756073.500000  
  \[Prune\] features.27 filter 125: score=0.309371, benefit=2756073.500000  
  \[Prune\] features.24 filter 139: score=0.178120, benefit=2072770.500000  
\[Global\] Round 53: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 175 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0295 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0470 \< threshold 0.0500 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9500 (Δ: \-0.0015)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 173 channels at features.27  
  \> Chunk 2/16: PASSED. Acc: 0.9495 (Δ: \-0.0005)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 171 channels at features.27  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0305 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0480 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9490  
     Per-class: {0: 0.9279999732971191, 1: 0.9700000286102295}  
     Total rounds completed: 53  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 53 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             177 → 173               −4          2.26%     4         128     
features.24             340 → 340               −0          0.00%     23        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             339           390           
features.24             172           533           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 53...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 53 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 54 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2033/2033 candidates from whitelist layers.  
  \[Budget\] H\_global=1537, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 508 (25.0% of 2033). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 107: score=0.299003, benefit=2756073.500000  
  \[Prune\] features.27 filter 110: score=0.301903, benefit=2756073.500000  
  \[Prune\] features.27 filter 31: score=0.307103, benefit=2756073.500000  
  \[Prune\] features.24 filter 139: score=0.178418, benefit=2072770.500000  
  \[Prune\] features.24 filter 278: score=0.178804, benefit=2072770.500000  
  \[Prune\] features.24 filter 165: score=0.180060, benefit=2072770.500000  
  \[Prune\] features.24 filter 209: score=0.181258, benefit=2072770.500000  
  \[Prune\] features.24 filter 103: score=0.182117, benefit=2072770.500000  
  \[Prune\] features.24 filter 161: score=0.182595, benefit=2072770.500000  
  \[Prune\] features.24 filter 269: score=0.182658, benefit=2072770.500000  
\[Global\] Round 54: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 171 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0275 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0460 \< threshold 0.0500 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9520 (Δ: \+0.0025)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 170 channels at features.27  
\[surgery\] Resized ChannelGate mask: 339 channels at features.24  
  \> Chunk 2/16: PASSED. Acc: 0.9505 (Δ: \-0.0015)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 337 channels at features.24  
  \> Chunk 3/16: PASSED. Acc: 0.9515 (Δ: \+0.0010)  
  \> Chunk 4/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 335 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0320 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0520 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9475  
     Per-class: {0: 0.9240000247955322, 1: 0.9710000157356262}  
     Total rounds completed: 54  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 54 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             173 → 170               −3          1.73%     3         128     
features.24             340 → 337               −3          0.88%     3         128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             342           393           
features.24             175           536           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 54...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 54 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 55 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2027/2027 candidates from whitelist layers.  
  \[Budget\] H\_global=1531, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 506 (25.0% of 2027). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 118: score=0.235979, benefit=2733847.000000  
  \[Prune\] features.27 filter 164: score=0.261263, benefit=2733847.000000  
  \[Prune\] features.27 filter 13: score=0.270566, benefit=2733847.000000  
  \[Prune\] features.27 filter 78: score=0.282345, benefit=2733847.000000  
  \[Prune\] features.27 filter 87: score=0.295350, benefit=2733847.000000  
  \[Prune\] features.27 filter 159: score=0.299211, benefit=2733847.000000  
  \[Prune\] features.27 filter 34: score=0.302271, benefit=2733847.000000  
  \[Prune\] features.27 filter 71: score=0.303962, benefit=2733847.000000  
  \[Prune\] features.24 filter 276: score=0.179061, benefit=2072770.500000  
  \[Prune\] features.24 filter 164: score=0.179949, benefit=2072770.500000  
\[Global\] Round 55: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 168 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0305 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0460 \< threshold 0.0500 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0305 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0460 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9490  
     Per-class: {0: 0.9300000071525574, 1: 0.9679999947547913}  
     Total rounds completed: 55  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 55 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             170 → 170               −0          0.00%     8         128     
features.24             337 → 337               −0          0.00%     24        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             342           401           
features.24             175           560           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 55 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 56 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2027/2027 candidates from whitelist layers.  
  \[Budget\] H\_global=1531, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 506 (25.0% of 2027). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 118: score=0.244977, benefit=2733847.000000  
  \[Prune\] features.27 filter 164: score=0.275039, benefit=2733847.000000  
  \[Prune\] features.27 filter 13: score=0.286301, benefit=2733847.000000  
  \[Prune\] features.27 filter 78: score=0.289493, benefit=2733847.000000  
  \[Prune\] features.27 filter 87: score=0.305991, benefit=2733847.000000  
  \[Prune\] features.27 filter 159: score=0.307729, benefit=2733847.000000  
  \[Prune\] features.27 filter 34: score=0.307815, benefit=2733847.000000  
  \[Prune\] features.27 filter 71: score=0.309547, benefit=2733847.000000  
  \[Prune\] features.24 filter 276: score=0.179104, benefit=2072770.500000  
  \[Prune\] features.24 filter 164: score=0.180031, benefit=2072770.500000  
\[Global\] Round 56: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 168 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0305 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0460 \< threshold 0.0500 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0305 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0460 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9490  
     Per-class: {0: 0.9300000071525574, 1: 0.9679999947547913}  
     Total rounds completed: 56  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 56 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             170 → 170               −0          0.00%     8         128     
features.24             337 → 337               −0          0.00%     24        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             342           409           
features.24             175           584           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 56 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 57 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2027/2027 candidates from whitelist layers.  
  \[Budget\] H\_global=1531, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 506 (25.0% of 2027). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 118: score=0.253083, benefit=2733847.000000  
  \[Prune\] features.27 filter 164: score=0.287676, benefit=2733847.000000  
  \[Prune\] features.27 filter 78: score=0.296416, benefit=2733847.000000  
  \[Prune\] features.27 filter 13: score=0.299197, benefit=2733847.000000  
  \[Prune\] features.27 filter 34: score=0.313121, benefit=2733847.000000  
  \[Prune\] features.27 filter 71: score=0.314409, benefit=2733847.000000  
  \[Prune\] features.27 filter 159: score=0.315654, benefit=2733847.000000  
  \[Prune\] features.27 filter 87: score=0.315704, benefit=2733847.000000  
  \[Prune\] features.24 filter 276: score=0.179120, benefit=2072770.500000  
  \[Prune\] features.24 filter 164: score=0.180429, benefit=2072770.500000  
\[Global\] Round 57: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 168 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0300 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0460 \< threshold 0.0500 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9495 (Δ: \-0.0020)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 166 channels at features.27  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0310 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0510 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9485  
     Per-class: {0: 0.925000011920929, 1: 0.972000002861023}  
     Total rounds completed: 57  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 57 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             170 → 168               −2          1.18%     2         128     
features.24             337 → 337               −0          0.00%     24        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             344           411           
features.24             175           608           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 57...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 57 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 58 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2025/2025 candidates from whitelist layers.  
  \[Budget\] H\_global=1529, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 506 (25.0% of 2025). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 78: score=0.302720, benefit=2733847.000000  
  \[Prune\] features.27 filter 13: score=0.312219, benefit=2733847.000000  
  \[Prune\] features.24 filter 276: score=0.178823, benefit=2072770.500000  
  \[Prune\] features.24 filter 164: score=0.180232, benefit=2072770.500000  
  \[Prune\] features.24 filter 207: score=0.181134, benefit=2072770.500000  
  \[Prune\] features.24 filter 103: score=0.182100, benefit=2072770.500000  
  \[Prune\] features.24 filter 267: score=0.182479, benefit=2072770.500000  
  \[Prune\] features.24 filter 82: score=0.183158, benefit=2072770.500000  
  \[Prune\] features.24 filter 160: score=0.183526, benefit=2072770.500000  
  \[Prune\] features.24 filter 48: score=0.183915, benefit=2072770.500000  
\[Global\] Round 58: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 166 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0300 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0510 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9495 (Δ: \+0.0000)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 335 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0310 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0470 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9485  
     Per-class: {0: 0.9290000200271606, 1: 0.9679999947547913}  
     Total rounds completed: 58  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 58 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             168 → 166               −2          1.19%     2         128     
features.24             337 → 337               −0          0.00%     30        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             346           413           
features.24             175           638           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 58...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 58 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 59 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2023/2023 candidates from whitelist layers.  
  \[Budget\] H\_global=1527, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 505 (25.0% of 2023). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 276: score=0.178955, benefit=2072770.500000  
  \[Prune\] features.24 filter 164: score=0.180227, benefit=2072770.500000  
  \[Prune\] features.24 filter 207: score=0.181047, benefit=2072770.500000  
  \[Prune\] features.24 filter 103: score=0.182545, benefit=2072770.500000  
  \[Prune\] features.24 filter 267: score=0.182584, benefit=2072770.500000  
  \[Prune\] features.24 filter 82: score=0.183188, benefit=2072770.500000  
  \[Prune\] features.24 filter 160: score=0.183668, benefit=2072770.500000  
  \[Prune\] features.24 filter 48: score=0.183890, benefit=2072770.500000  
  \[Prune\] features.24 filter 216: score=0.184502, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.187935, benefit=2072770.500000  
\[Global\] Round 59: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 335 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0310 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0470 \< threshold 0.0500 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0310 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0470 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9485  
     Per-class: {0: 0.9290000200271606, 1: 0.9679999947547913}  
     Total rounds completed: 59  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 59 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             166 → 166               −0          0.00%     0         128     
features.24             337 → 337               −0          0.00%     32        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             346           413           
features.24             175           670           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 59 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 60 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2023/2023 candidates from whitelist layers.  
  \[Budget\] H\_global=1527, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 505 (25.0% of 2023). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 276: score=0.178286, benefit=2072770.500000  
  \[Prune\] features.24 filter 164: score=0.179462, benefit=2072770.500000  
  \[Prune\] features.24 filter 207: score=0.180901, benefit=2072770.500000  
  \[Prune\] features.24 filter 103: score=0.182092, benefit=2072770.500000  
  \[Prune\] features.24 filter 267: score=0.182593, benefit=2072770.500000  
  \[Prune\] features.24 filter 82: score=0.182805, benefit=2072770.500000  
  \[Prune\] features.24 filter 160: score=0.183042, benefit=2072770.500000  
  \[Prune\] features.24 filter 48: score=0.183743, benefit=2072770.500000  
  \[Prune\] features.24 filter 216: score=0.184227, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.187857, benefit=2072770.500000  
\[Global\] Round 60: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 335 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0295 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0450 \< threshold 0.0500 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9500 (Δ: \+0.0005)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 333 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0320 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0530 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9475  
     Per-class: {0: 0.9229999780654907, 1: 0.972000002861023}  
     Total rounds completed: 60  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 60 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             166 → 166               −0          0.00%     0         128     
features.24             337 → 335               −2          0.59%     2         128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             346           413           
features.24             177           672           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 60...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 60 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 61 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2021/2021 candidates from whitelist layers.  
  \[Budget\] H\_global=1525, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 505 (25.0% of 2021). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 90: score=0.287784, benefit=2719029.500000  
  \[Prune\] features.27 filter 70: score=0.310341, benefit=2719029.500000  
  \[Prune\] features.24 filter 206: score=0.181368, benefit=2072770.500000  
  \[Prune\] features.24 filter 103: score=0.181614, benefit=2072770.500000  
  \[Prune\] features.24 filter 266: score=0.182246, benefit=2072770.500000  
  \[Prune\] features.24 filter 82: score=0.182321, benefit=2072770.500000  
  \[Prune\] features.24 filter 160: score=0.183060, benefit=2072770.500000  
  \[Prune\] features.24 filter 215: score=0.183598, benefit=2072770.500000  
  \[Prune\] features.24 filter 48: score=0.184131, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.187919, benefit=2072770.500000  
\[Global\] Round 61: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 164 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0305 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0560 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0305 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0560 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9490  
     Per-class: {0: 0.9200000166893005, 1: 0.9779999852180481}  
     Total rounds completed: 61  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 61 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             166 → 166               −0          0.00%     2         128     
features.24             335 → 335               −0          0.00%     30        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             346           415           
features.24             177           702           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 61 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 62 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.18GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2021/2021 candidates from whitelist layers.  
  \[Budget\] H\_global=1525, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 505 (25.0% of 2021). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 90: score=0.293408, benefit=2719029.500000  
  \[Prune\] features.27 filter 70: score=0.314492, benefit=2719029.500000  
  \[Prune\] features.24 filter 103: score=0.181560, benefit=2072770.500000  
  \[Prune\] features.24 filter 206: score=0.181645, benefit=2072770.500000  
  \[Prune\] features.24 filter 266: score=0.182128, benefit=2072770.500000  
  \[Prune\] features.24 filter 160: score=0.182490, benefit=2072770.500000  
  \[Prune\] features.24 filter 82: score=0.182646, benefit=2072770.500000  
  \[Prune\] features.24 filter 215: score=0.182653, benefit=2072770.500000  
  \[Prune\] features.24 filter 48: score=0.183266, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.187207, benefit=2072770.500000  
\[Global\] Round 62: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 164 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0305 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0560 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0305 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0560 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9490  
     Per-class: {0: 0.9200000166893005, 1: 0.9779999852180481}  
     Total rounds completed: 62  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 62 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             166 → 166               −0          0.00%     2         128     
features.24             335 → 335               −0          0.00%     30        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             346           417           
features.24             177           732           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 62 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 63 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2021/2021 candidates from whitelist layers.  
  \[Budget\] H\_global=1525, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 505 (25.0% of 2021). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 90: score=0.298149, benefit=2719029.500000  
  \[Prune\] features.24 filter 103: score=0.181568, benefit=2072770.500000  
  \[Prune\] features.24 filter 206: score=0.181978, benefit=2072770.500000  
  \[Prune\] features.24 filter 266: score=0.182309, benefit=2072770.500000  
  \[Prune\] features.24 filter 160: score=0.182565, benefit=2072770.500000  
  \[Prune\] features.24 filter 48: score=0.182766, benefit=2072770.500000  
  \[Prune\] features.24 filter 215: score=0.182831, benefit=2072770.500000  
  \[Prune\] features.24 filter 82: score=0.183001, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.187214, benefit=2072770.500000  
  \[Prune\] features.24 filter 127: score=0.188608, benefit=2072770.500000  
\[Global\] Round 63: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 165 channels at features.27  
\[surgery\] Resized ChannelGate mask: 334 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0300 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0550 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9495 (Δ: \-0.0005)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 332 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0350 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0700 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9445  
     Per-class: {0: 0.906000018119812, 1: 0.9829999804496765}  
     Total rounds completed: 63  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 63 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             166 → 165               −1          0.60%     1         128     
features.24             335 → 334               −1          0.30%     1         128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             347           418           
features.24             178           733           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 63...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 63 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 64 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2019/2019 candidates from whitelist layers.  
  \[Budget\] H\_global=1523, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 504 (25.0% of 2019). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 70: score=0.315757, benefit=2711620.750000  
  \[Prune\] features.27 filter 52: score=0.319552, benefit=2711620.750000  
  \[Prune\] features.24 filter 205: score=0.182250, benefit=2072770.500000  
  \[Prune\] features.24 filter 159: score=0.182971, benefit=2072770.500000  
  \[Prune\] features.24 filter 265: score=0.183187, benefit=2072770.500000  
  \[Prune\] features.24 filter 48: score=0.183334, benefit=2072770.500000  
  \[Prune\] features.24 filter 214: score=0.183362, benefit=2072770.500000  
  \[Prune\] features.24 filter 82: score=0.183586, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.187871, benefit=2072770.500000  
  \[Prune\] features.24 filter 126: score=0.189013, benefit=2072770.500000  
\[Global\] Round 64: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 163 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0300 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0570 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9495 (Δ: \+0.0000)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 332 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0305 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0600 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9490  
     Per-class: {0: 0.9160000085830688, 1: 0.9819999933242798}  
     Total rounds completed: 64  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 64 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             165 → 163               −2          1.21%     2         128     
features.24             334 → 334               −0          0.00%     30        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             349           420           
features.24             178           763           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 64...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 64 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 65 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2017/2017 candidates from whitelist layers.  
  \[Budget\] H\_global=1521, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 504 (25.0% of 2017). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 44: score=0.328137, benefit=2711620.750000  
  \[Prune\] features.27 filter 80: score=0.328607, benefit=2711620.750000  
  \[Prune\] features.24 filter 205: score=0.181857, benefit=2072770.500000  
  \[Prune\] features.24 filter 159: score=0.182757, benefit=2072770.500000  
  \[Prune\] features.24 filter 48: score=0.183208, benefit=2072770.500000  
  \[Prune\] features.24 filter 265: score=0.183214, benefit=2072770.500000  
  \[Prune\] features.24 filter 214: score=0.183345, benefit=2072770.500000  
  \[Prune\] features.24 filter 82: score=0.184022, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.188084, benefit=2072770.500000  
  \[Prune\] features.24 filter 126: score=0.189212, benefit=2072770.500000  
\[Global\] Round 65: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 161 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0305 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0540 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0305 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0540 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9490  
     Per-class: {0: 0.921999990940094, 1: 0.9760000109672546}  
     Total rounds completed: 65  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 65 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             163 → 163               −0          0.00%     2         128     
features.24             334 → 334               −0          0.00%     30        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             349           422           
features.24             178           793           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 65 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 66 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2017/2017 candidates from whitelist layers.  
  \[Budget\] H\_global=1521, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 504 (25.0% of 2017). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 205: score=0.180599, benefit=2072770.500000  
  \[Prune\] features.24 filter 159: score=0.182989, benefit=2072770.500000  
  \[Prune\] features.24 filter 214: score=0.182998, benefit=2072770.500000  
  \[Prune\] features.24 filter 265: score=0.183052, benefit=2072770.500000  
  \[Prune\] features.24 filter 48: score=0.183090, benefit=2072770.500000  
  \[Prune\] features.24 filter 82: score=0.184489, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.187993, benefit=2072770.500000  
  \[Prune\] features.24 filter 126: score=0.189157, benefit=2072770.500000  
  \[Prune\] features.24 filter 132: score=0.192278, benefit=2072770.500000  
  \[Prune\] features.24 filter 301: score=0.192745, benefit=2072770.500000  
\[Global\] Round 66: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 332 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0295 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0570 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9500 (Δ: \+0.0005)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 330 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0415 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0840 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9380  
     Per-class: {0: 0.8920000195503235, 1: 0.984000027179718}  
     Total rounds completed: 66  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 66 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             163 → 163               −0          0.00%     0         128     
features.24             334 → 332               −2          0.60%     2         128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             349           422           
features.24             180           795           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 66...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 66 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 67 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2015/2015 candidates from whitelist layers.  
  \[Budget\] H\_global=1519, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 503 (25.0% of 2015). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 90: score=0.296070, benefit=2696803.000000  
  \[Prune\] features.27 filter 42: score=0.303735, benefit=2696803.000000  
  \[Prune\] features.27 filter 44: score=0.315241, benefit=2696803.000000  
  \[Prune\] features.24 filter 48: score=0.182513, benefit=2072770.500000  
  \[Prune\] features.24 filter 263: score=0.182870, benefit=2072770.500000  
  \[Prune\] features.24 filter 212: score=0.182955, benefit=2072770.500000  
  \[Prune\] features.24 filter 82: score=0.184864, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.187825, benefit=2072770.500000  
  \[Prune\] features.24 filter 126: score=0.188530, benefit=2072770.500000  
  \[Prune\] features.24 filter 132: score=0.191809, benefit=2072770.500000  
\[Global\] Round 67: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 161 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0415 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0850 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0415 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0850 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9380  
     Per-class: {0: 0.890999972820282, 1: 0.9850000143051147}  
     Total rounds completed: 67  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 67 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             163 → 163               −0          0.00%     3         128     
features.24             332 → 332               −0          0.00%     29        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             349           425           
features.24             180           824           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 67 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 68 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2015/2015 candidates from whitelist layers.  
  \[Budget\] H\_global=1519, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 503 (25.0% of 2015). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 90: score=0.300595, benefit=2696803.000000  
  \[Prune\] features.27 filter 42: score=0.307014, benefit=2696803.000000  
  \[Prune\] features.27 filter 44: score=0.317163, benefit=2696803.000000  
  \[Prune\] features.24 filter 48: score=0.182542, benefit=2072770.500000  
  \[Prune\] features.24 filter 263: score=0.182575, benefit=2072770.500000  
  \[Prune\] features.24 filter 212: score=0.182632, benefit=2072770.500000  
  \[Prune\] features.24 filter 82: score=0.184339, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.187531, benefit=2072770.500000  
  \[Prune\] features.24 filter 126: score=0.187709, benefit=2072770.500000  
  \[Prune\] features.24 filter 132: score=0.190864, benefit=2072770.500000  
\[Global\] Round 68: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 161 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0405 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0830 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0405 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0830 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9390  
     Per-class: {0: 0.8930000066757202, 1: 0.9850000143051147}  
     Total rounds completed: 68  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 68 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             163 → 163               −0          0.00%     3         128     
features.24             332 → 332               −0          0.00%     29        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             349           428           
features.24             180           853           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 68 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 69 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2015/2015 candidates from whitelist layers.  
  \[Budget\] H\_global=1519, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 503 (25.0% of 2015). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 90: score=0.304318, benefit=2696803.000000  
  \[Prune\] features.27 filter 42: score=0.310767, benefit=2696803.000000  
  \[Prune\] features.27 filter 44: score=0.318622, benefit=2696803.000000  
  \[Prune\] features.24 filter 263: score=0.182180, benefit=2072770.500000  
  \[Prune\] features.24 filter 212: score=0.182677, benefit=2072770.500000  
  \[Prune\] features.24 filter 48: score=0.182781, benefit=2072770.500000  
  \[Prune\] features.24 filter 82: score=0.184065, benefit=2072770.500000  
  \[Prune\] features.24 filter 126: score=0.187801, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.188111, benefit=2072770.500000  
  \[Prune\] features.24 filter 132: score=0.190757, benefit=2072770.500000  
\[Global\] Round 69: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 161 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0415 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0830 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0415 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0830 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9380  
     Per-class: {0: 0.8930000066757202, 1: 0.9829999804496765}  
     Total rounds completed: 69  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 69 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             163 → 163               −0          0.00%     3         128     
features.24             332 → 332               −0          0.00%     29        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             349           431           
features.24             180           882           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 69 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 70 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2015/2015 candidates from whitelist layers.  
  \[Budget\] H\_global=1519, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 503 (25.0% of 2015). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 90: score=0.307843, benefit=2696803.000000  
  \[Prune\] features.27 filter 42: score=0.313820, benefit=2696803.000000  
  \[Prune\] features.24 filter 48: score=0.182384, benefit=2072770.500000  
  \[Prune\] features.24 filter 263: score=0.182398, benefit=2072770.500000  
  \[Prune\] features.24 filter 212: score=0.183012, benefit=2072770.500000  
  \[Prune\] features.24 filter 82: score=0.184480, benefit=2072770.500000  
  \[Prune\] features.24 filter 126: score=0.188223, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.188378, benefit=2072770.500000  
  \[Prune\] features.24 filter 132: score=0.190902, benefit=2072770.500000  
  \[Prune\] features.24 filter 299: score=0.192904, benefit=2072770.500000  
\[Global\] Round 70: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 161 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0410 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0820 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0410 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0820 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9385  
     Per-class: {0: 0.8939999938011169, 1: 0.9829999804496765}  
     Total rounds completed: 70  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 70 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             163 → 163               −0          0.00%     2         128     
features.24             332 → 332               −0          0.00%     30        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             349           433           
features.24             180           912           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 70 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 71 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2015/2015 candidates from whitelist layers.  
  \[Budget\] H\_global=1519, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 503 (25.0% of 2015). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 90: score=0.311244, benefit=2696803.000000  
  \[Prune\] features.27 filter 42: score=0.316766, benefit=2696803.000000  
  \[Prune\] features.24 filter 263: score=0.182117, benefit=2072770.500000  
  \[Prune\] features.24 filter 212: score=0.182581, benefit=2072770.500000  
  \[Prune\] features.24 filter 48: score=0.182667, benefit=2072770.500000  
  \[Prune\] features.24 filter 82: score=0.183780, benefit=2072770.500000  
  \[Prune\] features.24 filter 126: score=0.188195, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.188624, benefit=2072770.500000  
  \[Prune\] features.24 filter 132: score=0.190696, benefit=2072770.500000  
  \[Prune\] features.24 filter 299: score=0.192043, benefit=2072770.500000  
\[Global\] Round 71: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 161 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0405 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0800 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0405 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0800 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9390  
     Per-class: {0: 0.8960000276565552, 1: 0.9819999933242798}  
     Total rounds completed: 71  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 71 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             163 → 163               −0          0.00%     2         128     
features.24             332 → 332               −0          0.00%     30        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             349           435           
features.24             180           942           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 71 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 72 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2015/2015 candidates from whitelist layers.  
  \[Budget\] H\_global=1519, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 503 (25.0% of 2015). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 90: score=0.314963, benefit=2696803.000000  
  \[Prune\] features.24 filter 263: score=0.181768, benefit=2072770.500000  
  \[Prune\] features.24 filter 212: score=0.182769, benefit=2072770.500000  
  \[Prune\] features.24 filter 82: score=0.183172, benefit=2072770.500000  
  \[Prune\] features.24 filter 48: score=0.183668, benefit=2072770.500000  
  \[Prune\] features.24 filter 126: score=0.187817, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.188469, benefit=2072770.500000  
  \[Prune\] features.24 filter 132: score=0.190303, benefit=2072770.500000  
  \[Prune\] features.24 filter 299: score=0.192503, benefit=2072770.500000  
  \[Prune\] features.24 filter 268: score=0.193099, benefit=2072770.500000  
\[Global\] Round 72: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 162 channels at features.27  
\[surgery\] Resized ChannelGate mask: 331 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0310 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0600 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0310 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0600 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9485  
     Per-class: {0: 0.9160000085830688, 1: 0.9810000061988831}  
     Total rounds completed: 72  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 72 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             163 → 163               −0          0.00%     1         128     
features.24             332 → 332               −0          0.00%     31        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             349           436           
features.24             180           973           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 72 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 73 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2015/2015 candidates from whitelist layers.  
  \[Budget\] H\_global=1519, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 503 (25.0% of 2015). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 90: score=0.317241, benefit=2696803.000000  
  \[Prune\] features.24 filter 263: score=0.181521, benefit=2072770.500000  
  \[Prune\] features.24 filter 212: score=0.182610, benefit=2072770.500000  
  \[Prune\] features.24 filter 82: score=0.182710, benefit=2072770.500000  
  \[Prune\] features.24 filter 48: score=0.183661, benefit=2072770.500000  
  \[Prune\] features.24 filter 126: score=0.187713, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.188215, benefit=2072770.500000  
  \[Prune\] features.24 filter 132: score=0.189876, benefit=2072770.500000  
  \[Prune\] features.24 filter 299: score=0.192230, benefit=2072770.500000  
  \[Prune\] features.24 filter 268: score=0.192652, benefit=2072770.500000  
\[Global\] Round 73: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 162 channels at features.27  
\[surgery\] Resized ChannelGate mask: 331 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0310 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0600 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0310 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0600 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9485  
     Per-class: {0: 0.9160000085830688, 1: 0.9810000061988831}  
     Total rounds completed: 73  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 73 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             163 → 163               −0          0.00%     1         128     
features.24             332 → 332               −0          0.00%     31        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             349           437           
features.24             180           1,004         
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 73 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 74 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2015/2015 candidates from whitelist layers.  
  \[Budget\] H\_global=1519, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 503 (25.0% of 2015). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 263: score=0.181710, benefit=2072770.500000  
  \[Prune\] features.24 filter 82: score=0.182704, benefit=2072770.500000  
  \[Prune\] features.24 filter 212: score=0.183080, benefit=2072770.500000  
  \[Prune\] features.24 filter 48: score=0.184251, benefit=2072770.500000  
  \[Prune\] features.24 filter 126: score=0.187476, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.188359, benefit=2072770.500000  
  \[Prune\] features.24 filter 132: score=0.189904, benefit=2072770.500000  
  \[Prune\] features.24 filter 268: score=0.192372, benefit=2072770.500000  
  \[Prune\] features.24 filter 299: score=0.192412, benefit=2072770.500000  
  \[Prune\] features.24 filter 199: score=0.197812, benefit=2072770.500000  
\[Global\] Round 74: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 330 channels at features.24  
  \> Chunk 1/16: PASSED. Acc: 0.9555 (Δ: \+0.0055)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 328 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0300 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0580 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 2/16: PASSED. Acc: 0.9495 (Δ: \-0.0060)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 326 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0335 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0660 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9460  
     Per-class: {0: 0.9100000262260437, 1: 0.9819999933242798}  
     Total rounds completed: 74  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 74 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             163 → 163               −0          0.00%     0         128     
features.24             332 → 328               −4          1.20%     4         128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             349           437           
features.24             184           1,008         
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 74...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 74 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 75 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.30'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 6 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2011/2011 candidates from whitelist layers.  
  \[Budget\] H\_global=1515, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=12, active=5, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 502 (25.0% of 2011). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 130: score=0.287934, benefit=2667168.000000  
  \[Prune\] features.27 filter 87: score=0.305517, benefit=2667168.000000  
  \[Prune\] features.27 filter 69: score=0.307492, benefit=2667168.000000  
  \[Prune\] features.27 filter 44: score=0.309572, benefit=2667168.000000  
  \[Prune\] features.27 filter 154: score=0.313021, benefit=2667168.000000  
  \[Prune\] features.27 filter 81: score=0.316887, benefit=2667168.000000  
  \[Prune\] features.24 filter 210: score=0.181955, benefit=2072770.500000  
  \[Prune\] features.24 filter 124: score=0.186933, benefit=2072770.500000  
  \[Prune\] features.24 filter 67: score=0.188334, benefit=2072770.500000  
  \[Prune\] features.24 filter 130: score=0.189472, benefit=2072770.500000  
\[Global\] Round 75: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 161 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0315 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0600 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0315 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0600 (Max: 0.0900) ✓  
     Baseline: 0.9795, Current: 0.9480  
     Per-class: {0: 0.9160000085830688, 1: 0.9800000190734863}  
     Total rounds completed: 75  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.1% (8.05GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 11.6% (9.17GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 75 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             510 → 510               −0          0.00%     0         160     
features.37             498 → 498               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             128 → 128               −0          0.00%     0         128     
features.27             163 → 163               −0          0.00%     6         128     
features.24             328 → 328               −0          0.00%     26        128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3              64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             2             2             
features.37             14            14            
features.34             0             0             
features.30             384           384           
features.27             349           443           
features.24             184           1,034         
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 75 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

# Post Pruning 

══════════════════════════════════════════════════════════════════════  
PHASE A.5: Alignment Sweep  
══════════════════════════════════════════════════════════════════════  
\[Alignment\] Target plateaus: {'features.20': 192, 'features.17': 192, 'features.14': 192, 'features.10': 112, 'features.7': 112, 'features.3': 56, 'features.0': 56}  
\[Alignment\] features.20: 256 → 192 (gap: 64\)  
\[Alignment\] features.17: 256 → 192 (gap: 64\)  
\[Alignment\] features.14: 256 → 192 (gap: 64\)  
\[Alignment\] features.10: 128 → 112 (gap: 16\)  
\[Alignment\] features.7: 128 → 112 (gap: 16\)  
\[Alignment\] features.3: 64 → 56 (gap: 8\)  
\[Alignment\] features.0: 64 → 56 (gap: 8\)

\[Alignment\] Processing features.20...  
\[Alignment\] Round 1: 256 → 248  
\[surgery\] Resized ChannelGate mask: 248 channels at features.20  
  ⚠️  Cumulative guard violated  
      Acc drop: 0.0380 (max: 0.0300)  
      Layer: features.20, Target: 248 channels  
  🔄 Restoring model structure from snapshot...  
\[Rollback\] Restoring model structure from snapshot...  
  🔄 Loading weights from snapshot...  
  🔄 Synchronizing channel tracker...  
  🔄 Synchronizing ChannelGate masks...  
  🔄 Invalidating caches for rolled-back layer and dependents...  
  ✓ Successfully rolled back to snapshot  
\[Alignment\] Guards violated for features.20, stopping alignment

\[Alignment\] Processing features.17...  
\[Alignment\] Round 1: 256 → 248  
\[surgery\] Resized ChannelGate mask: 248 channels at features.17  
  ⚠️  Step guard violated  
      Acc drop: 0.0170 (max: 0.0150)  
      Class guard: Class 0: 4.87% rel drop (4.50 pts) \> 4.50% max (N=1000)  
      Layer: features.17, Target: 248 channels  
  🔄 Restoring model structure from snapshot...  
\[Rollback\] Restoring model structure from snapshot...  
  🔄 Loading weights from snapshot...  
  🔄 Synchronizing channel tracker...  
  🔄 Synchronizing ChannelGate masks...  
  🔄 Invalidating caches for rolled-back layer and dependents...  
  ✓ Successfully rolled back to snapshot  
\[Alignment\] Guards violated for features.17, stopping alignment

\[Alignment\] Processing features.14...  
\[Alignment\] Round 1: 256 → 248  
\[surgery\] Resized ChannelGate mask: 248 channels at features.14  
  ✓ Guards passed (acc: 0.9530, drop: \-0.0010)  
\[Alignment\] Round 2: 248 → 240  
\[surgery\] Resized ChannelGate mask: 240 channels at features.14  
  ✓ Guards passed (acc: 0.9515, drop: 0.0015)  
\[Alignment\] Round 3: 240 → 232  
\[surgery\] Resized ChannelGate mask: 232 channels at features.14  
  ✓ Guards passed (acc: 0.9540, drop: \-0.0025)

\[Alignment\] Processing features.10...  
\[Alignment\] Round 1: 128 → 120  
\[surgery\] Resized ChannelGate mask: 120 channels at features.10  
  ✓ Guards passed (acc: 0.9515, drop: 0.0025)  
\[Alignment\] Round 2: 120 → 112  
\[surgery\] Resized ChannelGate mask: 112 channels at features.10  
  ⚠️  Step guard violated  
      Acc drop: 0.0225 (max: 0.0150)  
      Class guard: Class 0: 8.14% rel drop (7.80 pts) \> 4.50% max (N=1000)  
      Layer: features.10, Target: 112 channels  
  🔄 Restoring model structure from snapshot...  
\[Rollback\] Restoring model structure from snapshot...  
  🔄 Loading weights from snapshot...  
  🔄 Synchronizing channel tracker...  
  🔄 Synchronizing ChannelGate masks...  
  🔄 Invalidating caches for rolled-back layer and dependents...  
  ✓ Successfully rolled back to snapshot  
\[Alignment\] Guards violated for features.10, stopping alignment

\[Alignment\] Processing features.7...  
\[Alignment\] Round 1: 128 → 120  
\[surgery\] Resized ChannelGate mask: 120 channels at features.7  
  ✓ Guards passed (acc: 0.9510, drop: 0.0005)  
\[Alignment\] Round 2: 120 → 112  
\[surgery\] Resized ChannelGate mask: 112 channels at features.7  
  ✓ Guards passed (acc: 0.9520, drop: \-0.0010)  
\[Alignment\] features.7 reached target 112

\[Alignment\] Processing features.3...  
\[Alignment\] Round 1: 64 → 56  
\[surgery\] Resized ChannelGate mask: 56 channels at features.3  
  ⚠️  Step guard violated  
      Acc drop: 0.0220 (max: 0.0150)  
      Class guard: Class 0: 8.27% rel drop (7.90 pts) \> 4.50% max (N=1000)  
      Layer: features.3, Target: 56 channels  
  🔄 Restoring model structure from snapshot...  
\[Rollback\] Restoring model structure from snapshot...  
  🔄 Loading weights from snapshot...  
  🔄 Synchronizing channel tracker...  
  🔄 Synchronizing ChannelGate masks...  
  🔄 Invalidating caches for rolled-back layer and dependents...  
  ✓ Successfully rolled back to snapshot  
\[Alignment\] Guards violated for features.3, stopping alignment

\[Alignment\] Processing features.0...  
\[Alignment\] Round 1: 64 → 56  
\[surgery\] Resized ChannelGate mask: 56 channels at features.0  
  ✓ Guards passed (acc: 0.9530, drop: \-0.0010)  
\[Alignment\] features.0 reached target 56

\[Alignment\] Sweep complete. Results:  
  ⚠ features.20: 256 → 256 (target: 192, pruned: 0\)  
  ⚠ features.17: 256 → 256 (target: 192, pruned: 0\)  
  ⚠ features.14: 256 → 232 (target: 192, pruned: 24\)  
  ⚠ features.10: 128 → 120 (target: 112, pruned: 8\)  
  ✓ features.7: 128 → 112 (target: 112, pruned: 16\)  
  ⚠ features.3: 64 → 64 (target: 56, pruned: 0\)  
  ✓ features.0: 64 → 56 (target: 56, pruned: 8\)

══════════════════════════════════════════════════════════════════════  
PHASE B: Linear1 Dimension Alignment (Pruning Disabled)  
══════════════════════════════════════════════════════════════════════  
\[Linear1\] Dimensions already aligned: 24990 features  
          (Conv output: 510 channels × 49 spatial)  
\[Linear1\] Independent input pruning DISABLED (would break dimension constraints)  
          To reduce Linear1 size, increase pruning of features.16 in Phase A

══════════════════════════════════════════════════════════════════════  
PHASE C: Final Compile & Evaluation  
══════════════════════════════════════════════════════════════════════  
\[Phase C\] Using in-memory committed model (already validated)  
\[Phase C\] Skipping reload \- model topology matches snapshot  
\[hb\] after BN recal | \+8960.6s elapsed  
✅ recompiled FINAL eval graph (no ChannelGate x13) \+ warm-up complete

\[Eval Top1\]: 100%|██████████| 2000/2000 \[00:26\<00:00, 75.65it/s\] 

\[hb\] after post eval | \+132.6s elapsed

══════════════════════════════════════════════════════════════════════  
PRUNING COMPLETE — SUMMARY (Global/Hybrid)  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Δ           %         
────────────────────────────────────────────────────────────────────  
features.40             512 → 510               −2          0.39%     
features.37             512 → 498               −14         2.73%     
features.34             512 → 512               −0          0.00%     
features.30             512 → 128               −384        75.00%    
features.27             512 → 163               −349        68.16%    
features.24             512 → 328               −184        35.94%    
features.20             256 → 256               −0          0.00%     
features.17             256 → 256               −0          0.00%     
features.14             256 → 232               −24         9.38%     
features.10             128 → 120               −8          6.25%     
features.7              128 → 112               −16         12.50%    
features.3              64 → 64                 −0          0.00%     
features.0              64 → 56                 −8          12.50%    
──────────────────────────────────────────────────────────────────────  
Total channels (all pruned layers) 4,224 → 3,235  (−989)  
──────────────────────────────────────────────────────────────────────  
Round-by-round deltas (removed / layer):  
  R1: features.40=2 features.37=14 features.30=5 features.27=6 features.24=5  
  R2: features.30=4 features.27=4 features.24=24  
  R3: features.30=2 features.27=2 features.24=27  
  R4: features.30=22 features.27=10  
  R5: features.30=32  
  R6: features.30=32  
  R7: features.30=31  
  R8: features.30=15 features.27=16  
  R9: features.30=30  
  R10: features.30=27 features.27=3  
  R11: features.30=24 features.27=7  
  R12: features.30=27 features.27=3  
  R13: features.30=29  
  R14: features.30=3 features.27=28  
  R15: features.27=32  
  R16: features.27=31  
  R17: features.27=30  
  R18: features.27=30  
  R19: features.30=10 features.27=20  
  R20: features.30=11 features.27=17  
  R21: features.30=21 features.27=9  
  R22: features.30=3 features.27=1  
  R23: features.30=12  
  R24: features.30=19 features.27=11  
  R25: features.30=23 features.24=7  
  R26: features.30=2 features.27=12 features.24=18  
  R27: features.27=9 features.24=15  
  R28: features.27=2 features.24=12  
  R29: features.24=10  
  R30: features.27=5 features.24=13  
  R31: —  
  R32: features.27=4  
  R33: features.27=14  
  R34: —  
  R35: —  
  R36: features.27=2 features.24=4  
  R37: features.27=2  
  R38: features.27=2  
  R39: features.24=2  
  R40: features.27=4  
  R41: features.24=2  
  R42: features.27=1 features.24=3  
  R43: features.27=2  
  R44: features.24=6  
  R45: features.27=2 features.24=18  
  R46: —  
  R47: features.27=8  
  R48: features.27=2  
  R49: features.27=2  
  R50: —  
  R51: features.24=6  
  R52: features.27=2  
  R53: features.27=4  
  R54: features.27=3 features.24=3  
  R55: —  
  R56: —  
  R57: features.27=2  
  R58: features.27=2  
  R59: —  
  R60: features.24=2  
  R61: —  
  R62: —  
  R63: features.27=1 features.24=1  
  R64: features.27=2  
  R65: —  
  R66: features.24=2  
  R67: —  
  R68: —  
  R69: —  
  R70: —  
  R71: —  
  R72: —  
  R73: —  
  R74: features.24=4  
  R75: —  
──────────────────────────────────────────────────────────────────────  
Model-wide totals (params, FLOPs\*)  
Metric              Before → After                  Δ                 
────────────────────────────────────────────────────────────────────  
Params total        134,277,186 → 127,351,591       \-6,925,595        
Conv params (Σ)     14,723,136 → 8,198,949          \-6,524,187        
Linear1 params      102,764,544 → 102,363,136       \-401,408          
Conv FLOPs\* (Σ)     15,346,630,656.0 → 10,462,968,432.0  \-4,883,662,224.0  
Linear1 FLOPs\*      102,760,448.0 → 102,359,040.0   \-401,408.0      

\======================================================================  
DETAILED TIMING BREAKDOWN  
\======================================================================

📊 PHASE-LEVEL SUMMARY  
\----------------------------------------------------------------------  
  Baseline \+ Cache              :    43.79s  (  0.5%)  
  Phase A (Pruning)             :  8892.57s  ( 97.3%)  
  Phase A.5 (Alignment)         :    52.11s  (  0.6%)  
  Phase B (Linear1)             :     0.00s  (  0.0%)  
  Phase C (Strip+Compile)       :   106.16s  (  1.2%)  
  Phase C (BN+Eval)             :    26.97s  (  0.3%)  
  Total Measured                :  9121.60s  ( 99.9%)  
  Unmeasured Residual           :    13.11s  (  0.1%)  
  TOTAL RUNTIME                 :  9134.72s  (100.0%)

📊 PER-ROUND BREAKDOWN  
\----------------------------------------------------------------------  
Round         Total      Score     Select    Surgery     Recomp  
\----------------------------------------------------------------------  
R1           339.3s     295.9s       0.0s      43.4s       0.0s  
R2           256.8s     208.0s       0.0s      48.8s       0.0s  
R3           204.0s     156.8s       0.0s      47.1s       0.0s  
R4           204.2s     156.6s       0.0s      47.6s       0.0s  
R5           174.1s     128.9s       0.0s      45.2s       0.0s  
R6           145.3s     101.4s       0.0s      43.9s       0.0s  
R7           240.6s     101.2s       0.0s      43.2s       0.0s  
R8           145.5s     100.5s       0.0s      45.0s       0.0s  
R9           174.7s     128.5s       0.0s      46.2s       0.0s  
R10          141.9s     100.6s       0.0s      41.3s       0.0s  
R11          236.9s     128.6s       0.0s      39.1s       0.0s  
R12          140.0s     101.4s       0.0s      38.5s       0.0s  
R13          162.4s     127.8s       0.0s      34.5s       0.0s  
R14          141.6s      99.2s       0.0s      42.3s       0.0s  
R15          169.4s     126.9s       0.0s      42.5s       0.0s  
R16          141.4s     100.3s       0.0s      41.1s       0.0s  
R17          138.9s      99.9s       0.0s      38.9s       0.0s  
R18          138.8s     100.1s       0.0s      38.7s       0.0s  
R19          109.9s      73.8s       0.0s      36.0s       0.0s  
R20          129.9s      92.5s       0.0s      37.5s       0.0s  
R21          135.3s     102.4s       0.0s      32.9s       0.0s  
R22          134.7s     126.5s       0.0s       8.1s       0.0s  
R23          143.8s     126.5s       0.0s      17.3s       0.0s  
R24          134.7s     102.4s       0.0s      32.3s       0.0s  
R25          138.4s     105.9s       0.0s      32.4s       0.0s  
R26          255.0s     132.9s       0.0s      36.4s       0.0s  
R27          173.7s     142.5s       0.0s      31.2s       0.0s  
R28          144.7s     123.8s       0.0s      20.8s       0.0s  
R29          138.4s     123.3s       0.0s      15.1s       0.0s  
R30          121.4s      95.5s       0.0s      25.8s       0.0s  
R31          127.1s     122.6s       0.0s       4.5s       0.0s  
R32           51.9s      44.4s       0.0s       7.4s       0.0s  
R33          115.7s      95.6s       0.0s      20.1s       0.0s  
R34           99.9s      96.2s       0.0s       3.7s       0.0s  
R35           49.2s      45.5s       0.0s       3.7s       0.0s  
R36           49.1s      38.9s       0.0s      10.2s       0.0s  
R37          128.4s     122.2s       0.0s       6.1s       0.0s  
R38           98.8s      93.4s       0.0s       5.4s       0.0s  
R39          103.8s      98.0s       0.0s       5.7s       0.0s  
R40          102.6s      93.7s       0.0s       8.9s       0.0s  
R41          102.5s      96.4s       0.0s       6.1s       0.0s  
R42          102.7s      94.2s       0.0s       8.5s       0.0s  
R43          127.3s     121.0s       0.0s       6.3s       0.0s  
R44          106.0s      95.8s       0.0s      10.2s       0.0s  
R45          124.1s      96.9s       0.0s      27.2s       0.0s  
R46          126.9s     122.8s       0.0s       4.1s       0.0s  
R47           58.2s      46.5s       0.0s      11.7s       0.0s  
R48          102.2s      96.7s       0.0s       5.5s       0.0s  
R49           99.1s      93.2s       0.0s       5.8s       0.0s  
R50          101.0s      97.3s       0.0s       3.7s       0.0s  
R51           55.8s      45.9s       0.0s       9.9s       0.0s  
R52          102.8s      97.0s       0.0s       5.8s       0.0s  
R53          100.9s      93.6s       0.0s       7.2s       0.0s  
R54          107.6s      97.8s       0.0s       9.8s       0.0s  
R55          129.5s     125.0s       0.0s       4.5s       0.0s  
R56           50.1s      46.4s       0.0s       3.7s       0.0s  
R57           51.8s      46.3s       0.0s       5.5s       0.0s  
R58          101.9s      96.6s       0.0s       5.3s       0.0s  
R59           97.6s      93.9s       0.0s       3.7s       0.0s  
R60           51.3s      45.6s       0.0s       5.6s       0.0s  
R61           98.2s      94.2s       0.0s       4.0s       0.0s  
R62           42.5s      38.8s       0.0s       3.7s       0.0s  
R63           53.1s      46.8s       0.0s       6.3s       0.0s  
R64          127.9s     122.2s       0.0s       5.7s       0.0s  
R65          102.4s      98.3s       0.0s       4.0s       0.0s  
R66           44.6s      38.9s       0.0s       5.7s       0.0s  
R67          102.0s      98.1s       0.0s       4.0s       0.0s  
R68           42.6s      38.9s       0.0s       3.7s       0.0s  
R69           48.4s      44.7s       0.0s       3.7s       0.0s  
R70           48.0s      44.4s       0.0s       3.7s       0.0s  
R71           50.2s      46.5s       0.0s       3.6s       0.0s  
R72           49.1s      44.7s       0.0s       4.4s       0.0s  
R73           50.2s      46.6s       0.0s       3.7s       0.0s  
R74           53.4s      45.8s       0.0s       7.6s       0.0s  
R75           98.4s      94.4s       0.0s       3.9s       0.0s

📊 PHASE C BREAKDOWN  
\----------------------------------------------------------------------  
  Strip ChannelGates :     0.00s  
  torch.compile()    :   106.16s  
  BN Recalibration   :     0.53s  
  Final Evaluation   :    26.44s  
  Phase C Total      :   133.13s

📊 ALIGNMENT SWEEP  
\----------------------------------------------------------------------  
  Total Alignment Time:    52.11s  
\======================================================================

TIMING (Raw)  
  alignment\_total\_s: 52.11  
  baseline\_eval\_s: 40.23  
  bn\_recalibrate\_s: 0.53  
  eval\_cache\_s: 3.55  
  global\_score\_s\_R1: 295.85  
  global\_score\_s\_R10: 100.62  
  global\_score\_s\_R11: 128.57  
  global\_score\_s\_R12: 101.42  
  global\_score\_s\_R13: 127.84  
  global\_score\_s\_R14: 99.23  
  global\_score\_s\_R15: 126.86  
  global\_score\_s\_R16: 100.31  
  global\_score\_s\_R17: 99.90  
  global\_score\_s\_R18: 100.05  
  global\_score\_s\_R19: 73.80  
  global\_score\_s\_R2: 208.04  
  global\_score\_s\_R20: 92.46  
  global\_score\_s\_R21: 102.35  
  global\_score\_s\_R22: 126.55  
  global\_score\_s\_R23: 126.52  
  global\_score\_s\_R24: 102.41  
  global\_score\_s\_R25: 105.91  
  global\_score\_s\_R26: 132.91  
  global\_score\_s\_R27: 142.47  
  global\_score\_s\_R28: 123.81  
  global\_score\_s\_R29: 123.29  
  global\_score\_s\_R3: 156.85  
  global\_score\_s\_R30: 95.53  
  global\_score\_s\_R31: 122.58  
  global\_score\_s\_R32: 44.43  
  global\_score\_s\_R33: 95.55  
  global\_score\_s\_R34: 96.16  
  global\_score\_s\_R35: 45.53  
  global\_score\_s\_R36: 38.93  
  global\_score\_s\_R37: 122.23  
  global\_score\_s\_R38: 93.39  
  global\_score\_s\_R39: 98.04  
  global\_score\_s\_R4: 156.58  
  global\_score\_s\_R40: 93.67  
  global\_score\_s\_R41: 96.37  
  global\_score\_s\_R42: 94.22  
  global\_score\_s\_R43: 120.97  
  global\_score\_s\_R44: 95.80  
  global\_score\_s\_R45: 96.86  
  global\_score\_s\_R46: 122.81  
  global\_score\_s\_R47: 46.50  
  global\_score\_s\_R48: 96.68  
  global\_score\_s\_R49: 93.23  
  global\_score\_s\_R5: 128.89  
  global\_score\_s\_R50: 97.29  
  global\_score\_s\_R51: 45.89  
  global\_score\_s\_R52: 96.95  
  global\_score\_s\_R53: 93.60  
  global\_score\_s\_R54: 97.83  
  global\_score\_s\_R55: 124.97  
  global\_score\_s\_R56: 46.37  
  global\_score\_s\_R57: 46.34  
  global\_score\_s\_R58: 96.57  
  global\_score\_s\_R59: 93.87  
  global\_score\_s\_R6: 101.37  
  global\_score\_s\_R60: 45.63  
  global\_score\_s\_R61: 94.20  
  global\_score\_s\_R62: 38.82  
  global\_score\_s\_R63: 46.76  
  global\_score\_s\_R64: 122.20  
  global\_score\_s\_R65: 98.32  
  global\_score\_s\_R66: 38.90  
  global\_score\_s\_R67: 98.08  
  global\_score\_s\_R68: 38.93  
  global\_score\_s\_R69: 44.72  
  global\_score\_s\_R7: 101.20  
  global\_score\_s\_R70: 44.37  
  global\_score\_s\_R71: 46.53  
  global\_score\_s\_R72: 44.73  
  global\_score\_s\_R73: 46.55  
  global\_score\_s\_R74: 45.84  
  global\_score\_s\_R75: 94.42  
  global\_score\_s\_R8: 100.46  
  global\_score\_s\_R9: 128.47  
  phaseA\_total\_s: 8892.57  
  phaseB\_total\_s: 0.00  
  phaseC\_compile\_s: 106.16  
  phaseC\_strip\_gates\_s: 0.00  
  post\_eval\_s: 26.44  
  recompile\_s\_R1: 0.00  
  recompile\_s\_R10: 0.00  
  recompile\_s\_R11: 0.00  
  recompile\_s\_R12: 0.00  
  recompile\_s\_R13: 0.00  
  recompile\_s\_R14: 0.00  
  recompile\_s\_R15: 0.00  
  recompile\_s\_R16: 0.00  
  recompile\_s\_R17: 0.00  
  recompile\_s\_R18: 0.00  
  recompile\_s\_R19: 0.00  
  recompile\_s\_R2: 0.00  
  recompile\_s\_R20: 0.00  
  recompile\_s\_R21: 0.00  
  recompile\_s\_R22: 0.00  
  recompile\_s\_R23: 0.00  
  recompile\_s\_R24: 0.00  
  recompile\_s\_R25: 0.00  
  recompile\_s\_R26: 0.00  
  recompile\_s\_R27: 0.00  
  recompile\_s\_R28: 0.00  
  recompile\_s\_R29: 0.00  
  recompile\_s\_R3: 0.00  
  recompile\_s\_R30: 0.00  
  recompile\_s\_R32: 0.00  
  recompile\_s\_R33: 0.00  
  recompile\_s\_R36: 0.00  
  recompile\_s\_R37: 0.00  
  recompile\_s\_R38: 0.00  
  recompile\_s\_R39: 0.00  
  recompile\_s\_R4: 0.00  
  recompile\_s\_R40: 0.00  
  recompile\_s\_R41: 0.00  
  recompile\_s\_R42: 0.00  
  recompile\_s\_R43: 0.00  
  recompile\_s\_R44: 0.00  
  recompile\_s\_R45: 0.00  
  recompile\_s\_R47: 0.00  
  recompile\_s\_R48: 0.00  
  recompile\_s\_R49: 0.00  
  recompile\_s\_R5: 0.00  
  recompile\_s\_R51: 0.00  
  recompile\_s\_R52: 0.00  
  recompile\_s\_R53: 0.00  
  recompile\_s\_R54: 0.00  
  recompile\_s\_R57: 0.00  
  recompile\_s\_R58: 0.00  
  recompile\_s\_R6: 0.00  
  recompile\_s\_R60: 0.00  
  recompile\_s\_R63: 0.00  
  recompile\_s\_R64: 0.00  
  recompile\_s\_R66: 0.00  
  recompile\_s\_R7: 0.00  
  recompile\_s\_R74: 0.00  
  recompile\_s\_R8: 0.00  
  recompile\_s\_R9: 0.00  
  round\_total\_s\_R1: 339.27  
  round\_total\_s\_R10: 141.94  
  round\_total\_s\_R11: 236.95  
  round\_total\_s\_R12: 139.99  
  round\_total\_s\_R13: 162.42  
  round\_total\_s\_R14: 141.56  
  round\_total\_s\_R15: 169.42  
  round\_total\_s\_R16: 141.41  
  round\_total\_s\_R17: 138.87  
  round\_total\_s\_R18: 138.76  
  round\_total\_s\_R19: 109.87  
  round\_total\_s\_R2: 256.84  
  round\_total\_s\_R20: 129.95  
  round\_total\_s\_R21: 135.28  
  round\_total\_s\_R22: 134.68  
  round\_total\_s\_R23: 143.81  
  round\_total\_s\_R24: 134.72  
  round\_total\_s\_R25: 138.39  
  round\_total\_s\_R26: 255.05  
  round\_total\_s\_R27: 173.67  
  round\_total\_s\_R28: 144.65  
  round\_total\_s\_R29: 138.41  
  round\_total\_s\_R3: 203.95  
  round\_total\_s\_R30: 121.36  
  round\_total\_s\_R31: 127.13  
  round\_total\_s\_R32: 51.88  
  round\_total\_s\_R33: 115.71  
  round\_total\_s\_R34: 99.86  
  round\_total\_s\_R35: 49.24  
  round\_total\_s\_R36: 49.12  
  round\_total\_s\_R37: 128.37  
  round\_total\_s\_R38: 98.84  
  round\_total\_s\_R39: 103.77  
  round\_total\_s\_R4: 204.24  
  round\_total\_s\_R40: 102.61  
  round\_total\_s\_R41: 102.50  
  round\_total\_s\_R42: 102.70  
  round\_total\_s\_R43: 127.33  
  round\_total\_s\_R44: 106.01  
  round\_total\_s\_R45: 124.11  
  round\_total\_s\_R46: 126.92  
  round\_total\_s\_R47: 58.22  
  round\_total\_s\_R48: 102.22  
  round\_total\_s\_R49: 99.06  
  round\_total\_s\_R5: 174.07  
  round\_total\_s\_R50: 100.98  
  round\_total\_s\_R51: 55.84  
  round\_total\_s\_R52: 102.82  
  round\_total\_s\_R53: 100.86  
  round\_total\_s\_R54: 107.60  
  round\_total\_s\_R55: 129.46  
  round\_total\_s\_R56: 50.06  
  round\_total\_s\_R57: 51.83  
  round\_total\_s\_R58: 101.94  
  round\_total\_s\_R59: 97.55  
  round\_total\_s\_R6: 145.26  
  round\_total\_s\_R60: 51.28  
  round\_total\_s\_R61: 98.22  
  round\_total\_s\_R62: 42.49  
  round\_total\_s\_R63: 53.07  
  round\_total\_s\_R64: 127.95  
  round\_total\_s\_R65: 102.38  
  round\_total\_s\_R66: 44.59  
  round\_total\_s\_R67: 102.05  
  round\_total\_s\_R68: 42.61  
  round\_total\_s\_R69: 48.39  
  round\_total\_s\_R7: 240.62  
  round\_total\_s\_R70: 48.04  
  round\_total\_s\_R71: 50.20  
  round\_total\_s\_R72: 49.11  
  round\_total\_s\_R73: 50.23  
  round\_total\_s\_R74: 53.45  
  round\_total\_s\_R75: 98.36  
  round\_total\_s\_R8: 145.47  
  round\_total\_s\_R9: 174.66  
  selection\_s\_R1: 0.03  
  selection\_s\_R10: 0.03  
  selection\_s\_R11: 0.02  
  selection\_s\_R12: 0.02  
  selection\_s\_R13: 0.02  
  selection\_s\_R14: 0.02  
  selection\_s\_R15: 0.02  
  selection\_s\_R16: 0.02  
  selection\_s\_R17: 0.02  
  selection\_s\_R18: 0.02  
  selection\_s\_R19: 0.02  
  selection\_s\_R2: 0.03  
  selection\_s\_R20: 0.02  
  selection\_s\_R21: 0.02  
  selection\_s\_R22: 0.02  
  selection\_s\_R23: 0.02  
  selection\_s\_R24: 0.02  
  selection\_s\_R25: 0.02  
  selection\_s\_R26: 0.02  
  selection\_s\_R27: 0.02  
  selection\_s\_R28: 0.02  
  selection\_s\_R29: 0.02  
  selection\_s\_R3: 0.03  
  selection\_s\_R30: 0.02  
  selection\_s\_R31: 0.02  
  selection\_s\_R32: 0.02  
  selection\_s\_R33: 0.02  
  selection\_s\_R34: 0.02  
  selection\_s\_R35: 0.02  
  selection\_s\_R36: 0.02  
  selection\_s\_R37: 0.02  
  selection\_s\_R38: 0.02  
  selection\_s\_R39: 0.02  
  selection\_s\_R4: 0.03  
  selection\_s\_R40: 0.02  
  selection\_s\_R41: 0.02  
  selection\_s\_R42: 0.02  
  selection\_s\_R43: 0.02  
  selection\_s\_R44: 0.02  
  selection\_s\_R45: 0.02  
  selection\_s\_R46: 0.02  
  selection\_s\_R47: 0.02  
  selection\_s\_R48: 0.02  
  selection\_s\_R49: 0.02  
  selection\_s\_R5: 0.03  
  selection\_s\_R50: 0.02  
  selection\_s\_R51: 0.02  
  selection\_s\_R52: 0.02  
  selection\_s\_R53: 0.02  
  selection\_s\_R54: 0.02  
  selection\_s\_R55: 0.02  
  selection\_s\_R56: 0.02  
  selection\_s\_R57: 0.02  
  selection\_s\_R58: 0.02  
  selection\_s\_R59: 0.02  
  selection\_s\_R6: 0.03  
  selection\_s\_R60: 0.02  
  selection\_s\_R61: 0.02  
  selection\_s\_R62: 0.02  
  selection\_s\_R63: 0.03  
  selection\_s\_R64: 0.02  
  selection\_s\_R65: 0.02  
  selection\_s\_R66: 0.02  
  selection\_s\_R67: 0.02  
  selection\_s\_R68: 0.02  
  selection\_s\_R69: 0.02  
  selection\_s\_R7: 0.03  
  selection\_s\_R70: 0.02  
  selection\_s\_R71: 0.02  
  selection\_s\_R72: 0.02  
  selection\_s\_R73: 0.02  
  selection\_s\_R74: 0.02  
  selection\_s\_R75: 0.02  
  selection\_s\_R8: 0.02  
  selection\_s\_R9: 0.03  
  surgery\_guard\_s\_R1: 43.39  
  surgery\_guard\_s\_R10: 41.29  
  surgery\_guard\_s\_R11: 39.14  
  surgery\_guard\_s\_R12: 38.54  
  surgery\_guard\_s\_R13: 34.55  
  surgery\_guard\_s\_R14: 42.30  
  surgery\_guard\_s\_R15: 42.53  
  surgery\_guard\_s\_R16: 41.08  
  surgery\_guard\_s\_R17: 38.94  
  surgery\_guard\_s\_R18: 38.68  
  surgery\_guard\_s\_R19: 36.04  
  surgery\_guard\_s\_R2: 48.77  
  surgery\_guard\_s\_R20: 37.46  
  surgery\_guard\_s\_R21: 32.90  
  surgery\_guard\_s\_R22: 8.10  
  surgery\_guard\_s\_R23: 17.26  
  surgery\_guard\_s\_R24: 32.28  
  surgery\_guard\_s\_R25: 32.45  
  surgery\_guard\_s\_R26: 36.39  
  surgery\_guard\_s\_R27: 31.17  
  surgery\_guard\_s\_R28: 20.82  
  surgery\_guard\_s\_R29: 15.09  
  surgery\_guard\_s\_R3: 47.07  
  surgery\_guard\_s\_R30: 25.81  
  surgery\_guard\_s\_R31: 4.53  
  surgery\_guard\_s\_R32: 7.43  
  surgery\_guard\_s\_R33: 20.14  
  surgery\_guard\_s\_R34: 3.68  
  surgery\_guard\_s\_R35: 3.69  
  surgery\_guard\_s\_R36: 10.17  
  surgery\_guard\_s\_R37: 6.11  
  surgery\_guard\_s\_R38: 5.43  
  surgery\_guard\_s\_R39: 5.71  
  surgery\_guard\_s\_R4: 47.62  
  surgery\_guard\_s\_R40: 8.92  
  surgery\_guard\_s\_R41: 6.11  
  surgery\_guard\_s\_R42: 8.46  
  surgery\_guard\_s\_R43: 6.33  
  surgery\_guard\_s\_R44: 10.18  
  surgery\_guard\_s\_R45: 27.23  
  surgery\_guard\_s\_R46: 4.08  
  surgery\_guard\_s\_R47: 11.70  
  surgery\_guard\_s\_R48: 5.52  
  surgery\_guard\_s\_R49: 5.80  
  surgery\_guard\_s\_R5: 45.15  
  surgery\_guard\_s\_R50: 3.67  
  surgery\_guard\_s\_R51: 9.93  
  surgery\_guard\_s\_R52: 5.85  
  surgery\_guard\_s\_R53: 7.24  
  surgery\_guard\_s\_R54: 9.75  
  surgery\_guard\_s\_R55: 4.48  
  surgery\_guard\_s\_R56: 3.67  
  surgery\_guard\_s\_R57: 5.47  
  surgery\_guard\_s\_R58: 5.35  
  surgery\_guard\_s\_R59: 3.67  
  surgery\_guard\_s\_R6: 43.87  
  surgery\_guard\_s\_R60: 5.63  
  surgery\_guard\_s\_R61: 4.00  
  surgery\_guard\_s\_R62: 3.66  
  surgery\_guard\_s\_R63: 6.29  
  surgery\_guard\_s\_R64: 5.72  
  surgery\_guard\_s\_R65: 4.03  
  surgery\_guard\_s\_R66: 5.67  
  surgery\_guard\_s\_R67: 3.95  
  surgery\_guard\_s\_R68: 3.66  
  surgery\_guard\_s\_R69: 3.65  
  surgery\_guard\_s\_R7: 43.20  
  surgery\_guard\_s\_R70: 3.66  
  surgery\_guard\_s\_R71: 3.65  
  surgery\_guard\_s\_R72: 4.36  
  surgery\_guard\_s\_R73: 3.66  
  surgery\_guard\_s\_R74: 7.58  
  surgery\_guard\_s\_R75: 3.92  
  surgery\_guard\_s\_R8: 44.98  
  surgery\_guard\_s\_R9: 46.16  
  total\_s: 9134.72

PERF SUMMARY  
Latency per sample             20.116 ms → 13.221 ms (1.52×)  
Optimization overhead (s)      9068.04  
FLOPs\* note                    per-image MACs proxy  
──────────────────────────────────────────────────────────────────────  
HC COST PROFILE  
  heap\_pops: 0  
  heap\_pushes: 0  
  pairs\_sim\_recomputed: 0  
  benefit\_evals: 0  
  benefit\_eval\_s: 0.00  
  sim\_update\_s: 0.00  
  heap\_ops\_s: 0.00  
──────────────────────────────────────────────────────────────────────

# Summary 1

\================================================================================  
ACCURACY COMPARISON: Baseline vs Post-Pruning  
\================================================================================

📊 OVERALL ACCURACY  
\--------------------------------------------------------------------------------  
  Baseline:      97.95%  
  Post-Pruning:  95.30%  
  Drop:          2.65% (2.7% relative)  
  Status:        ⚠️ DEGRADED

📊 PER-CLASS ACCURACY  
\--------------------------------------------------------------------------------  
  Class Baseline Post-Pruning Abs Drop Rel Drop Status  
Class 0   97.60%       95.50%    2.10%     2.2%      ✅  
Class 1   98.30%       95.10%    3.20%     3.3%      ✅

📈 SUMMARY STATISTICS  
\--------------------------------------------------------------------------------  
  Max per-class drop:  3.20%  
  Avg per-class drop:  2.65%  
  Classes affected:    2/2

🗜️ MODEL COMPRESSION  
\--------------------------------------------------------------------------------  
  Parameters:      134,277,186 → 127,351,591  
  Reduction:       5.2%  
  Latency:         20.116ms → 13.221ms  
  Speedup:         1.52×

![][image1]  
\================================================================================  
✅ Comparison complete\!  
\================================================================================

[image1]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAloAAADUCAYAAABEfo1rAAAv6ElEQVR4Xu2dC7SdVXmuRaDcdAABkQqIFIEBsYBwpCMEgdajiIOAtIBUCqh44X4RBQ4FQSpYCwdpRRRrAUFEjRAuhSpyEWi8cCl3chIRwXBTgYgghEiYx28y/sXaT9ZOmHPv/WW+2d8zxjP+tf5/7Z1kf3u971z/uuQ1KQiCIAiCIBgTXsMdQRAEQRAEwegQC60gCIIgCIIxIhZaQRAEQRAEY0QstIIhXH/99Xm77777Dtk/3nnNa+KuEgSLi7j/jYz4+S1e4qcvzJ/92Z+lf/zHf0zHHXdcuuSSS3i4ikUttN7ylrdw12LhM5/5TNpggw3Sv/zLv7iEyPPPP89dQRAshHPPPTeddNJJ6d///d/Teuutx8PD8txzz+X79H/8x3+kjTbaKM2ePXtU7uNXX311M/ll/56TTz45fe5znxuVf9uiiPxavIz9hAMXugB53ete19s3ceLEdM8996RNNtkknXnmmWmppZbK++2Ovd122+XLm222Wfra176W1l133Xx9YQutn/70p3lr38+w4LKv+8pXvpKv33nnnWm11VZLZ599dr7e/z26MNl4443TZz/72XT77benAw88MJ1++um9YyeeeGLaeuut07/+678O+ZrHHnssB3bHrFmz0kc+8pHe9Y5ll102/du//Vvv62xrf1dbkB577LH5WPczsL/3Kquskv7yL/8y/zuMY445Jv85K6+8cu/rN9988/T5z3++9z2tML7+9a+nd7zjHb3bfPnLX+4dt+/7xje+Mf+87WcfBOMVW2jdcsst+XJ3/7D7n93/u7yyHDrkkEPSpZde2vu6QQuPbt/73//+dOqpp/auv/DCC3mxYt/zwQcfzPd1y49PfepT/V+e6e7773vf+/LW/n5ve9vb0kc/+tF83XLghBNOSIceemi+3mWkYffrX/7ylzlP/vmf/zn99re/TZ/85CfzAz3LMuNDH/pQ2nHHHdMuu+ySr3d/x5tvvjmdf/75ve/V5U0/jz/+eHr961+f87B70Gxf32XWBz/4wbT33nvnf2d3zLLK/l533313mjp1an7waTn3hz/8oXebL33pS73LxoYbbpgXvpbDL730Uv7ellWHH35473b/9E//lP7iL/4iPfHEE3lfMHIW/I0OJLBHef3stdde6eGHH+4Flt3BZs6cme9IFgpm/520n3nz5uVFh7GwhdYb3vCGvF1jjTXylt+H1wcttP76r/+6t8946qmn0gEHHJAv8+uPPvro9Pvf/z5tueWWQ/ZfcMEFebFD5s+fn7cXXXRR3nbfz34mFs7GGWeckbcWUBY0/bczLFw23XTTBfZ3l/l3vO+++/LWFoNHHnlkb8Fq7Lrrrr3LQTDesIWM3V/M73//+3kR8fOf/zxnkRW90b+Y6eB9bNC+b37zm+mOO+5IDzzwQG9hYdjtuhwgtqAw7AGZwe/J64MWWh/+8IdfucGfePLJJ/ODMaNbyHV84AMfyFt74NWPLWSILYA6mDWWWbaQMl772tcOOWasuOKKvcuWX/2Lpo7usi0kOz7+8Y/nfO0/3v81RxxxRO9yMDIW/I0OJOk/Jf7HP/5xyNmrH/7whz27fR12x7U7sZ2JMha20OpC07zuuusWCCZet0d4Hd2xgw46qLfPguyqq67Kj9aMLkT6efe7350fpfZjC8hBZ7Q6LICN7s+0f1MXVBb+Rv+CqLudfc8f/OAH+Uxg/35efuc735nWWmutfNl+1h277bbbkO87qESCYLzQf0bL+MQnPpEXXP1Z1N1HLG8GlX1Ht89yyhYeX/jCF3pZZQsXyw578GmLLFsgDPc9OrvrPN7P9ttv37vcLbS6B2z2YM/Ortm/p7vPd5nQ8eKLL+btmmuuOWS/ZQxZbrnlepf59xt0ZpDZtN9+++UzbHa2rMtu3sb4yU9+kh+4WsbtsMMOCxzv/5pBHRDUseBvYyBD9xSe0f+oxh51bbXVVvmyhcWjjz7aO2b035m6xVC3b7iFlgXLjTfe2LtuZ8DsabQ5c+b09m277bbpoYce6l23R5D2dKL9+d33719odY9Eu7+7hSUfjS6zzDLp4osvHrLPsO/XLXK64PrWt76Vt5MnT+7dxhhuoWXf9+mnn+49Iu0YFDrd5e7P7BaF9qjQOOqoo/LiMxZaQfAyXGjdf//9vQdV3dnkQfeR/fffPz9lZlge9L9Gq9vafdbu13b/NezMTP/ThVdeeWXvsjHoLJI9Vdf/2iW+jqz7fvbAjQutv/3bv+1lVXef78+Ljt133z3ddttt3J3PfndYttpZqB//+Mf5eveguft+C1to/epXv8oLvgkTJuTrxsIWWv3X7Uz/Kaeckq/3PzDvYAcE9Sz4mxFU88wzz+QXb1pQGPZL22l30n7sabhuMWT039YeCdlxe07e+PM///Pe7cYb/a/dGE36F0RBEARjAZ9OHC24cAraJqY1itgvv53Fse2FF16Y93XvoOnHHuXMnTs3P7qzd84Z/Y/s7EXi9oJv+7obbrghv5hyPGKvteLPbrSIhVYQBGOJnWG/7LLLuHtUGKtcDMaGqmlZ+dtZlmnTpuXrxx9/fFp++eXz4sCwBUT3zq3xhL2DZemll853gve85z15ny2kdt555yG3+853vpN/ft0ZLMNOF9vX2iMgO6O1+uqr5zNatt9ODdv3DoKgjp122ql3X7Onrex1M11e2QuaLa/sjHQQBMFoU7XQ6rCF1i9+8Yve21vtNTr22Scd/Z/tZGdw7Pl0e02PbZdEbQFqWwt0e71Od7k7bouuGTNm5Lfy2nV7YactyLrj06dPH3J7exuxbe2jBOwdO/zzwnC8yHfZ1tAttLqt5ZXRvePWHuh0jIe8CsNwbGRejXihZYuD7sXW9pSYfQhbx1lnndW73AWXvXjPwmtJ1D5Pyl7YbS/ktOv2Ikh78WR33ALeXhxuH8NgbzHec889e8fe9KY3Za+99trePnvHnW1tMWaLNP55YTheHI2nSrjQsrwyurfWdx9fYoyHvArDcGxkXo0ovWyhZafhTzvttHzd3qJqnyt066235uuPPPJI/80zFl5BMB6xd4B2Ty3buxftdWL2eUJ/9Vd/NeR2dkd961vfmm9nb4k37LK9fbw762Jnjrs7c/e5X0syDK4auu/Rvd2+e0t9t3/QC5cjr4IgKIV5NfL0KiSCKxiv8DV8ttCyT6a36/xYC1t82X77MFn7MFT7b5YM22efhdO9hs/+C6bx8Bo+BpcXkVdBMDLsIzSWdLvPTOtgXrmnVwRXMN6xF17bhwt22J2ye5dqP/bBi7Yws7Nf3ed12W27M8W2OLPF1hZbbJGfrr788sv7v3yJgsHlReRV4M3h1x+5RGjYM1xclCyJ8r8rYl65p1dNcO007f2hmMGC2Ie12pmn7k5oW/uEZtvaU/D2AYym/TcZ9noh2z9lypTebfufOjS6/9dypZVWyme1fv3rX/eOLWkwuLyoySsWjqrB4oFzUNUWIPbxRuMF+/d2MK/c06smuFjiYfsGwWjC4PKiJq9YOKoGiwfOQdXubE8LfPGLX8zb7iOpxoJYaIXuBsFowuDyoiavWDiqBosHzkHV/oUWjy3K4bDXq9rHSa2zzjo8tFC6hdZYEgut0N0gGE0YXF7U5BVLQ9Vg8cA5qDoWCy3DPljY3pVt2H9t98Y3vjFf/od/+If8IcT2f1Payyns8tvf/vZ8rP+MlmXJf/7nf6bddtst7+tu2/2/v7XEQit015P1znomFLMUBpcXNXnF0lB1ytQ/LDEqwTmo+qFLn0ozHns2zXryxbT/Dz9ZpH3NwlzxT4uj73z/pnTxNT9Nh/2fE/O+H/zsvjR5+/+dzvzG99LeHzs4/fCW/5e1Y8ee/H/z9svnX5yzxC7f+sATecvbDvLVEAut0F1PWOJh+5bC4PKiJq9YOKpysaKsEpyDqmOx0Jp+38Ppqh/fnT/z7ivfnJauuXVmWmXVCfnYBZddky666ob0sUM+lZZfYYV06Y9uTWddcEk+trCFVnfbvfY7cIE/r/PVEAut0F1PWOJh+5bC4PKiJq9YOKpysaKsEpyDqv0LLXVfDbHQCt31hCUetm8pDC4vavKKhaMqFyvKKsE5qBoLrVdwT6+a4GKJh+3rCUs8bN9SGFxe1OQVC0dVLlaUVYJzUDUWWq/gnl41wcUSD9vXE5Z42L6lMLi8qMkrFo6qXKwoqwTnoGostF7BPb1qgoslHravJyzxsH1LYXB5UZNXLBxVuVhRVgnOQdVYaL2Ce3rVBBdLPGxfT1jiYfuWwuDyoiavWDiqcrGirBKcg6r9C633XPRskVzodNq7Dk889cz0yeM+t8CxTnv3Ifftsc9H0zW3zeq949C857HnFrjdcL4aYqEVuusJSzxs31IYXF7U5BULR1UuVpRVgnNQdSwWWp0TN9sirb/hxumdf/OedO/jz6ft3/O+vJC68Irr0pfOm5oXZP233/cTh+btRhM3TVtN3jZ99JAj0/d/em/+WAfbb/liC7TNttwqXTX9rrzv4KOOz9td99wnzZgxI6244op5Pptvvnm67bbb0gorrDBkbrHQCt31hCUetm8pDC4vavKKhaMqFyvKKsE5qDoWCy37oNJlllkmfz7WjN+8kPcdeswJ6XNnnJ0O+vRx+Xp3Ruu0r56fb2+Xl1122eyHDjgsL7S678eF1k9nPpav/+jOB4YstIxDDz00b+fPn5+3q666am9mRiy0Qnc9YYmH7VsKg8uLmrxi4ajKxYqySnAOqo7FQqvft260SXrnu3bIZ7TsjNW0625OO75/93Tj3Q/1Fkyd3Rkts3+h9b8mbZO+efm1vYVW9yGm191+/wILrcMOOyxvt9hii/Q///M/cUYrXPx6whIP27cUBpcXNXnFwlGVixVlleAcVF3SXwzPTIqFVuiuJyzxsH1LYXB5UZNXLBxVuVhRVgnOQdUldaE1ceLEtMYaa6QHH3xwyP5YaIXuesISD9u3FAaXFzV5xcJRlYsVZZXgHFRdUhdawxELrdBdT1jiYfuWwuDyoiavWDiqcrGirBKcg6q7TH023Xz3rLzYUtcWUQvzd7/7Xe9F8gbzyj29aoKLJR62rycs8bB9S2FweVGTVywcVblYUVYJzkHVl3/2z+YzW+pyYUXnzZs3ZIbMK/f0qgkulnjYvp6wxMP2LYXB5UVNXrFwVOViRVklOAdVOQNlS2FeuadXTXCxxMP29YQlHrZvKQwuL2ryioWjKstGWSU4B1U5A2VLYV65p1dNcLHEw/b1hCUetm8pDC4vavKKhaMqy0ZZJTgHVTkDZUthXrmnV01wscTD9vWEJR62bykMLi9q8oqFoyrLRlklOAdVOQNlS2FeuadXTXCxxMP29YQlHrZvKQwuL2ryioWjKstGWSU4B1U5A2VLYV65p1dNcLHEw/b1hCUetm8pDC4vavKKhaMqy0ZZJTgHVTkDZUthXrmnV01wscTD9vWEJR62bykMLi9q8oqFoyrLRlklOAdVOQNlS2FeuadXTXCxxMP29YQlHrZvKQwuL2ryioWjKstGWSU4B1U5A2VLYV65p1dNcLHEw/b1hCUetm8pDC4vavKKhaMqy0ZZJTgHVTkDZUthXo1Keh133HFp+eWXTyeddFK+fvzxx+frg6gJLpZ42L6esMTD9i2FwTUSXnzxxfSWt7yll1cvvfRSzqtZs2bhlnV5xcJRlWWjrBKcg6qcgbKlMK9GJb3WXXfdvLX/0foXv/hFuv322/P1Qw89tHebuXPn5tCaPXt2/j+BSpwybddQTM5wLF3/rKdDMTnDRcngGgknn3xymjlzZs4ro/ve2267be82I8mrI647colw56nPLDFyRi3LOajKGSjLGS1K5tWopNfaa6+d7rrrrjRhwoQ0ffr09Oijj+b9e+yxR+82IwkulnjYvpzhWMoSD9uXM1yUDK6RcNFFF2Utr4zue+++++6924wkr1g4qrJslOWMWpZzUJUzUJYzWpTMq1FJr7POOitvTznllHwa/rTTTsvXLcxIzal4Pi0Vtq8nfFoqbN9SGFwjoVtgWV4Za665Zt4ut9xyvdt01OQVn0JRlU+fKKsE56AqZ6BsKcyr0UuvV0lNcLHEw/b1hCUetm8pDC4vavKKhaMqy0ZZJTgHVTkDZUthXrmnV01wscTD9vWEJR62bykMLi9q8oqFoyrLRlklOAdVOQNlS2FeuadXTXCxxMP29YQlHrZvKQwuL2ryioWjKstGWSU4B1U5A2VLYV65p1dNcLHEw/b1hCUetm8pDC4vavKKhaMqy0ZZJTgHVTkDZUthXrmnV01wscTD9vWEJR62bykMLi9q8oqFoyrLRlklOAdVOQNlS2FeuadXTXCxxMP29YQlHrZvKQwuL2ryioWjKstGWSU4B1U5A2VLYV65p1dNcLHEw/b1hCUetm8pDC4vavKKhaMqy0ZZJTgHVTkDZUthXrmnV01wscTD9vWEJR62bykMLi9q8oqFoyrLRlklOAdVOQNlS2FeuadXTXCxxMP29YQlHrZvKQwuL2ryioWjKstGWSU4B1U5A2VLYV65p1dNcLHEw/b1hCUetm8pDC4vavKKhaMqy0ZZJTgHVTkDZUthXrmnV01wscTD9vWEJR62bykMLi9q8oqFoyrLRlklOAdVOQNlS2FeuadXTXCxxMP29YQlHrZvKQwuL2ryioWjKstGWSU4B1U5A2VLYV65p1dNcLHEw/b1hCUetm8pDC4vavKKhaMqy0ZZJTgHVTkDZUthXrmnV01wscTD9vWEJR62bykMLi9q8oqFoyrLRlklOAdVOQNlS2FeuadXTXCxxMP29YQlHrZvKQwuL2ryioWjKstGWSU4B1U5A2VLYV65p1dNcLHEw/b1hCUetm8pDC4vavKKhaMqy0ZZJTgHVTkDZUthXrmnV01wscTD9vWEJR62bykMLi9q8oqFoyrLRlklOAdVOQNlS2FeuadXTXCxxMP29YQlHrZvKQwuL2ryioWjKstGWSU4B1U5A2VLYV65p1dNcLHEw/b1hCUetm8pDC4vavKKhaMqy0ZZJTgHVTkDZUthXrmnV01wscTD9vWEJR62bykMLi9q8oqFoyrLRlklOAdVOQNlS2FeuadXTXCxxMP29YQlHrZvKQwuL2ryioWjKstGWSU4B1U5A2VLYV65p1dNcLHEw/b1hCUetm8pDC4vavKKhaMqy0ZZJTgHVTkDZUthXrmnV01wscTD9vWEJR62bykMLi9q8oqFoyrLRlklOAdVOQNlS2FeuadXTXCxxMP29YQlHrZvKQwuL2ryioWjKstGWSU4B1U5A2VLYV65p1dNcLHEw/b1hCUetm8pDC4vavKKhaMqy0ZZJTgHVTkDZUthXrmnV01wscTD9vWEJR62bykMLi9q8oqFoyrLRlklOAdVOQNlS2FeuadXTXCxxMP29YQlHrZvKQwuL2ryioWjKstGWSU4B1U5A2VLYV65p1dNcLHEw/b1hCUetm8pDC4vavKKhaMqy0ZZJTgHVTkDZUthXrmnV01wscTD9vWEJR62bykMLi9q8oqFoyrLRlklOAdVOQNlS2FeuadXTXCxxMP29YQlHrZvKQwuL2ryioWjKstGWSU4B1U5A2VLYV65p1dNcLHEw/b1hCUetm8pDC4vavKKhaMqy0ZZJTgHVTkDZUthXg1Mr+uuuy595CMfSeeccw4PDeThhx9OEyZMSG9729vy9eOPPz4tv/zyuNXL1AQXSzxsX09Y4mH7lsLg6mf+/Pk5rw455JD0q1/9iocHstdee/Xy6qWXXsp5NWvWLNyqLq9YOKqybJRVgnNQlTNQthTm1QLptfvuu6d58+b1rp9yyinpa1/7Wt8tFmSbbbbpXbbQOvXUU/Pliy66qLe/oya4WOJh+3rCEg/btxQGV8faa6+drrzyyt71Bx98cJF5dfTRRw+5vuaaa+btcsstN2S/UZNXLBxVWTbKKsE5qMoZKFsK82pwev2JP/7xj2nXXXdNzz//PA8twKRJk/LWHlFOnz49Pfroo/n6Hnvs0bvN3Llzc2jNnj07PwItccq0XUMxOcOxdP2zng7F5AwXJYOLWF7ttttu6bTTTuOhBVh22WXz1vLK6L63PcjsGEleHXHdkUuEO099ZomRM2pZzkFVzkBZzmhRMq8WSK9LLrkkb9dff/28XXnllfsPD6Q7o3X44YfnM1pd2MUZrfGrJzxbErZvKQwu0uXVjBkzcGRB/v7v/z5vLa+MOKM1WD6qV1YJzkFVzkDZUphXA9Nrgw02SHPmzEmbbbZZ+s1vfsPDC3DFFVfkkOpO2dtrtAaFllETXCzxsH09YYmH7VsKg6ufb3/72zmvtthii3TggQfy8EDs9VldXtmDQ8urmTNn4lZ1ecXCUZVlo6wSnIOqnIGypTCvFkivhx56KIeQPf234YYb8vCIqQkulnjYvp6wxMP2LYXB1Y895Wd59ZnPfCZdddVVPDwiavKKhaMqy0ZZJTgHVTkDZUthXi2QXiuttFLerrvuunl79tln9x0dOTXBxRIP29cTlnjYvqUwuPq5//77e3k12tTkFQtHVZaNskpwDqpyBsqWwrxaIL3sXTubbLJJeuSRR3hoVKgJLpZ42L6esMTD9i2FwdXP3/3d3zWVVywcVVk2yirBOajKGShbCvNqgfT6/Oc/P+T61VdfnT/iYbSoCS6WeNi+nrDEw/YthcHVYS9k797lbNjrrRZ3XrFwVGXZKKsE56AqZ6BsKcyrgell7xrcfPPN08EHH5xefPFFHh4RNcHFEg/b1xOWeNi+pTC4+rHXlVpeTZ48Ob8xZzSpySsWjqosG2WV4BxU5QyULYV5NXx6jRE1wcUSD9vXE5Z42L6lMLi8qMkrFo6qLBtlleAcVOUMlC2FeeWeXjXBxRIP29cTlnjYvqUwuLyoySsWjqosG2WV4BxU5QyULYV5NTC97B08djp+LKgJLpZ42L6esMTD9i2FwUVayisWjqosG2WV4BxU5QyULYV5NWx63XbbbWnVVVfN29GkJrhY4mH7esISD9u3FAYXsZxaffXV00EHHcRDI6Imr1g4qrJslFWCc1CVM1C2FObVwPSy0FpttdV6/53F3XffjVvUUxNcLPGwfT1hiYftWwqDi1heHXnkkfny4s4rFo6qLBtlleAcVOUMlC2FeTUwveyztMaKmuBiiYft6wlLPGzfUhhcXtTkFQtHVZaNskpwDqpyBsqWwrwamF7veMc7epe32mqrviMjpya4WOJh+3rCEg/btxQG13BcfPHF3DUiavKKhaMqy0ZZJTgHVTkDZUthXg1MrwkTJvQur7LKKn1HRk5NcLHEw/b1hCUetm8pDK7hmD59OneNiJq8YuGoyrJRVgnOQVXOQNlSmFfDppf9H4ff+MY3uHvE1AQXSzxsX09Y4mH7lsLgIpZX9hqtefPm8dCIqMkrFo6qLBtlleAcVOUMlC2FeTVset17773psssuy44mNcHFEg/b1xOWeNi+pTC4SEt5xcJRlWWjrBKcg6qcgbKlMK8GptdOO+2Ufvvb36abbrop3XjjjTw8ImqCiyUetq8nLPGwfUthcBHLq/vuu6+J15SycFRl2SirBOegKmegbCnMq4Hptc022+Ttf//3f6eJEyfi6MioCS6WeNi+nrDEw/YthcE1iPe+971pn3324e4RUZNXLBxVWTbKKsE5qMoZKFsK82qh6fXkk09y14ipCS6WeNi+nrDEw/YthcE1HC+99BJ3jYiavGLhqMqyUVYJzkFVzkDZUphXA9NrvfXW465Roya4WOJh+3rCEg/btxQGlxc1ecXCUZVlo6wSnIOqnIGypTCvBqbXiSeeOMTRpCa4WOJh+3rCEg/btxQGF2kpr1g4qrJslFWCc1CVM1C2FObVwtNrDKgJLpZ42L6esMTD9i2FweVFTV6xcFRl2SirBOegKmegbCnMq4Hpdemll2aPPfbY9PWvf52HR0RNcLHEw/b1hCUetm8pDC5ieTV16tS01lpr8dCIqMkrFo6qLBtlleAcVOUMlC2FebXQ9HruuefShhtuyN0joia4WOJh+3rCEg/btxQG13Acdthh3DUiavKKhaMqy0ZZJTgHVTkDZUthXg1Mr3PPPTedd9556b/+6794aMTUBBdLPGxfT1jiYfuWwuAillfnn39+euqpp3hoRNTkFQtHVZaNskpwDqpyBsqWwrwamF7nnHNO77IF2GhSE1ws8bB9PWGJh+1bCoNrOL773e9y14ioySsWjqosG2WV4BxU5QyULYV5NTC91llnnd7lFl7zwBIP29cTlnjYvqUwuIbDXqs1mtTkFQtHVZaNskpwDqpyBsqWwrwamF4vvPBCWmqppdLSSy+dL48mNcHFEg/b1xOWeNi+pTC4iOXVsssumz784Q/z0IioySsWjqosG2WV4BxU5QyULYV5tfD0GgNqgoslHravJyzxsH1LYXB5UZNXLBxVWTbKKsE5qMoZKFsK82pgeq2++uq9y2ussUbfkZFTE1ws8bB9PWGJh+1bCoNrOO666y7uGhE1ecXCUZVlo6wSnIOqnIGypTCvBqbX5Zdfnv9z1r333jtNmzaNh0dETXCxxMP29YQlHrZvKQwuYnllb9xZZplleGhE1OQVC0dVlo2ySnAOqnIGypbCvFp4ev2Ju+++m7sGcvPNN6dNN900X7YX09966624xcvUBBdLPGxfT1jiYfuWwuAaDbq82n///XNebb311rhFXV6xcFRl2SirBOegKmegbCnMq2HT64YbbkgbbLBBXkC9Gg4//PC03XbbpWuvvTbNmTMn7zv99NNxq7rgYomH7esJSzxs31IYXMTyaqWVVkpHH300Dw3EzoBZXhnd937zm9/cd4uXqckrFo6qLBtlleAcVOUMlC2FebVAetk7DWfNmpUv33vvvTg6GPum9nW2veaaawYutObOnZtDa/bs2Wn+/PlFTpm2aygmZziWrn/W06GYnOGiZHD1c8QRR+Ttq33a0F4O0eVVtzX6F1ojyasjrjtyiXDnqc8sMXJGLcs5qMoZKMsZLUrm1cD0evbZZ9PkyZPTGWecwUMLpXuEaIEVTx2Obz3h2ZKwfUthcBHLq9e+9rXp97//PQ8NS5dX3VOHkyZNGnqDVJdXfGSvKh/VK6sE56AqZ6BsKcyrhabXiy++mKZMmcLdI6ImuFjiYft6whIP27cUBtdwtPDmHRaOqiwbZZXgHFTlDJQthXn16tJrFKkJLpZ42L6esMTD9i2FweVFTV6xcFRl2SirBOegKmegbCnMK/f0qgkulnjYvp6wxMP2LYXB5UVNXrFwVGXZKKsE56AqZ6BsKcwr9/SqCS6WeNi+nrDEw/YthcHlRU1esXBUZdkoqwTnoCpnoGwpzCv39KoJLpZ42L6esMTD9i2FweVFTV6xcFRl2SirBOegKmegbCnMK/f0qgkulnjYvp6wxMP2LYXB5UVNXrFwVGXZKKsE56AqZ6BsKcwr9/SqCS6WeNi+nrDEw/YthcHlRU1esXBUZdkoqwTnoCpnoGwpzCv39KoJLpZ42L6esMTD9i2FweVFTV6xcFRl2SirBOegKmegbCnMK/f0qgkulnjYvp6wxMP2LYXB5UVNXrFwVGXZKKsE56AqZ6BsKcwr9/SqCS6WeNi+nrDEw/YthcHlRU1esXBUZdkoqwTnoCpnoGwpzCv39KoJLpZ42L6esMTD9i2FweVFTV6xcFRl2SirBOegKmegbCnMK/f0qgkulnjYvp6wxMP2LYXB5UVNXrFwVGXZKKsE56AqZ6BsKcwr9/SqCS6WeNi+nrDEw/YthcHlRU1esXBUZdkoqwTnoCpnoGwpzCv39KoJLpZ42L6esMTD9i2FweVFTV6xcFRl2SirBOegKmegbCnMK/f0qgkulnjYvp6wxMP2LYXB5UVNXrFwVGXZKKsE56AqZ6BsKcwr9/SqCS6WeNi+nrDEw/YthcHlRU1esXBUZdkoqwTnoCpnoGwpzCv39KoJLpZ42L6esMTD9i2FweVFTV6xcFRl2SirBOegKmegbCnMK/f0qgkulnjYvp6wxMP2LYXB5UVNXrFwVGXZKKsE56AqZ6BsKcwr9/SqCS6WeNi+nrDEw/YthcHlRU1esXBUZdkoqwTnoCpnoGwpzCv39KoJLpZ42L6esMTD9i2FweVFTV6xcFRl2SirBOegKmegbCnMK/f0qgkulnjYvp6wxMP2LYXB5UVNXrFwVGXZKKsE56AqZ6BsKcwr9/SqCS6WeNi+nrDEw/YthcHlRU1esXBUZdkoqwTnoCpnoGwpzCv39KoJLpZ42L6esMTD9i2FweVFTV6xcFRl2SirBOegKmegbCnMK/f0qgkulnjYvp6wxMP2LYXB5UVNXrFwVGXZKKsE56AqZ6BsKcwr9/SqCS6WeNi+nrDEw/YthcHlRU1esXBUZdkoqwTnoCpnoGwpzCv39KoJLpZ42L6esMTD9i2FweVFTV6xcFRl2SirBOegKmegbCnMK/f0qgkulnjYvp6wxMP2LYXB5UVNXrFwVGXZKKsE56AqZ6BsKcwr9/SqCS6WeNi+nrDEw/YthcHlRU1esXBUZdkoqwTnoCpnoGwpzCv39KoJLpZ42L6esMTD9i2FweVFTV6xcFRl2SirBOegKmegbCnMK/f0qgkulnjYvp6wxMP2LYXB5UVNXrFwVGXZKKsE56AqZ6BsKcwr9/SqCS6WeNi+nrDEw/YthcHlRU1esXBUZdkoqwTnoCpnoGwpzKtRSa9zzz033XHHHenNb35zvr7OOuukW2+9Fbd6mZrgYomH7esJSzxs31IYXCNhhx12SPfcc08vr/bff/+cV1tvvTVuWZdXLBxVWTbKKsE5qMoZKFsK82r00iu9/M2vvfbaNGfOnHz99NNPxy3qgoslHravJyzxsH1LYXCNBt337Lbdwqufmrxi4ajKslFWCc5BVc5A2VKYV6OWXmuvvXbeDrfQmjt3bg6t2bNnp/nz5xc5ZdquoZic4Vi6/llPh2JyhouSwTVSDjrooN7lQQutkeTVEdcduUS489Rnlhg5o5blHFTlDJTljBYl82pU0mvllVdOjz32WNawwIqnDse3nvBsSdi+pTC4RsIBBxyQfvSjH/XyqnvqcNKkSbhlXV7xkb2qfFSvrBKcg6qcgbKlMK9GL71eJTXBxRIP29cTlnjYvqUwuLyoySsWjqosG2WV4BxU5QyULYV55Z5eNcHFEg/b1xOWeNi+pTC4vKjJKxaOqiwbZZXgHFTlDJQthXnlnl41wcUSD9vXE5Z42L6lMLi8qMkrFo6qLBtlleAcVOUMlC2FeeWeXjXBxRIP29cTlnjYvqUwuLyoySsWjqosG2WV4BxU5QyULYV55Z5eNcHFEg/b1xOWeNi+pTC4vKjJKxaOqiwbZZXgHFTlDJQthXnlnl41wcUSD9vXE5Z42L6lMLi8qMkrFo6qLBtlleAcVOUMlC2FeeWeXjXBxRIP29cTlnjYvqUwuLyoySsWjqosG2WV4BxU5QyULYV55Z5eNcHFEg/b1xOWeNi+pTC4vKjJKxaOqiwbZZXgHFTlDJQthXnlnl41wcUSD9vXE5Z42L6lMLi8qMkrFo6qLBtlleAcVOUMlC2FeeWeXjXBxRIP29cTlnjYvqUwuLyoySsWjqosG2WV4BxU5QyULYV55Z5eNcHFEg/b1xOWeNi+pTC4vKjJKxaOqiwbZZXgHFTlDJQthXnlnl41wcUSD9vXE5Z42L6lMLi8qMkrFo6qLBtlleAcVOUMlC2FeeWeXjXBxRIP29cTlnjYvqUwuLyoySsWjqosG2WV4BxU5QyULYV55Z5eNcHFEg/b1xOWeNi+pTC4vKjJKxaOqiwbZZXgHFTlDJQthXnlnl41wcUSD9vXE5Z42L6lMLi8qMkrFo6qLBtlleAcVOUMlC2FeeWeXjXBxRIP29cTlnjYvqUwuLyoySsWjqosG2WV4BxU5QyULYV55Z5eNcHFEg/b1xOWeNi+pTC4vKjJKxaOqiwbZZXgHFTlDJQthXnlnl41wcUSD9vXE5Z42L6lMLi8qMkrFo6qLBtlleAcVOUMlC2FeeWeXjXBxRIP29cTlnjYvqUwuLyoySsWjqosG2WV4BxU5QyULYV55Z5eNcHFEg/b1xOWeNi+pTC4vKjJKxaOqiwbZZXgHFTlDJQthXnlnl41wcUSD9vXE5Z42L6lMLi8qMkrFo6qLBtlleAcVOUMlC2FeeWeXjXBxRIP29cTlnjYvqUwuLyoySsWjqosG2WV4BxU5QyULYV55Z5eNcHFEg/b1xOWeNi+pTC4vKjJKxaOqiwbZZXgHFTlDJQthXnlnl41wcUSD9vXE5Z42L6lMLi8qMkrFo6qLBtlleAcVOUMlC2FeeWeXjXBxRIP29cTlnjYvqUwuLyoySsWjqosG2WV4BxU5QyULYV55Z5eNcHFEg/b1xOWeNi+pTC4vKjJKxaOqiwbZZXgHFTlDJQthXnlnl41wcUSD9vXE5Z42L6lMLi8qMkrFo6qLBtlleAcVOUMlC2FeeWeXjXBxRIP29cTlnjYvqUwuLyoySsWjqosG2WV4BxU5QyULYV55Z5eNcHFEg/b1xOWeNi+pTC4vKjJKxaOqiwbZZXgHFTlDJQthXnlnl41wcUSD9vXE5Z42L6lMLi8qMkrFo6qLBtlleAcVOUMlC2FeeWeXjXBxRIP29cTlnjYvqUwuLyoySsWjqosG2WV4BxU5QyULYV5NSbp9e1vfzudc845aZVVVuGhquBiiYft6wlLPGzfUhhco43l1cc+9rH061//esj+mrxi4ajKslFWCc5BVc5A2VKYV2OSXksvvXTe7rPPPjhSF1ws8bB9PWGJh+1bCoNrNHnhhRd6l3feeee+I3V5xcJRlWWjrBKcg6qcgbKlMK/GJL26P+TTn/50b98JJ5yQ94dhGNY4VjzyyCO9y1tttVXeRl6FYTgS+xmT9LKnDs8777yBTx0Gr8BhBEE/8fvhh+XVxz/+8fT444/z0Lglfv+CkRC/P68QP4nFiD1qDoLhiN+PYHESv3/BSIjfn1eIhVYQBEEQBMEYEQutUaR7bvbOO+/koYWy7rrr5u3cuXOHHggk2XffffPvwWc/+1keGsKgU+u2b+ONN+buhfLEE09wVxBU8dhjj6X11lsv7bTTTvn6gQcemFZaaSXcKgiG5+CDD05rr712uuaaa9LZZ589MOfGG/ETGEV22WWXvO1+sTbYYIN03HHH5ct33HFHev3rX59uueWWfH355ZdPhxxySL7cLbSmTZuWfvnLX6btt98+bbrppnnfTTfdNOS2QfvYQst497vfnZ566qn8WsVZs2blfVZgm2yySZ7zoBdNduy5557poIMOSquttlq+rTFnzpx0/fXXZ7fccss0adKkvH+zzTbLW/v9mzBhQpo3b16+br83F154YfriF7+YrwfBolhrrbV6l3/3u9+lqVOn5ss/+clPevuDYDh23HHH9Oyzz+bLllfGcBk3noifwChiH2thj/5uu+223r5TTz01b22R1bHffvvlrS2inn/++QUWWsa9996bZsyYkV+g29020KBbaC233HK9kFlhhRXy9sQTT+xuNmwAXXDBBenMM89Mb3/72/P1QQst48orr8y/P91Cq/s9+sAHPpB/d4yf//znsdAKXhU/+9nP0iWXXNK7bov0jqOOOqp3OQiGY1CmDdo33oifwCjSndGyRdVpp52WL3eLqo4pU6akD37wg0P2DVpodaX6rne965UbBhJ0Cy2DCy3jmGOOGXJsOA477LC8fe655/L26quvHrLQuv322/PvS/8ZLWO77baLhVZQBc9ofe9738uX44xW8Gp473vfG2e0BhA/gVGkeyqoCyd72qcrOXsq6E1velM+A2G87nWv6z09uLCF1s033zzktkH79C+07KnDlVdeuffU4frrr5/23nvvfPmkk05KSy21VO+2pFtoGbZQK1loGXZG7Vvf+lb66le/mq8HwaJ49NFHcx51H9xqr9FaccUVcasgGB57yYMt2C2n+j+Pbjwzvv/1QbAE88ADD6TJkyf3XrMVBEEQ+BMLrSAIgiAIgjEiFlpBEARBEARjRCy0giAIgiAIxohYaAVBEATBAOzNJva5dzNnzkwbbbTRuH9Rd1BH/NYEQRAEwQD4ruBuoTV9+vR0+eWXpy984Qtp4sSJ+eNUvvvd7+Zjd911V7riiiv6vywY58RCKwiCIAgGwDNY3fWtt946fzj1G97whvwRBvZ5h/fff3/vWOl/wxYs2cRCKwiCIAgGwA/g5MLLPiOvwz4rsaP7UOIgMGKhFQRBEARBMEbEQisIgiAIgmCMiIVWEARBEATBGBELrSAIgiAIgjEiFlpBEARBEARjRCy0giAIgiAIxoj/D8GGdNTleqV9AAAAAElFTkSuQmCC>