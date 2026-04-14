# Rounds Logs: 

.**Streaming output truncated to the last 5000 lines.**

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 15 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.18GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 789/789 candidates from whitelist layers.  
  \[Budget\] H\_global=589, pct=5.0%, pace=30, budget=30 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 197 (25.0% of 789). Stage 2 (Benefit): Picking 30 from this list.  
  \[Prune\] features.12 filter 118: score=0.226184, benefit=2235340.750000  
  \[Prune\] features.12 filter 180: score=0.229904, benefit=2235340.750000  
  \[Prune\] features.12 filter 274: score=0.232976, benefit=2235340.750000  
  \[Prune\] features.12 filter 244: score=0.233317, benefit=2235340.750000  
  \[Prune\] features.12 filter 275: score=0.252466, benefit=2235340.750000  
  \[Prune\] features.12 filter 37: score=0.260424, benefit=2235340.750000  
  \[Prune\] features.12 filter 236: score=0.263682, benefit=2235340.750000  
  \[Prune\] features.12 filter 225: score=0.267609, benefit=2235340.750000  
  \[Prune\] features.12 filter 168: score=0.268137, benefit=2235340.750000  
  \[Prune\] features.12 filter 21: score=0.278759, benefit=2235340.750000  
\[Global\] Round 15: Budget 30 filters in 15 chunks of \~2.  
  \> Chunk 1/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 275 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0245 \< threshold 0.0250 ✓  
       \- Per-class drop: 0.0700 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/15: PASSED. Acc: 0.8900 (Δ: \+0.0055)  
  \> Chunk 2/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 273 channels at features.12  
  \> Chunk 2/15: PASSED. Acc: 0.8885 (Δ: \-0.0015)  
  \> Chunk 3/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 272 channels at features.12  
  \> Chunk 3/15: PASSED. Acc: 0.8875 (Δ: \-0.0010)  
  \> Chunk 4/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 270 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0360 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0990 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8785  
     Per-class: {0: 0.7839999794960022, 1: 0.9729999899864197}  
     Total rounds completed: 15  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 15 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             277 → 272               −5          1.81%     5         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             240           330           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 15...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 15 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 16 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.18GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 784/784 candidates from whitelist layers.  
  \[Budget\] H\_global=584, pct=5.0%, pace=30, budget=30 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 196 (25.0% of 784). Stage 2 (Benefit): Picking 30 from this list.  
  \[Prune\] features.12 filter 270: score=0.161124, benefit=2235340.750000  
  \[Prune\] features.12 filter 241: score=0.163490, benefit=2235340.750000  
  \[Prune\] features.12 filter 271: score=0.182640, benefit=2235340.750000  
  \[Prune\] features.12 filter 233: score=0.199785, benefit=2235340.750000  
  \[Prune\] features.12 filter 166: score=0.204712, benefit=2235340.750000  
  \[Prune\] features.12 filter 222: score=0.207827, benefit=2235340.750000  
  \[Prune\] features.12 filter 21: score=0.211914, benefit=2235340.750000  
  \[Prune\] features.12 filter 177: score=0.214890, benefit=2235340.750000  
  \[Prune\] features.12 filter 212: score=0.217260, benefit=2235340.750000  
  \[Prune\] features.12 filter 26: score=0.225620, benefit=2235340.750000  
\[Global\] Round 16: Budget 30 filters in 15 chunks of \~2.  
  \> Chunk 1/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 270 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0320 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0890 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0320 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0890 (Max: 0.0900) ✓  
     Baseline: 0.9145, Current: 0.8825  
     Per-class: {0: 0.7940000295639038, 1: 0.9710000157356262}  
     Total rounds completed: 16  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 16 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             272 → 272               −0          0.00%     30        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             240           360           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 16 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 17 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.18GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 784/784 candidates from whitelist layers.  
  \[Budget\] H\_global=584, pct=5.0%, pace=30, budget=30 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 196 (25.0% of 784). Stage 2 (Benefit): Picking 30 from this list.  
  \[Prune\] features.12 filter 270: score=0.160560, benefit=2235340.750000  
  \[Prune\] features.12 filter 241: score=0.163843, benefit=2235340.750000  
  \[Prune\] features.12 filter 271: score=0.181941, benefit=2235340.750000  
  \[Prune\] features.12 filter 233: score=0.199073, benefit=2235340.750000  
  \[Prune\] features.12 filter 166: score=0.204228, benefit=2235340.750000  
  \[Prune\] features.12 filter 222: score=0.206572, benefit=2235340.750000  
  \[Prune\] features.12 filter 21: score=0.211237, benefit=2235340.750000  
  \[Prune\] features.12 filter 177: score=0.214890, benefit=2235340.750000  
  \[Prune\] features.12 filter 212: score=0.216563, benefit=2235340.750000  
  \[Prune\] features.12 filter 119: score=0.224970, benefit=2235340.750000  
\[Global\] Round 17: Budget 30 filters in 15 chunks of \~2.  
  \> Chunk 1/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 270 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0295 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0800 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/15: PASSED. Acc: 0.8850 (Δ: \-0.0025)  
  \> Chunk 2/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 269 channels at features.12  
  \> Chunk 2/15: PASSED. Acc: 0.8880 (Δ: \+0.0030)  
  \> Chunk 3/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 267 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0315 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0870 (Max: 0.0900) ✓  
     Baseline: 0.9145, Current: 0.8830  
     Per-class: {0: 0.7960000038146973, 1: 0.9700000286102295}  
     Total rounds completed: 17  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 17 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             272 → 269               −3          1.10%     3         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             243           363           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 17...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 17 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 18 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.18GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 781/781 candidates from whitelist layers.  
  \[Budget\] H\_global=581, pct=5.0%, pace=30, budget=30 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 195 (25.0% of 781). Stage 2 (Benefit): Picking 30 from this list.  
  \[Prune\] features.12 filter 268: score=0.181973, benefit=2235340.750000  
  \[Prune\] features.12 filter 166: score=0.203505, benefit=2235340.750000  
  \[Prune\] features.12 filter 222: score=0.205947, benefit=2235340.750000  
  \[Prune\] features.12 filter 21: score=0.209909, benefit=2235340.750000  
  \[Prune\] features.12 filter 177: score=0.214890, benefit=2235340.750000  
  \[Prune\] features.12 filter 212: score=0.215157, benefit=2235340.750000  
  \[Prune\] features.12 filter 119: score=0.221439, benefit=2235340.750000  
  \[Prune\] features.12 filter 26: score=0.223100, benefit=2235340.750000  
  \[Prune\] features.12 filter 181: score=0.226848, benefit=2235340.750000  
  \[Prune\] features.12 filter 29: score=0.245755, benefit=2235340.750000  
\[Global\] Round 18: Budget 30 filters in 15 chunks of \~2.  
  \> Chunk 1/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 267 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0410 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1100 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0410 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.1100 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8735  
     Per-class: {0: 0.7730000019073486, 1: 0.9739999771118164}  
     Total rounds completed: 18  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 18 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             269 → 269               −0          0.00%     30        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             243           393           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 18 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 19 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.18GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 781/781 candidates from whitelist layers.  
  \[Budget\] H\_global=581, pct=5.0%, pace=30, budget=30 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 195 (25.0% of 781). Stage 2 (Benefit): Picking 30 from this list.  
  \[Prune\] features.12 filter 268: score=0.182531, benefit=2235340.750000  
  \[Prune\] features.12 filter 166: score=0.203441, benefit=2235340.750000  
  \[Prune\] features.12 filter 222: score=0.205206, benefit=2235340.750000  
  \[Prune\] features.12 filter 21: score=0.208900, benefit=2235340.750000  
  \[Prune\] features.12 filter 177: score=0.214890, benefit=2235340.750000  
  \[Prune\] features.12 filter 212: score=0.215203, benefit=2235340.750000  
  \[Prune\] features.12 filter 119: score=0.220069, benefit=2235340.750000  
  \[Prune\] features.12 filter 26: score=0.221902, benefit=2235340.750000  
  \[Prune\] features.12 filter 181: score=0.226215, benefit=2235340.750000  
  \[Prune\] features.12 filter 29: score=0.245227, benefit=2235340.750000  
\[Global\] Round 19: Budget 30 filters in 15 chunks of \~2.  
  \> Chunk 1/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 267 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0365 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1000 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0365 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.1000 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8780  
     Per-class: {0: 0.7829999923706055, 1: 0.9729999899864197}  
     Total rounds completed: 19  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 19 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             269 → 269               −0          0.00%     30        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             243           423           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 19 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 20 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.18GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 781/781 candidates from whitelist layers.  
  \[Budget\] H\_global=581, pct=5.0%, pace=30, budget=30 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 195 (25.0% of 781). Stage 2 (Benefit): Picking 30 from this list.  
  \[Prune\] features.12 filter 268: score=0.183239, benefit=2235340.750000  
  \[Prune\] features.12 filter 166: score=0.204558, benefit=2235340.750000  
  \[Prune\] features.12 filter 222: score=0.207025, benefit=2235340.750000  
  \[Prune\] features.12 filter 21: score=0.208920, benefit=2235340.750000  
  \[Prune\] features.12 filter 177: score=0.214890, benefit=2235340.750000  
  \[Prune\] features.12 filter 212: score=0.217570, benefit=2235340.750000  
  \[Prune\] features.12 filter 119: score=0.219037, benefit=2235340.750000  
  \[Prune\] features.12 filter 26: score=0.222154, benefit=2235340.750000  
  \[Prune\] features.12 filter 181: score=0.226626, benefit=2235340.750000  
  \[Prune\] features.12 filter 29: score=0.245896, benefit=2235340.750000  
\[Global\] Round 20: Budget 30 filters in 15 chunks of \~2.  
  \> Chunk 1/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 267 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0355 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0970 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0355 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0970 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8790  
     Per-class: {0: 0.7860000133514404, 1: 0.972000002861023}  
     Total rounds completed: 20  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 20 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             269 → 269               −0          0.00%     30        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             243           453           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 20 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 21 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.18GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 781/781 candidates from whitelist layers.  
  \[Budget\] H\_global=581, pct=5.0%, pace=30, budget=30 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 195 (25.0% of 781). Stage 2 (Benefit): Picking 30 from this list.  
  \[Prune\] features.12 filter 268: score=0.183849, benefit=2235340.750000  
  \[Prune\] features.12 filter 166: score=0.205788, benefit=2235340.750000  
  \[Prune\] features.12 filter 222: score=0.209131, benefit=2235340.750000  
  \[Prune\] features.12 filter 21: score=0.209918, benefit=2235340.750000  
  \[Prune\] features.12 filter 177: score=0.214890, benefit=2235340.750000  
  \[Prune\] features.12 filter 212: score=0.218365, benefit=2235340.750000  
  \[Prune\] features.12 filter 119: score=0.219905, benefit=2235340.750000  
  \[Prune\] features.12 filter 26: score=0.223795, benefit=2235340.750000  
  \[Prune\] features.12 filter 181: score=0.226704, benefit=2235340.750000  
  \[Prune\] features.12 filter 227: score=0.246674, benefit=2235340.750000  
\[Global\] Round 21: Budget 30 filters in 15 chunks of \~2.  
  \> Chunk 1/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 267 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0330 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0900 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0330 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0900 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8815  
     Per-class: {0: 0.7929999828338623, 1: 0.9700000286102295}  
     Total rounds completed: 21  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 21 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             269 → 269               −0          0.00%     30        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             243           483           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 21 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 22 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.18GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 781/781 candidates from whitelist layers.  
  \[Budget\] H\_global=581, pct=5.0%, pace=30, budget=30 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 195 (25.0% of 781). Stage 2 (Benefit): Picking 30 from this list.  
  \[Prune\] features.12 filter 268: score=0.184170, benefit=2235340.750000  
  \[Prune\] features.12 filter 166: score=0.205748, benefit=2235340.750000  
  \[Prune\] features.12 filter 21: score=0.208249, benefit=2235340.750000  
  \[Prune\] features.12 filter 222: score=0.212131, benefit=2235340.750000  
  \[Prune\] features.12 filter 177: score=0.214890, benefit=2235340.750000  
  \[Prune\] features.12 filter 119: score=0.219677, benefit=2235340.750000  
  \[Prune\] features.12 filter 212: score=0.220163, benefit=2235340.750000  
  \[Prune\] features.12 filter 26: score=0.222424, benefit=2235340.750000  
  \[Prune\] features.12 filter 181: score=0.226460, benefit=2235340.750000  
  \[Prune\] features.12 filter 227: score=0.245386, benefit=2235340.750000  
\[Global\] Round 22: Budget 30 filters in 15 chunks of \~2.  
  \> Chunk 1/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 267 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0295 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0830 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/15: PASSED. Acc: 0.8850 (Δ: \-0.0030)  
  \> Chunk 2/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 265 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0340 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0920 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8805  
     Per-class: {0: 0.7910000085830688, 1: 0.9700000286102295}  
     Total rounds completed: 22  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 22 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             269 → 267               −2          0.74%     2         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             245           485           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 22...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 22 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 23 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.18GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 779/779 candidates from whitelist layers.  
  \[Budget\] H\_global=579, pct=5.0%, pace=29, budget=29 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 194 (25.0% of 779). Stage 2 (Benefit): Picking 29 from this list.  
  \[Prune\] features.12 filter 21: score=0.209149, benefit=2235340.750000  
  \[Prune\] features.12 filter 221: score=0.212462, benefit=2235340.750000  
  \[Prune\] features.12 filter 176: score=0.214890, benefit=2235340.750000  
  \[Prune\] features.12 filter 211: score=0.219650, benefit=2235340.750000  
  \[Prune\] features.12 filter 119: score=0.220591, benefit=2235340.750000  
  \[Prune\] features.12 filter 26: score=0.222905, benefit=2235340.750000  
  \[Prune\] features.12 filter 180: score=0.226150, benefit=2235340.750000  
  \[Prune\] features.12 filter 226: score=0.245231, benefit=2235340.750000  
  \[Prune\] features.12 filter 29: score=0.248461, benefit=2235340.750000  
  \[Prune\] features.12 filter 48: score=0.276545, benefit=2235340.750000  
\[Global\] Round 23: Budget 29 filters in 15 chunks of \~2.  
  \> Chunk 1/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 265 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0285 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0780 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/15: PASSED. Acc: 0.8860 (Δ: \+0.0010)  
  \> Chunk 2/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 263 channels at features.12  
  \> Chunk 2/15: PASSED. Acc: 0.8860 (Δ: \+0.0000)  
  \> Chunk 3/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 261 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0340 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0900 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8805  
     Per-class: {0: 0.7929999828338623, 1: 0.9679999947547913}  
     Total rounds completed: 23  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 23 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             267 → 263               −4          1.50%     4         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             249           489           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 23...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 23 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 24 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.18GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 775/775 candidates from whitelist layers.  
  \[Budget\] H\_global=575, pct=5.0%, pace=29, budget=29 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 193 (25.0% of 775). Stage 2 (Benefit): Picking 29 from this list.  
  \[Prune\] features.12 filter 175: score=0.214890, benefit=2235340.750000  
  \[Prune\] features.12 filter 209: score=0.219024, benefit=2235340.750000  
  \[Prune\] features.12 filter 118: score=0.220105, benefit=2235340.750000  
  \[Prune\] features.12 filter 25: score=0.223621, benefit=2235340.750000  
  \[Prune\] features.12 filter 178: score=0.225569, benefit=2235340.750000  
  \[Prune\] features.12 filter 222: score=0.246358, benefit=2235340.750000  
  \[Prune\] features.12 filter 28: score=0.249822, benefit=2235340.750000  
  \[Prune\] features.12 filter 47: score=0.277997, benefit=2235340.750000  
  \[Prune\] features.12 filter 232: score=0.279614, benefit=2235340.750000  
  \[Prune\] features.12 filter 201: score=0.281190, benefit=2235340.750000  
\[Global\] Round 24: Budget 29 filters in 15 chunks of \~2.  
  \> Chunk 1/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 261 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0265 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0690 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/15: PASSED. Acc: 0.8880 (Δ: \+0.0020)  
  \> Chunk 2/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 259 channels at features.12  
  \> Chunk 2/15: PASSED. Acc: 0.8860 (Δ: \-0.0020)  
  \> Chunk 3/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 257 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0335 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0870 (Max: 0.0900) ✓  
     Baseline: 0.9145, Current: 0.8810  
     Per-class: {0: 0.7960000038146973, 1: 0.9660000205039978}  
     Total rounds completed: 24  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 24 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             263 → 259               −4          1.52%     4         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             253           493           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 24...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 24 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 25 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.18GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 771/771 candidates from whitelist layers.  
  \[Budget\] H\_global=571, pct=5.0%, pace=29, budget=29 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 192 (25.0% of 771). Stage 2 (Benefit): Picking 29 from this list.  
  \[Prune\] features.12 filter 175: score=0.183014, benefit=2235340.750000  
  \[Prune\] features.12 filter 218: score=0.207561, benefit=2235340.750000  
  \[Prune\] features.12 filter 27: score=0.213266, benefit=2235340.750000  
  \[Prune\] features.12 filter 228: score=0.243990, benefit=2235340.750000  
  \[Prune\] features.12 filter 198: score=0.244883, benefit=2235340.750000  
  \[Prune\] features.12 filter 46: score=0.246032, benefit=2235340.750000  
  \[Prune\] features.12 filter 213: score=0.250656, benefit=2235340.750000  
  \[Prune\] features.12 filter 181: score=0.253022, benefit=2235340.750000  
  \[Prune\] features.12 filter 54: score=0.254895, benefit=2235340.750000  
  \[Prune\] features.12 filter 94: score=0.260383, benefit=2235340.750000  
\[Global\] Round 25: Budget 29 filters in 15 chunks of \~2.  
  \> Chunk 1/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 257 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0230 \< threshold 0.0250 ✓  
       \- Per-class drop: 0.0560 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/15: PASSED. Acc: 0.8915 (Δ: \+0.0055)  
  \> Chunk 2/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 255 channels at features.12  
  \> Chunk 2/15: PASSED. Acc: 0.8860 (Δ: \-0.0055)  
  \> Chunk 3/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 253 channels at features.12  
  \> Chunk 3/15: PASSED. Acc: 0.8850 (Δ: \-0.0010)  
  \> Chunk 4/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 251 channels at features.12  
  \> Chunk 4/15: PASSED. Acc: 0.8855 (Δ: \+0.0005)  
  \> Chunk 5/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 249 channels at features.12  
  \> Chunk 5/15: PASSED. Acc: 0.8890 (Δ: \+0.0035)  
  \> Chunk 6/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 247 channels at features.12  
  \> Chunk 6/15: PASSED. Acc: 0.8890 (Δ: \+0.0000)  
  \> Chunk 7/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 245 channels at features.12  
  \> Chunk 7/15: PASSED. Acc: 0.8885 (Δ: \-0.0005)  
  \> Chunk 8/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 243 channels at features.12  
  \> Chunk 8/15: PASSED. Acc: 0.8885 (Δ: \+0.0000)  
  \> Chunk 9/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 242 channels at features.12  
  \> Chunk 9/15: PASSED. Acc: 0.8885 (Δ: \+0.0000)  
  \> Chunk 10/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 241 channels at features.12  
  \> Chunk 10/15: PASSED. Acc: 0.8930 (Δ: \+0.0045)  
  \> Chunk 11/15: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 239 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0350 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0870 (Max: 0.0900) ✓  
     Baseline: 0.9145, Current: 0.8795  
     Per-class: {0: 0.7960000038146973, 1: 0.9629999995231628}  
     Total rounds completed: 25  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 25 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             259 → 241               −18         6.95%     18        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             271           511           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 25...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 25 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 26 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.18GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 753/753 candidates from whitelist layers.  
  \[Budget\] H\_global=553, pct=5.0%, pace=28, budget=28 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 188 (25.0% of 753). Stage 2 (Benefit): Picking 28 from this list.  
  \[Prune\] features.12 filter 185: score=0.184468, benefit=2235340.750000  
  \[Prune\] features.12 filter 212: score=0.185776, benefit=2235340.750000  
  \[Prune\] features.12 filter 199: score=0.192576, benefit=2235340.750000  
  \[Prune\] features.12 filter 51: score=0.195362, benefit=2235340.750000  
  \[Prune\] features.12 filter 45: score=0.195524, benefit=2235340.750000  
  \[Prune\] features.12 filter 170: score=0.196747, benefit=2235340.750000  
  \[Prune\] features.12 filter 89: score=0.200263, benefit=2235340.750000  
  \[Prune\] features.12 filter 162: score=0.206896, benefit=2235340.750000  
  \[Prune\] features.12 filter 114: score=0.213165, benefit=2235340.750000  
  \[Prune\] features.12 filter 173: score=0.223341, benefit=2235340.750000  
\[Global\] Round 26: Budget 28 filters in 14 chunks of \~2.  
  \> Chunk 1/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 239 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0245 \< threshold 0.0250 ✓  
       \- Per-class drop: 0.0590 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/14: PASSED. Acc: 0.8900 (Δ: \-0.0030)  
  \> Chunk 2/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 237 channels at features.12  
  \> Chunk 2/14: PASSED. Acc: 0.8880 (Δ: \-0.0020)  
  \> Chunk 3/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 235 channels at features.12  
  \> Chunk 3/14: PASSED. Acc: 0.8925 (Δ: \+0.0045)  
  \> Chunk 4/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 233 channels at features.12  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0170 (Max: 0.0150) ❌ EXCEEDED  
     Step Class Drop: 0.0510 (Max: 0.0450) ❌ EXCEEDED  
     Accuracy: 0.8925 → 0.8755 (Δ=0.0170)  
     Per-class: {0: 0.7799999713897705, 1: 0.9710000157356262}  
     Filters pruned this chunk: 2  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
     Chunk size halved to 1\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 26 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             241 → 235               −6          2.49%     6         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             277           517           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 26...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 27 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.18GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 747/747 candidates from whitelist layers.  
  \[Budget\] H\_global=547, pct=5.0%, pace=28, budget=28 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 186 (25.0% of 747). Stage 2 (Benefit): Picking 28 from this list.  
  \[Prune\] features.12 filter 195: score=0.191457, benefit=2235340.750000  
  \[Prune\] features.12 filter 168: score=0.196830, benefit=2235340.750000  
  \[Prune\] features.12 filter 87: score=0.200263, benefit=2235340.750000  
  \[Prune\] features.12 filter 160: score=0.206173, benefit=2235340.750000  
  \[Prune\] features.12 filter 112: score=0.213070, benefit=2235340.750000  
  \[Prune\] features.12 filter 101: score=0.222693, benefit=2235340.750000  
  \[Prune\] features.12 filter 124: score=0.223253, benefit=2235340.750000  
  \[Prune\] features.12 filter 170: score=0.223824, benefit=2235340.750000  
  \[Prune\] features.12 filter 83: score=0.226979, benefit=2235340.750000  
  \[Prune\] features.12 filter 219: score=0.234829, benefit=2235340.750000  
\[Global\] Round 27: Budget 28 filters in 14 chunks of \~2.  
  \> Chunk 1/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 233 channels at features.12  
  \> Chunk 1/14: PASSED. Acc: 0.8965 (Δ: \+0.0040)  
  \> Chunk 2/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 231 channels at features.12  
  \> Chunk 2/14: PASSED. Acc: 0.8960 (Δ: \-0.0005)  
  \> Chunk 3/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 229 channels at features.12  
  \> Chunk 3/14: PASSED. Acc: 0.8965 (Δ: \+0.0005)  
  \> Chunk 4/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 227 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0230 \< threshold 0.0250 ✓  
       \- Per-class drop: 0.0520 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 4/14: PASSED. Acc: 0.8915 (Δ: \-0.0050)  
  \> Chunk 5/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 225 channels at features.12  
  \> Chunk 5/14: PASSED. Acc: 0.8955 (Δ: \+0.0040)  
  \> Chunk 6/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 223 channels at features.12  
  \> Chunk 6/14: PASSED. Acc: 0.8880 (Δ: \-0.0075)  
  \> Chunk 7/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 221 channels at features.12  
  \> Chunk 7/14: PASSED. Acc: 0.8875 (Δ: \-0.0005)  
  \> Chunk 8/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 220 channels at features.12  
  \> Chunk 8/14: PASSED. Acc: 0.8915 (Δ: \+0.0040)  
  \> Chunk 9/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 218 channels at features.12  
  \> Chunk 9/14: PASSED. Acc: 0.8905 (Δ: \-0.0010)  
  \> Chunk 10/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 216 channels at features.12  
  \> Chunk 10/14: PASSED. Acc: 0.8880 (Δ: \-0.0025)  
  \> Chunk 11/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 214 channels at features.12  
  \> Chunk 11/14: PASSED. Acc: 0.8885 (Δ: \+0.0005)  
  \> Chunk 12/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 212 channels at features.12  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0180 (Max: 0.0150) ❌ EXCEEDED  
     Step Class Drop: 0.0510 (Max: 0.0450) ❌ EXCEEDED  
     Accuracy: 0.8885 → 0.8705 (Δ=0.0180)  
     Per-class: {0: 0.7680000066757202, 1: 0.9729999899864197}  
     Filters pruned this chunk: 2  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
     Chunk size halved to 1\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 27 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             235 → 214               −21         8.94%     21        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             298           538           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 27...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 28 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 726/726 candidates from whitelist layers.  
  \[Budget\] H\_global=526, pct=5.0%, pace=27, budget=27 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 181 (25.0% of 726). Stage 2 (Benefit): Picking 27 from this list.  
  \[Prune\] features.12 filter 106: score=0.191167, benefit=2235340.750000  
  \[Prune\] features.12 filter 96: score=0.195721, benefit=2235340.750000  
  \[Prune\] features.12 filter 117: score=0.197565, benefit=2235340.750000  
  \[Prune\] features.12 filter 157: score=0.203486, benefit=2235340.750000  
  \[Prune\] features.12 filter 202: score=0.209278, benefit=2235340.750000  
  \[Prune\] features.12 filter 204: score=0.213434, benefit=2235340.750000  
  \[Prune\] features.12 filter 193: score=0.235194, benefit=2235340.750000  
  \[Prune\] features.12 filter 198: score=0.235298, benefit=2235340.750000  
  \[Prune\] features.12 filter 145: score=0.247340, benefit=2235340.750000  
  \[Prune\] features.12 filter 129: score=0.249995, benefit=2235340.750000  
\[Global\] Round 28: Budget 27 filters in 14 chunks of \~2.  
  \> Chunk 1/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 212 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0235 \< threshold 0.0250 ✓  
       \- Per-class drop: 0.0510 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/14: PASSED. Acc: 0.8910 (Δ: \+0.0025)  
  \> Chunk 2/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 210 channels at features.12  
  \> Chunk 2/14: PASSED. Acc: 0.8930 (Δ: \+0.0020)  
  \> Chunk 3/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 208 channels at features.12  
  \> Chunk 3/14: PASSED. Acc: 0.8855 (Δ: \-0.0075)  
  \> Chunk 4/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 206 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0345 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0860 (Max: 0.0900) ✓  
     Baseline: 0.9145, Current: 0.8800  
     Per-class: {0: 0.796999990940094, 1: 0.9629999995231628}  
     Total rounds completed: 28  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 28 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             214 → 208               −6          2.80%     6         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             304           544           
features.8              0             0             
features.4              0             0             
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
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 720/720 candidates from whitelist layers.  
  \[Budget\] H\_global=520, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 180 (25.0% of 720). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 115: score=0.197186, benefit=2235340.750000  
  \[Prune\] features.12 filter 154: score=0.203380, benefit=2235340.750000  
  \[Prune\] features.12 filter 198: score=0.209278, benefit=2235340.750000  
  \[Prune\] features.12 filter 200: score=0.212421, benefit=2235340.750000  
  \[Prune\] features.12 filter 189: score=0.234554, benefit=2235340.750000  
  \[Prune\] features.12 filter 194: score=0.235349, benefit=2235340.750000  
  \[Prune\] features.12 filter 142: score=0.246620, benefit=2235340.750000  
  \[Prune\] features.12 filter 126: score=0.250128, benefit=2235340.750000  
  \[Prune\] features.12 filter 66: score=0.252817, benefit=2235340.750000  
  \[Prune\] features.12 filter 164: score=0.261021, benefit=2235340.750000  
\[Global\] Round 29: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 206 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0245 \< threshold 0.0250 ✓  
       \- Per-class drop: 0.0530 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/13: PASSED. Acc: 0.8900 (Δ: \+0.0045)  
  \> Chunk 2/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 204 channels at features.12  
  \> Chunk 2/13: PASSED. Acc: 0.8855 (Δ: \-0.0045)  
  \> Chunk 3/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 202 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0340 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0820 (Max: 0.0900) ✓  
     Baseline: 0.9145, Current: 0.8805  
     Per-class: {0: 0.8009999990463257, 1: 0.9599999785423279}  
     Total rounds completed: 29  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 29 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             208 → 204               −4          1.92%     4         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             308           548           
features.8              0             0             
features.4              0             0             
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
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 716/716 candidates from whitelist layers.  
  \[Budget\] H\_global=516, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 179 (25.0% of 716). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 196: score=0.209278, benefit=2235340.750000  
  \[Prune\] features.12 filter 187: score=0.231739, benefit=2235340.750000  
  \[Prune\] features.12 filter 192: score=0.236637, benefit=2235340.750000  
  \[Prune\] features.12 filter 141: score=0.245158, benefit=2235340.750000  
  \[Prune\] features.12 filter 66: score=0.249201, benefit=2235340.750000  
  \[Prune\] features.12 filter 125: score=0.249515, benefit=2235340.750000  
  \[Prune\] features.12 filter 162: score=0.258543, benefit=2235340.750000  
  \[Prune\] features.12 filter 140: score=0.271639, benefit=2235340.750000  
  \[Prune\] features.12 filter 122: score=0.278124, benefit=2235340.750000  
  \[Prune\] features.12 filter 99: score=0.279452, benefit=2235340.750000  
\[Global\] Round 30: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 202 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0380 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0920 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0380 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0920 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8765  
     Per-class: {0: 0.7910000085830688, 1: 0.9620000123977661}  
     Total rounds completed: 30  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 30 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             204 → 204               −0          0.00%     26        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             308           574           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 30 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 31 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 716/716 candidates from whitelist layers.  
  \[Budget\] H\_global=516, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 179 (25.0% of 716). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 196: score=0.209278, benefit=2235340.750000  
  \[Prune\] features.12 filter 187: score=0.230495, benefit=2235340.750000  
  \[Prune\] features.12 filter 192: score=0.237144, benefit=2235340.750000  
  \[Prune\] features.12 filter 141: score=0.244044, benefit=2235340.750000  
  \[Prune\] features.12 filter 66: score=0.247763, benefit=2235340.750000  
  \[Prune\] features.12 filter 125: score=0.249539, benefit=2235340.750000  
  \[Prune\] features.12 filter 162: score=0.257184, benefit=2235340.750000  
  \[Prune\] features.12 filter 140: score=0.272195, benefit=2235340.750000  
  \[Prune\] features.12 filter 99: score=0.279055, benefit=2235340.750000  
  \[Prune\] features.12 filter 122: score=0.279111, benefit=2235340.750000  
\[Global\] Round 31: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 202 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0310 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0780 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0310 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0780 (Max: 0.0900) ✓  
     Baseline: 0.9145, Current: 0.8835  
     Per-class: {0: 0.8050000071525574, 1: 0.9620000123977661}  
     Total rounds completed: 31  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 31 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             204 → 204               −0          0.00%     26        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             308           600           
features.8              0             0             
features.4              0             0             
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
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 716/716 candidates from whitelist layers.  
  \[Budget\] H\_global=516, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 179 (25.0% of 716). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 196: score=0.209278, benefit=2235340.750000  
  \[Prune\] features.12 filter 187: score=0.232920, benefit=2235340.750000  
  \[Prune\] features.12 filter 192: score=0.239961, benefit=2235340.750000  
  \[Prune\] features.12 filter 141: score=0.244274, benefit=2235340.750000  
  \[Prune\] features.12 filter 66: score=0.249037, benefit=2235340.750000  
  \[Prune\] features.12 filter 125: score=0.249299, benefit=2235340.750000  
  \[Prune\] features.12 filter 162: score=0.258589, benefit=2235340.750000  
  \[Prune\] features.12 filter 140: score=0.272416, benefit=2235340.750000  
  \[Prune\] features.12 filter 122: score=0.278013, benefit=2235340.750000  
  \[Prune\] features.12 filter 99: score=0.279119, benefit=2235340.750000  
\[Global\] Round 32: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 202 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0280 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0670 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/13: PASSED. Acc: 0.8865 (Δ: \+0.0010)  
  \> Chunk 2/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 200 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0410 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.1010 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8735  
     Per-class: {0: 0.7820000052452087, 1: 0.9649999737739563}  
     Total rounds completed: 32  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 32 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             204 → 202               −2          0.98%     2         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             310           602           
features.8              0             0             
features.4              0             0             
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
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 714/714 candidates from whitelist layers.  
  \[Budget\] H\_global=514, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 178 (25.0% of 714). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 191: score=0.199146, benefit=2235340.750000  
  \[Prune\] features.12 filter 141: score=0.201221, benefit=2235340.750000  
  \[Prune\] features.12 filter 125: score=0.205304, benefit=2235340.750000  
  \[Prune\] features.12 filter 66: score=0.209809, benefit=2235340.750000  
  \[Prune\] features.12 filter 162: score=0.221023, benefit=2235340.750000  
  \[Prune\] features.12 filter 140: score=0.235555, benefit=2235340.750000  
  \[Prune\] features.12 filter 99: score=0.239850, benefit=2235340.750000  
  \[Prune\] features.12 filter 122: score=0.243437, benefit=2235340.750000  
  \[Prune\] features.12 filter 64: score=0.248053, benefit=2235340.750000  
  \[Prune\] features.12 filter 56: score=0.248087, benefit=2235340.750000  
\[Global\] Round 33: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 200 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0270 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0640 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/13: PASSED. Acc: 0.8875 (Δ: \+0.0010)  
  \> Chunk 2/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 198 channels at features.12  
  \> Chunk 2/13: PASSED. Acc: 0.8845 (Δ: \-0.0030)  
  \> Chunk 3/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 196 channels at features.12  
  \> Chunk 3/13: PASSED. Acc: 0.8845 (Δ: \+0.0000)  
  \> Chunk 4/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 194 channels at features.12  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0150 (Max: 0.0150) ✓  
     Step Class Drop: 0.0450 (Max: 0.0450) ❌ EXCEEDED  
     Accuracy: 0.8845 → 0.8695 (Δ=0.0150)  
     Per-class: {0: 0.7630000114440918, 1: 0.9760000109672546}  
     Filters pruned this chunk: 2  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
     Chunk size halved to 1\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 33 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             202 → 196               −6          2.97%     6         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             316           608           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 33...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 34 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 708/708 candidates from whitelist layers.  
  \[Budget\] H\_global=508, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 177 (25.0% of 708). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 158: score=0.192446, benefit=2235340.750000  
  \[Prune\] features.12 filter 138: score=0.203350, benefit=2235340.750000  
  \[Prune\] features.12 filter 98: score=0.207361, benefit=2235340.750000  
  \[Prune\] features.12 filter 121: score=0.210207, benefit=2235340.750000  
  \[Prune\] features.12 filter 56: score=0.216299, benefit=2235340.750000  
  \[Prune\] features.12 filter 64: score=0.216722, benefit=2235340.750000  
  \[Prune\] features.12 filter 189: score=0.218069, benefit=2235340.750000  
  \[Prune\] features.12 filter 30: score=0.225947, benefit=2235340.750000  
  \[Prune\] features.12 filter 27: score=0.232026, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.232936, benefit=2235340.750000  
\[Global\] Round 34: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 194 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0430 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1060 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0430 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.1060 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8715  
     Per-class: {0: 0.7770000100135803, 1: 0.9660000205039978}  
     Total rounds completed: 34  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 34 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             196 → 196               −0          0.00%     26        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             316           634           
features.8              0             0             
features.4              0             0             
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
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 708/708 candidates from whitelist layers.  
  \[Budget\] H\_global=508, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 177 (25.0% of 708). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 158: score=0.193344, benefit=2235340.750000  
  \[Prune\] features.12 filter 138: score=0.202226, benefit=2235340.750000  
  \[Prune\] features.12 filter 98: score=0.206121, benefit=2235340.750000  
  \[Prune\] features.12 filter 121: score=0.207013, benefit=2235340.750000  
  \[Prune\] features.12 filter 64: score=0.211599, benefit=2235340.750000  
  \[Prune\] features.12 filter 56: score=0.215661, benefit=2235340.750000  
  \[Prune\] features.12 filter 189: score=0.218069, benefit=2235340.750000  
  \[Prune\] features.12 filter 30: score=0.225861, benefit=2235340.750000  
  \[Prune\] features.12 filter 27: score=0.231377, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.233533, benefit=2235340.750000  
\[Global\] Round 35: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 194 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0405 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1000 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0405 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.1000 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8740  
     Per-class: {0: 0.7829999923706055, 1: 0.9649999737739563}  
     Total rounds completed: 35  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 35 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             196 → 196               −0          0.00%     26        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             316           660           
features.8              0             0             
features.4              0             0             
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
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 708/708 candidates from whitelist layers.  
  \[Budget\] H\_global=508, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 177 (25.0% of 708). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 158: score=0.192282, benefit=2235340.750000  
  \[Prune\] features.12 filter 138: score=0.203383, benefit=2235340.750000  
  \[Prune\] features.12 filter 98: score=0.206020, benefit=2235340.750000  
  \[Prune\] features.12 filter 121: score=0.208632, benefit=2235340.750000  
  \[Prune\] features.12 filter 64: score=0.209677, benefit=2235340.750000  
  \[Prune\] features.12 filter 56: score=0.215929, benefit=2235340.750000  
  \[Prune\] features.12 filter 189: score=0.218069, benefit=2235340.750000  
  \[Prune\] features.12 filter 30: score=0.225385, benefit=2235340.750000  
  \[Prune\] features.12 filter 27: score=0.230733, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.232261, benefit=2235340.750000  
\[Global\] Round 36: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 194 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0375 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0930 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0375 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0930 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8770  
     Per-class: {0: 0.7900000214576721, 1: 0.9639999866485596}  
     Total rounds completed: 36  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 36 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             196 → 196               −0          0.00%     26        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             316           686           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 36 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 37 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 708/708 candidates from whitelist layers.  
  \[Budget\] H\_global=508, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 177 (25.0% of 708). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 158: score=0.190597, benefit=2235340.750000  
  \[Prune\] features.12 filter 138: score=0.200857, benefit=2235340.750000  
  \[Prune\] features.12 filter 98: score=0.204229, benefit=2235340.750000  
  \[Prune\] features.12 filter 121: score=0.208017, benefit=2235340.750000  
  \[Prune\] features.12 filter 64: score=0.213006, benefit=2235340.750000  
  \[Prune\] features.12 filter 56: score=0.217199, benefit=2235340.750000  
  \[Prune\] features.12 filter 189: score=0.218069, benefit=2235340.750000  
  \[Prune\] features.12 filter 30: score=0.223712, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.229999, benefit=2235340.750000  
  \[Prune\] features.12 filter 27: score=0.231039, benefit=2235340.750000  
\[Global\] Round 37: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 194 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0365 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0880 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0365 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0880 (Max: 0.0900) ✓  
     Baseline: 0.9145, Current: 0.8780  
     Per-class: {0: 0.7950000166893005, 1: 0.9610000252723694}  
     Total rounds completed: 37  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 37 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             196 → 196               −0          0.00%     26        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             316           712           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 37 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 38 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 708/708 candidates from whitelist layers.  
  \[Budget\] H\_global=508, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 177 (25.0% of 708). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 158: score=0.192090, benefit=2235340.750000  
  \[Prune\] features.12 filter 138: score=0.203427, benefit=2235340.750000  
  \[Prune\] features.12 filter 98: score=0.206426, benefit=2235340.750000  
  \[Prune\] features.12 filter 121: score=0.209171, benefit=2235340.750000  
  \[Prune\] features.12 filter 64: score=0.216471, benefit=2235340.750000  
  \[Prune\] features.12 filter 189: score=0.218069, benefit=2235340.750000  
  \[Prune\] features.12 filter 56: score=0.218107, benefit=2235340.750000  
  \[Prune\] features.12 filter 30: score=0.225557, benefit=2235340.750000  
  \[Prune\] features.12 filter 27: score=0.231073, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.232297, benefit=2235340.750000  
\[Global\] Round 38: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 194 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0340 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0820 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0340 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0820 (Max: 0.0900) ✓  
     Baseline: 0.9145, Current: 0.8805  
     Per-class: {0: 0.8009999990463257, 1: 0.9599999785423279}  
     Total rounds completed: 38  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 38 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             196 → 196               −0          0.00%     26        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             316           738           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 38 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 39 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 708/708 candidates from whitelist layers.  
  \[Budget\] H\_global=508, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 177 (25.0% of 708). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 158: score=0.193572, benefit=2235340.750000  
  \[Prune\] features.12 filter 138: score=0.208133, benefit=2235340.750000  
  \[Prune\] features.12 filter 98: score=0.210341, benefit=2235340.750000  
  \[Prune\] features.12 filter 121: score=0.212851, benefit=2235340.750000  
  \[Prune\] features.12 filter 64: score=0.216225, benefit=2235340.750000  
  \[Prune\] features.12 filter 189: score=0.218069, benefit=2235340.750000  
  \[Prune\] features.12 filter 56: score=0.221068, benefit=2235340.750000  
  \[Prune\] features.12 filter 30: score=0.227550, benefit=2235340.750000  
  \[Prune\] features.12 filter 27: score=0.232902, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.233679, benefit=2235340.750000  
\[Global\] Round 39: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 194 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0295 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0730 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/13: PASSED. Acc: 0.8850 (Δ: \+0.0005)  
  \> Chunk 2/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 192 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0415 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.1060 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8730  
     Per-class: {0: 0.7770000100135803, 1: 0.968999981880188}  
     Total rounds completed: 39  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 39 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             196 → 194               −2          1.02%     2         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             318           740           
features.8              0             0             
features.4              0             0             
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
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 706/706 candidates from whitelist layers.  
  \[Budget\] H\_global=506, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 176 (25.0% of 706). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 98: score=0.210686, benefit=2235340.750000  
  \[Prune\] features.12 filter 121: score=0.213215, benefit=2235340.750000  
  \[Prune\] features.12 filter 64: score=0.213520, benefit=2235340.750000  
  \[Prune\] features.12 filter 187: score=0.218069, benefit=2235340.750000  
  \[Prune\] features.12 filter 56: score=0.218514, benefit=2235340.750000  
  \[Prune\] features.12 filter 30: score=0.228843, benefit=2235340.750000  
  \[Prune\] features.12 filter 27: score=0.230884, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.234766, benefit=2235340.750000  
  \[Prune\] features.12 filter 170: score=0.240204, benefit=2235340.750000  
  \[Prune\] features.12 filter 24: score=0.242918, benefit=2235340.750000  
\[Global\] Round 40: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 192 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0395 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0980 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0395 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0980 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8750  
     Per-class: {0: 0.7850000262260437, 1: 0.9649999737739563}  
     Total rounds completed: 40  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 40 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             194 → 194               −0          0.00%     26        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             318           766           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 40 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 41 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 706/706 candidates from whitelist layers.  
  \[Budget\] H\_global=506, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 176 (25.0% of 706). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 98: score=0.211222, benefit=2235340.750000  
  \[Prune\] features.12 filter 64: score=0.213334, benefit=2235340.750000  
  \[Prune\] features.12 filter 121: score=0.215891, benefit=2235340.750000  
  \[Prune\] features.12 filter 187: score=0.218069, benefit=2235340.750000  
  \[Prune\] features.12 filter 56: score=0.220942, benefit=2235340.750000  
  \[Prune\] features.12 filter 30: score=0.228921, benefit=2235340.750000  
  \[Prune\] features.12 filter 27: score=0.233366, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.234846, benefit=2235340.750000  
  \[Prune\] features.12 filter 170: score=0.239344, benefit=2235340.750000  
  \[Prune\] features.12 filter 24: score=0.245013, benefit=2235340.750000  
\[Global\] Round 41: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 192 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0420 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1080 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0420 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.1080 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8725  
     Per-class: {0: 0.7749999761581421, 1: 0.9700000286102295}  
     Total rounds completed: 41  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 41 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             194 → 194               −0          0.00%     26        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             318           792           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 41 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 42 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 706/706 candidates from whitelist layers.  
  \[Budget\] H\_global=506, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 176 (25.0% of 706). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 64: score=0.207769, benefit=2235340.750000  
  \[Prune\] features.12 filter 98: score=0.209117, benefit=2235340.750000  
  \[Prune\] features.12 filter 121: score=0.213902, benefit=2235340.750000  
  \[Prune\] features.12 filter 187: score=0.218069, benefit=2235340.750000  
  \[Prune\] features.12 filter 56: score=0.220578, benefit=2235340.750000  
  \[Prune\] features.12 filter 30: score=0.228170, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.233117, benefit=2235340.750000  
  \[Prune\] features.12 filter 27: score=0.233725, benefit=2235340.750000  
  \[Prune\] features.12 filter 170: score=0.239392, benefit=2235340.750000  
  \[Prune\] features.12 filter 47: score=0.243580, benefit=2235340.750000  
\[Global\] Round 42: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 192 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0410 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1020 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0410 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.1020 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8735  
     Per-class: {0: 0.781000018119812, 1: 0.9660000205039978}  
     Total rounds completed: 42  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 42 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             194 → 194               −0          0.00%     26        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             318           818           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 42 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 43 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 706/706 candidates from whitelist layers.  
  \[Budget\] H\_global=506, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 176 (25.0% of 706). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 64: score=0.205078, benefit=2235340.750000  
  \[Prune\] features.12 filter 98: score=0.207051, benefit=2235340.750000  
  \[Prune\] features.12 filter 121: score=0.212220, benefit=2235340.750000  
  \[Prune\] features.12 filter 56: score=0.215268, benefit=2235340.750000  
  \[Prune\] features.12 filter 187: score=0.218069, benefit=2235340.750000  
  \[Prune\] features.12 filter 27: score=0.227471, benefit=2235340.750000  
  \[Prune\] features.12 filter 30: score=0.227507, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.231587, benefit=2235340.750000  
  \[Prune\] features.12 filter 47: score=0.237631, benefit=2235340.750000  
  \[Prune\] features.12 filter 24: score=0.238331, benefit=2235340.750000  
\[Global\] Round 43: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 192 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0380 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0950 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0380 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0950 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8765  
     Per-class: {0: 0.7879999876022339, 1: 0.9649999737739563}  
     Total rounds completed: 43  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 43 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             194 → 194               −0          0.00%     26        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             318           844           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 43 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 44 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 706/706 candidates from whitelist layers.  
  \[Budget\] H\_global=506, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 176 (25.0% of 706). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 64: score=0.204033, benefit=2235340.750000  
  \[Prune\] features.12 filter 98: score=0.207229, benefit=2235340.750000  
  \[Prune\] features.12 filter 121: score=0.212120, benefit=2235340.750000  
  \[Prune\] features.12 filter 56: score=0.214578, benefit=2235340.750000  
  \[Prune\] features.12 filter 187: score=0.218069, benefit=2235340.750000  
  \[Prune\] features.12 filter 27: score=0.225527, benefit=2235340.750000  
  \[Prune\] features.12 filter 30: score=0.227262, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.230926, benefit=2235340.750000  
  \[Prune\] features.12 filter 47: score=0.236055, benefit=2235340.750000  
  \[Prune\] features.12 filter 24: score=0.237833, benefit=2235340.750000  
\[Global\] Round 44: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 192 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0365 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0910 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0365 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0910 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8780  
     Per-class: {0: 0.7919999957084656, 1: 0.9639999866485596}  
     Total rounds completed: 44  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 44 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             194 → 194               −0          0.00%     26        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             318           870           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 44 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 45 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 706/706 candidates from whitelist layers.  
  \[Budget\] H\_global=506, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 176 (25.0% of 706). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 64: score=0.200840, benefit=2235340.750000  
  \[Prune\] features.12 filter 98: score=0.205737, benefit=2235340.750000  
  \[Prune\] features.12 filter 121: score=0.208275, benefit=2235340.750000  
  \[Prune\] features.12 filter 56: score=0.211885, benefit=2235340.750000  
  \[Prune\] features.12 filter 187: score=0.218069, benefit=2235340.750000  
  \[Prune\] features.12 filter 27: score=0.222159, benefit=2235340.750000  
  \[Prune\] features.12 filter 30: score=0.226360, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.229948, benefit=2235340.750000  
  \[Prune\] features.12 filter 47: score=0.231801, benefit=2235340.750000  
  \[Prune\] features.12 filter 24: score=0.235671, benefit=2235340.750000  
\[Global\] Round 45: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 192 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0355 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0880 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0355 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0880 (Max: 0.0900) ✓  
     Baseline: 0.9145, Current: 0.8790  
     Per-class: {0: 0.7950000166893005, 1: 0.9629999995231628}  
     Total rounds completed: 45  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 45 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             194 → 194               −0          0.00%     26        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             318           896           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 45 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 46 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 706/706 candidates from whitelist layers.  
  \[Budget\] H\_global=506, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 176 (25.0% of 706). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 64: score=0.200670, benefit=2235340.750000  
  \[Prune\] features.12 filter 98: score=0.201824, benefit=2235340.750000  
  \[Prune\] features.12 filter 56: score=0.207000, benefit=2235340.750000  
  \[Prune\] features.12 filter 121: score=0.209142, benefit=2235340.750000  
  \[Prune\] features.12 filter 27: score=0.217028, benefit=2235340.750000  
  \[Prune\] features.12 filter 187: score=0.218069, benefit=2235340.750000  
  \[Prune\] features.12 filter 30: score=0.223213, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.225711, benefit=2235340.750000  
  \[Prune\] features.12 filter 47: score=0.229864, benefit=2235340.750000  
  \[Prune\] features.12 filter 24: score=0.230310, benefit=2235340.750000  
\[Global\] Round 46: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 192 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0335 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0830 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0335 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0830 (Max: 0.0900) ✓  
     Baseline: 0.9145, Current: 0.8810  
     Per-class: {0: 0.800000011920929, 1: 0.9620000123977661}  
     Total rounds completed: 46  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 46 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             194 → 194               −0          0.00%     26        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             318           922           
features.8              0             0             
features.4              0             0             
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
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 706/706 candidates from whitelist layers.  
  \[Budget\] H\_global=506, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 176 (25.0% of 706). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 64: score=0.199650, benefit=2235340.750000  
  \[Prune\] features.12 filter 98: score=0.201034, benefit=2235340.750000  
  \[Prune\] features.12 filter 56: score=0.205735, benefit=2235340.750000  
  \[Prune\] features.12 filter 121: score=0.207266, benefit=2235340.750000  
  \[Prune\] features.12 filter 27: score=0.214556, benefit=2235340.750000  
  \[Prune\] features.12 filter 187: score=0.218069, benefit=2235340.750000  
  \[Prune\] features.12 filter 30: score=0.223352, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.226023, benefit=2235340.750000  
  \[Prune\] features.12 filter 24: score=0.227468, benefit=2235340.750000  
  \[Prune\] features.12 filter 47: score=0.228360, benefit=2235340.750000  
\[Global\] Round 47: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 192 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0320 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0800 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0320 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0800 (Max: 0.0900) ✓  
     Baseline: 0.9145, Current: 0.8825  
     Per-class: {0: 0.8029999732971191, 1: 0.9620000123977661}  
     Total rounds completed: 47  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 47 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             194 → 194               −0          0.00%     26        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             318           948           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 47 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 48 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 706/706 candidates from whitelist layers.  
  \[Budget\] H\_global=506, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 176 (25.0% of 706). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 64: score=0.195233, benefit=2235340.750000  
  \[Prune\] features.12 filter 98: score=0.197694, benefit=2235340.750000  
  \[Prune\] features.12 filter 56: score=0.201758, benefit=2235340.750000  
  \[Prune\] features.12 filter 121: score=0.205985, benefit=2235340.750000  
  \[Prune\] features.12 filter 27: score=0.208758, benefit=2235340.750000  
  \[Prune\] features.12 filter 187: score=0.218069, benefit=2235340.750000  
  \[Prune\] features.12 filter 30: score=0.220841, benefit=2235340.750000  
  \[Prune\] features.12 filter 24: score=0.221312, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.223133, benefit=2235340.750000  
  \[Prune\] features.12 filter 47: score=0.223660, benefit=2235340.750000  
\[Global\] Round 48: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 192 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0295 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0740 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/13: PASSED. Acc: 0.8850 (Δ: \+0.0000)  
  \> Chunk 2/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 190 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0345 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0900 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8800  
     Per-class: {0: 0.7929999828338623, 1: 0.9670000076293945}  
     Total rounds completed: 48  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 48 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             194 → 192               −2          1.03%     2         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             320           950           
features.8              0             0             
features.4              0             0             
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
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 704/704 candidates from whitelist layers.  
  \[Budget\] H\_global=504, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 176 (25.0% of 704). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 56: score=0.201419, benefit=2235340.750000  
  \[Prune\] features.12 filter 119: score=0.208152, benefit=2235340.750000  
  \[Prune\] features.12 filter 27: score=0.211000, benefit=2235340.750000  
  \[Prune\] features.12 filter 185: score=0.218069, benefit=2235340.750000  
  \[Prune\] features.12 filter 30: score=0.221460, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.222819, benefit=2235340.750000  
  \[Prune\] features.12 filter 24: score=0.223595, benefit=2235340.750000  
  \[Prune\] features.12 filter 47: score=0.225100, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.232316, benefit=2235340.750000  
  \[Prune\] features.12 filter 168: score=0.238465, benefit=2235340.750000  
\[Global\] Round 49: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 190 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0315 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0810 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0315 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0810 (Max: 0.0900) ✓  
     Baseline: 0.9145, Current: 0.8830  
     Per-class: {0: 0.8019999861717224, 1: 0.9639999866485596}  
     Total rounds completed: 49  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 49 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             192 → 192               −0          0.00%     26        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             320           976           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 49 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 50 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 704/704 candidates from whitelist layers.  
  \[Budget\] H\_global=504, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 176 (25.0% of 704). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 56: score=0.203002, benefit=2235340.750000  
  \[Prune\] features.12 filter 119: score=0.208423, benefit=2235340.750000  
  \[Prune\] features.12 filter 27: score=0.211305, benefit=2235340.750000  
  \[Prune\] features.12 filter 185: score=0.218069, benefit=2235340.750000  
  \[Prune\] features.12 filter 30: score=0.223520, benefit=2235340.750000  
  \[Prune\] features.12 filter 24: score=0.224816, benefit=2235340.750000  
  \[Prune\] features.12 filter 47: score=0.225820, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.226024, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.235535, benefit=2235340.750000  
  \[Prune\] features.12 filter 168: score=0.238694, benefit=2235340.750000  
\[Global\] Round 50: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 190 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0275 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0690 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/13: PASSED. Acc: 0.8870 (Δ: \+0.0020)  
  \> Chunk 2/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 188 channels at features.12  
  \> Chunk 2/13: PASSED. Acc: 0.8875 (Δ: \+0.0005)  
  \> Chunk 3/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 186 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0400 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0970 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8745  
     Per-class: {0: 0.7860000133514404, 1: 0.9629999995231628}  
     Total rounds completed: 50  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 50 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             192 → 188               −4          2.08%     4         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             324           980           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 50...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 50 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 51 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 700/700 candidates from whitelist layers.  
  \[Budget\] H\_global=500, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 175 (25.0% of 700). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 182: score=0.218069, benefit=2235340.750000  
  \[Prune\] features.12 filter 29: score=0.225418, benefit=2235340.750000  
  \[Prune\] features.12 filter 46: score=0.226041, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.228083, benefit=2235340.750000  
  \[Prune\] features.12 filter 24: score=0.230637, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.237874, benefit=2235340.750000  
  \[Prune\] features.12 filter 165: score=0.239796, benefit=2235340.750000  
  \[Prune\] features.12 filter 49: score=0.240026, benefit=2235340.750000  
  \[Prune\] features.12 filter 61: score=0.254924, benefit=2235340.750000  
  \[Prune\] features.12 filter 30: score=0.260277, benefit=2235340.750000  
\[Global\] Round 51: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 186 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0305 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0750 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0305 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0750 (Max: 0.0900) ✓  
     Baseline: 0.9145, Current: 0.8840  
     Per-class: {0: 0.8080000281333923, 1: 0.9599999785423279}  
     Total rounds completed: 51  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 51 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             188 → 188               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             324           1,005         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 51 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 52 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 700/700 candidates from whitelist layers.  
  \[Budget\] H\_global=500, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 175 (25.0% of 700). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 182: score=0.218069, benefit=2235340.750000  
  \[Prune\] features.12 filter 29: score=0.223791, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.226861, benefit=2235340.750000  
  \[Prune\] features.12 filter 46: score=0.233051, benefit=2235340.750000  
  \[Prune\] features.12 filter 24: score=0.233052, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.236382, benefit=2235340.750000  
  \[Prune\] features.12 filter 49: score=0.239672, benefit=2235340.750000  
  \[Prune\] features.12 filter 165: score=0.239888, benefit=2235340.750000  
  \[Prune\] features.12 filter 61: score=0.253063, benefit=2235340.750000  
  \[Prune\] features.12 filter 30: score=0.264065, benefit=2235340.750000  
\[Global\] Round 52: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 186 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0275 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0680 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/13: PASSED. Acc: 0.8870 (Δ: \-0.0005)  
  \> Chunk 2/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 184 channels at features.12  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0290 (Max: 0.0150) ❌ EXCEEDED  
     Step Class Drop: 0.0720 (Max: 0.0450) ❌ EXCEEDED  
     Accuracy: 0.8870 → 0.8580 (Δ=0.0290)  
     Per-class: {0: 0.7429999709129333, 1: 0.9729999899864197}  
     Filters pruned this chunk: 2  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
     Chunk size halved to 1\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 52 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             188 → 186               −2          1.06%     2         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             326           1,007         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 52...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 53 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 698/698 candidates from whitelist layers.  
  \[Budget\] H\_global=498, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 698). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.196428, benefit=2235340.750000  
  \[Prune\] features.12 filter 45: score=0.197871, benefit=2235340.750000  
  \[Prune\] features.12 filter 24: score=0.199254, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.204454, benefit=2235340.750000  
  \[Prune\] features.12 filter 48: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 164: score=0.215156, benefit=2235340.750000  
  \[Prune\] features.12 filter 60: score=0.227175, benefit=2235340.750000  
  \[Prune\] features.12 filter 29: score=0.234699, benefit=2235340.750000  
  \[Prune\] features.12 filter 155: score=0.237758, benefit=2235340.750000  
  \[Prune\] features.12 filter 169: score=0.250231, benefit=2235340.750000  
\[Global\] Round 53: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 184 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0570 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1410 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0295 (Max: 0.0150) ❌ EXCEEDED  
     Step Class Drop: 0.0730 (Max: 0.0450) ❌ EXCEEDED  
     Accuracy: 0.8870 → 0.8575 (Δ=0.0295)  
     Per-class: {0: 0.7419999837875366, 1: 0.9729999899864197}  
     Filters pruned this chunk: 2  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
     Chunk size halved to 1\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 53 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             186 → 186               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             326           1,032         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 54 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 698/698 candidates from whitelist layers.  
  \[Budget\] H\_global=498, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 698). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.197308, benefit=2235340.750000  
  \[Prune\] features.12 filter 24: score=0.202328, benefit=2235340.750000  
  \[Prune\] features.12 filter 45: score=0.205493, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.205835, benefit=2235340.750000  
  \[Prune\] features.12 filter 48: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 164: score=0.214579, benefit=2235340.750000  
  \[Prune\] features.12 filter 60: score=0.227381, benefit=2235340.750000  
  \[Prune\] features.12 filter 29: score=0.238081, benefit=2235340.750000  
  \[Prune\] features.12 filter 155: score=0.238149, benefit=2235340.750000  
  \[Prune\] features.12 filter 169: score=0.250741, benefit=2235340.750000  
\[Global\] Round 54: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 184 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0570 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1400 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0295 (Max: 0.0150) ❌ EXCEEDED  
     Step Class Drop: 0.0720 (Max: 0.0450) ❌ EXCEEDED  
     Accuracy: 0.8870 → 0.8575 (Δ=0.0295)  
     Per-class: {0: 0.7429999709129333, 1: 0.972000002861023}  
     Filters pruned this chunk: 2  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
     Chunk size halved to 1\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 54 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             186 → 186               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             326           1,057         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 55 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 698/698 candidates from whitelist layers.  
  \[Budget\] H\_global=498, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 698). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.196770, benefit=2235340.750000  
  \[Prune\] features.12 filter 24: score=0.202183, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.205350, benefit=2235340.750000  
  \[Prune\] features.12 filter 45: score=0.205864, benefit=2235340.750000  
  \[Prune\] features.12 filter 48: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 164: score=0.210876, benefit=2235340.750000  
  \[Prune\] features.12 filter 60: score=0.225340, benefit=2235340.750000  
  \[Prune\] features.12 filter 155: score=0.237053, benefit=2235340.750000  
  \[Prune\] features.12 filter 29: score=0.237373, benefit=2235340.750000  
  \[Prune\] features.12 filter 169: score=0.250444, benefit=2235340.750000  
\[Global\] Round 55: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 184 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0530 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1320 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0255 (Max: 0.0150) ❌ EXCEEDED  
     Step Class Drop: 0.0640 (Max: 0.0450) ❌ EXCEEDED  
     Accuracy: 0.8870 → 0.8615 (Δ=0.0255)  
     Per-class: {0: 0.7509999871253967, 1: 0.972000002861023}  
     Filters pruned this chunk: 2  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
     Chunk size halved to 1\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 55 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             186 → 186               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             326           1,082         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 56 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 698/698 candidates from whitelist layers.  
  \[Budget\] H\_global=498, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 698). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.197384, benefit=2235340.750000  
  \[Prune\] features.12 filter 24: score=0.205110, benefit=2235340.750000  
  \[Prune\] features.12 filter 164: score=0.205184, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.205268, benefit=2235340.750000  
  \[Prune\] features.12 filter 45: score=0.208417, benefit=2235340.750000  
  \[Prune\] features.12 filter 48: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 60: score=0.224597, benefit=2235340.750000  
  \[Prune\] features.12 filter 155: score=0.237349, benefit=2235340.750000  
  \[Prune\] features.12 filter 29: score=0.237480, benefit=2235340.750000  
  \[Prune\] features.12 filter 169: score=0.251526, benefit=2235340.750000  
\[Global\] Round 56: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 184 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0495 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1240 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0220 (Max: 0.0150) ❌ EXCEEDED  
     Step Class Drop: 0.0560 (Max: 0.0450) ❌ EXCEEDED  
     Accuracy: 0.8870 → 0.8650 (Δ=0.0220)  
     Per-class: {0: 0.7590000033378601, 1: 0.9710000157356262}  
     Filters pruned this chunk: 2  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
     Chunk size halved to 1\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 56 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             186 → 186               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             326           1,107         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 57 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 698/698 candidates from whitelist layers.  
  \[Budget\] H\_global=498, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 698). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.197826, benefit=2235340.750000  
  \[Prune\] features.12 filter 24: score=0.201422, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.204470, benefit=2235340.750000  
  \[Prune\] features.12 filter 164: score=0.204708, benefit=2235340.750000  
  \[Prune\] features.12 filter 45: score=0.204812, benefit=2235340.750000  
  \[Prune\] features.12 filter 48: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 60: score=0.224777, benefit=2235340.750000  
  \[Prune\] features.12 filter 29: score=0.232400, benefit=2235340.750000  
  \[Prune\] features.12 filter 155: score=0.237575, benefit=2235340.750000  
  \[Prune\] features.12 filter 169: score=0.251423, benefit=2235340.750000  
\[Global\] Round 57: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 184 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0470 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1170 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0195 (Max: 0.0150) ❌ EXCEEDED  
     Step Class Drop: 0.0490 (Max: 0.0450) ❌ EXCEEDED  
     Accuracy: 0.8870 → 0.8675 (Δ=0.0195)  
     Per-class: {0: 0.765999972820282, 1: 0.968999981880188}  
     Filters pruned this chunk: 2  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
     Chunk size halved to 1\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 57 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             186 → 186               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             326           1,132         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 58 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 698/698 candidates from whitelist layers.  
  \[Budget\] H\_global=498, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 698). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.198340, benefit=2235340.750000  
  \[Prune\] features.12 filter 164: score=0.202807, benefit=2235340.750000  
  \[Prune\] features.12 filter 24: score=0.203567, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.204938, benefit=2235340.750000  
  \[Prune\] features.12 filter 45: score=0.205855, benefit=2235340.750000  
  \[Prune\] features.12 filter 48: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 60: score=0.224519, benefit=2235340.750000  
  \[Prune\] features.12 filter 29: score=0.233007, benefit=2235340.750000  
  \[Prune\] features.12 filter 155: score=0.238855, benefit=2235340.750000  
  \[Prune\] features.12 filter 169: score=0.251808, benefit=2235340.750000  
\[Global\] Round 58: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 184 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0360 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0700 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0360 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0700 (Max: 0.0900) ✓  
     Baseline: 0.9145, Current: 0.8785  
     Per-class: {0: 0.8130000233650208, 1: 0.9440000057220459}  
     Total rounds completed: 58  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 58 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             186 → 186               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             326           1,157         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 58 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 59 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 698/698 candidates from whitelist layers.  
  \[Budget\] H\_global=498, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 698). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.198258, benefit=2235340.750000  
  \[Prune\] features.12 filter 164: score=0.201939, benefit=2235340.750000  
  \[Prune\] features.12 filter 24: score=0.202309, benefit=2235340.750000  
  \[Prune\] features.12 filter 45: score=0.202772, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.203931, benefit=2235340.750000  
  \[Prune\] features.12 filter 48: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 60: score=0.226392, benefit=2235340.750000  
  \[Prune\] features.12 filter 29: score=0.233333, benefit=2235340.750000  
  \[Prune\] features.12 filter 155: score=0.240499, benefit=2235340.750000  
  \[Prune\] features.12 filter 169: score=0.252365, benefit=2235340.750000  
\[Global\] Round 59: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 184 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0360 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0680 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0360 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0680 (Max: 0.0900) ✓  
     Baseline: 0.9145, Current: 0.8785  
     Per-class: {0: 0.8149999976158142, 1: 0.9419999718666077}  
     Total rounds completed: 59  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 59 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             186 → 186               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             326           1,182         
features.8              0             0             
features.4              0             0             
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
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 698/698 candidates from whitelist layers.  
  \[Budget\] H\_global=498, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 698). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 24: score=0.197112, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.197798, benefit=2235340.750000  
  \[Prune\] features.12 filter 45: score=0.200152, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.202319, benefit=2235340.750000  
  \[Prune\] features.12 filter 164: score=0.203009, benefit=2235340.750000  
  \[Prune\] features.12 filter 48: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 60: score=0.228229, benefit=2235340.750000  
  \[Prune\] features.12 filter 29: score=0.229502, benefit=2235340.750000  
  \[Prune\] features.12 filter 155: score=0.241364, benefit=2235340.750000  
  \[Prune\] features.12 filter 169: score=0.252494, benefit=2235340.750000  
\[Global\] Round 60: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 184 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0400 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1020 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0400 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.1020 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8745  
     Per-class: {0: 0.781000018119812, 1: 0.9679999947547913}  
     Total rounds completed: 60  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 60 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             186 → 186               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             326           1,207         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 60 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 61 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 698/698 candidates from whitelist layers.  
  \[Budget\] H\_global=498, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 698). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 24: score=0.195387, benefit=2235340.750000  
  \[Prune\] features.12 filter 45: score=0.196408, benefit=2235340.750000  
  \[Prune\] features.12 filter 0: score=0.197462, benefit=2235340.750000  
  \[Prune\] features.12 filter 164: score=0.199621, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.201267, benefit=2235340.750000  
  \[Prune\] features.12 filter 48: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 29: score=0.227620, benefit=2235340.750000  
  \[Prune\] features.12 filter 60: score=0.228385, benefit=2235340.750000  
  \[Prune\] features.12 filter 155: score=0.240948, benefit=2235340.750000  
  \[Prune\] features.12 filter 135: score=0.251317, benefit=2235340.750000  
\[Global\] Round 61: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 184 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0255 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0550 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/13: PASSED. Acc: 0.8890 (Δ: \+0.0020)  
  \> Chunk 2/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 182 channels at features.12  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0170 (Max: 0.0150) ❌ EXCEEDED  
     Step Class Drop: 0.0510 (Max: 0.0450) ❌ EXCEEDED  
     Accuracy: 0.8890 → 0.8720 (Δ=0.0170)  
     Per-class: {0: 0.7770000100135803, 1: 0.9670000076293945}  
     Filters pruned this chunk: 2  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
     Chunk size halved to 1\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 61 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             186 → 184               −2          1.08%     2         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             328           1,209         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 61...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 62 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 696/696 candidates from whitelist layers.  
  \[Budget\] H\_global=496, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 696). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.196681, benefit=2235340.750000  
  \[Prune\] features.12 filter 162: score=0.200288, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.200711, benefit=2235340.750000  
  \[Prune\] features.12 filter 46: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 58: score=0.227284, benefit=2235340.750000  
  \[Prune\] features.12 filter 28: score=0.232737, benefit=2235340.750000  
  \[Prune\] features.12 filter 153: score=0.240590, benefit=2235340.750000  
  \[Prune\] features.12 filter 167: score=0.251102, benefit=2235340.750000  
  \[Prune\] features.12 filter 4: score=0.255128, benefit=2235340.750000  
  \[Prune\] features.12 filter 133: score=0.258819, benefit=2235340.750000  
\[Global\] Round 62: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 182 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0365 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0790 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0365 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0790 (Max: 0.0900) ✓  
     Baseline: 0.9145, Current: 0.8780  
     Per-class: {0: 0.8040000200271606, 1: 0.9520000219345093}  
     Total rounds completed: 62  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 62 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             184 → 184               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             328           1,234         
features.8              0             0             
features.4              0             0             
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
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 696/696 candidates from whitelist layers.  
  \[Budget\] H\_global=496, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 696). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.196176, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.200935, benefit=2235340.750000  
  \[Prune\] features.12 filter 162: score=0.201765, benefit=2235340.750000  
  \[Prune\] features.12 filter 46: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 58: score=0.227121, benefit=2235340.750000  
  \[Prune\] features.12 filter 28: score=0.232105, benefit=2235340.750000  
  \[Prune\] features.12 filter 153: score=0.240462, benefit=2235340.750000  
  \[Prune\] features.12 filter 167: score=0.250498, benefit=2235340.750000  
  \[Prune\] features.12 filter 4: score=0.256028, benefit=2235340.750000  
  \[Prune\] features.12 filter 133: score=0.258336, benefit=2235340.750000  
\[Global\] Round 63: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 182 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0520 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1310 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0265 (Max: 0.0150) ❌ EXCEEDED  
     Step Class Drop: 0.0760 (Max: 0.0450) ❌ EXCEEDED  
     Accuracy: 0.8890 → 0.8625 (Δ=0.0265)  
     Per-class: {0: 0.7519999742507935, 1: 0.9729999899864197}  
     Filters pruned this chunk: 2  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
     Chunk size halved to 1\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 63 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             184 → 184               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             328           1,259         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 64 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 696/696 candidates from whitelist layers.  
  \[Budget\] H\_global=496, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 696). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.195165, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.200748, benefit=2235340.750000  
  \[Prune\] features.12 filter 162: score=0.202245, benefit=2235340.750000  
  \[Prune\] features.12 filter 46: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 58: score=0.226371, benefit=2235340.750000  
  \[Prune\] features.12 filter 28: score=0.229639, benefit=2235340.750000  
  \[Prune\] features.12 filter 153: score=0.239947, benefit=2235340.750000  
  \[Prune\] features.12 filter 167: score=0.249559, benefit=2235340.750000  
  \[Prune\] features.12 filter 133: score=0.255232, benefit=2235340.750000  
  \[Prune\] features.12 filter 4: score=0.255784, benefit=2235340.750000  
\[Global\] Round 64: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 182 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0505 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1260 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0250 (Max: 0.0150) ❌ EXCEEDED  
     Step Class Drop: 0.0710 (Max: 0.0450) ❌ EXCEEDED  
     Accuracy: 0.8890 → 0.8640 (Δ=0.0250)  
     Per-class: {0: 0.7570000290870667, 1: 0.9710000157356262}  
     Filters pruned this chunk: 2  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
     Chunk size halved to 1\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 64 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             184 → 184               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             328           1,284         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 65 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 696/696 candidates from whitelist layers.  
  \[Budget\] H\_global=496, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 696). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.194658, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.199915, benefit=2235340.750000  
  \[Prune\] features.12 filter 162: score=0.201316, benefit=2235340.750000  
  \[Prune\] features.12 filter 46: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 58: score=0.224587, benefit=2235340.750000  
  \[Prune\] features.12 filter 28: score=0.224829, benefit=2235340.750000  
  \[Prune\] features.12 filter 153: score=0.238891, benefit=2235340.750000  
  \[Prune\] features.12 filter 167: score=0.248950, benefit=2235340.750000  
  \[Prune\] features.12 filter 133: score=0.249725, benefit=2235340.750000  
  \[Prune\] features.12 filter 4: score=0.255741, benefit=2235340.750000  
\[Global\] Round 65: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 182 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0470 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1190 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0215 (Max: 0.0150) ❌ EXCEEDED  
     Step Class Drop: 0.0640 (Max: 0.0450) ❌ EXCEEDED  
     Accuracy: 0.8890 → 0.8675 (Δ=0.0215)  
     Per-class: {0: 0.7639999985694885, 1: 0.9710000157356262}  
     Filters pruned this chunk: 2  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
     Chunk size halved to 1\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 65 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             184 → 184               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             328           1,309         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 66 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 696/696 candidates from whitelist layers.  
  \[Budget\] H\_global=496, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 696). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.193934, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.200207, benefit=2235340.750000  
  \[Prune\] features.12 filter 162: score=0.201699, benefit=2235340.750000  
  \[Prune\] features.12 filter 46: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 58: score=0.224153, benefit=2235340.750000  
  \[Prune\] features.12 filter 28: score=0.226873, benefit=2235340.750000  
  \[Prune\] features.12 filter 153: score=0.238298, benefit=2235340.750000  
  \[Prune\] features.12 filter 167: score=0.248590, benefit=2235340.750000  
  \[Prune\] features.12 filter 133: score=0.251434, benefit=2235340.750000  
  \[Prune\] features.12 filter 4: score=0.256864, benefit=2235340.750000  
\[Global\] Round 66: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 182 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0445 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1140 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0190 (Max: 0.0150) ❌ EXCEEDED  
     Step Class Drop: 0.0590 (Max: 0.0450) ❌ EXCEEDED  
     Accuracy: 0.8890 → 0.8700 (Δ=0.0190)  
     Per-class: {0: 0.7689999938011169, 1: 0.9710000157356262}  
     Filters pruned this chunk: 2  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
     Chunk size halved to 1\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 66 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             184 → 184               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             328           1,334         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 67 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 696/696 candidates from whitelist layers.  
  \[Budget\] H\_global=496, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 696). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.193919, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.200229, benefit=2235340.750000  
  \[Prune\] features.12 filter 162: score=0.203134, benefit=2235340.750000  
  \[Prune\] features.12 filter 46: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 58: score=0.224128, benefit=2235340.750000  
  \[Prune\] features.12 filter 28: score=0.227348, benefit=2235340.750000  
  \[Prune\] features.12 filter 153: score=0.238293, benefit=2235340.750000  
  \[Prune\] features.12 filter 167: score=0.248497, benefit=2235340.750000  
  \[Prune\] features.12 filter 133: score=0.252161, benefit=2235340.750000  
  \[Prune\] features.12 filter 4: score=0.256634, benefit=2235340.750000  
\[Global\] Round 67: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 182 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0435 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1120 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0180 (Max: 0.0150) ❌ EXCEEDED  
     Step Class Drop: 0.0570 (Max: 0.0450) ❌ EXCEEDED  
     Accuracy: 0.8890 → 0.8710 (Δ=0.0180)  
     Per-class: {0: 0.7710000276565552, 1: 0.9710000157356262}  
     Filters pruned this chunk: 2  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
     Chunk size halved to 1\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 67 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             184 → 184               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             328           1,359         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 68 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 696/696 candidates from whitelist layers.  
  \[Budget\] H\_global=496, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 696). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.192747, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.198490, benefit=2235340.750000  
  \[Prune\] features.12 filter 162: score=0.202384, benefit=2235340.750000  
  \[Prune\] features.12 filter 46: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 58: score=0.222618, benefit=2235340.750000  
  \[Prune\] features.12 filter 28: score=0.222840, benefit=2235340.750000  
  \[Prune\] features.12 filter 153: score=0.235941, benefit=2235340.750000  
  \[Prune\] features.12 filter 133: score=0.245569, benefit=2235340.750000  
  \[Prune\] features.12 filter 167: score=0.247146, benefit=2235340.750000  
  \[Prune\] features.12 filter 4: score=0.255743, benefit=2235340.750000  
\[Global\] Round 68: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 182 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0415 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1080 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0160 (Max: 0.0150) ❌ EXCEEDED  
     Step Class Drop: 0.0530 (Max: 0.0450) ❌ EXCEEDED  
     Accuracy: 0.8890 → 0.8730 (Δ=0.0160)  
     Per-class: {0: 0.7749999761581421, 1: 0.9710000157356262}  
     Filters pruned this chunk: 2  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
     Chunk size halved to 1\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 68 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             184 → 184               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             328           1,384         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 69 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 696/696 candidates from whitelist layers.  
  \[Budget\] H\_global=496, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 696). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.192264, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.198652, benefit=2235340.750000  
  \[Prune\] features.12 filter 162: score=0.199131, benefit=2235340.750000  
  \[Prune\] features.12 filter 46: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 58: score=0.221172, benefit=2235340.750000  
  \[Prune\] features.12 filter 28: score=0.221615, benefit=2235340.750000  
  \[Prune\] features.12 filter 153: score=0.234356, benefit=2235340.750000  
  \[Prune\] features.12 filter 133: score=0.243435, benefit=2235340.750000  
  \[Prune\] features.12 filter 167: score=0.246358, benefit=2235340.750000  
  \[Prune\] features.12 filter 4: score=0.257109, benefit=2235340.750000  
\[Global\] Round 69: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 182 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0385 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1020 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0130 (Max: 0.0150) ✓  
     Step Class Drop: 0.0470 (Max: 0.0450) ❌ EXCEEDED  
     Accuracy: 0.8890 → 0.8760 (Δ=0.0130)  
     Per-class: {0: 0.781000018119812, 1: 0.9710000157356262}  
     Filters pruned this chunk: 2  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
     Chunk size halved to 1\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 69 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             184 → 184               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             328           1,409         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 70 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 696/696 candidates from whitelist layers.  
  \[Budget\] H\_global=496, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 696). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.189832, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.197252, benefit=2235340.750000  
  \[Prune\] features.12 filter 162: score=0.197964, benefit=2235340.750000  
  \[Prune\] features.12 filter 46: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 28: score=0.217910, benefit=2235340.750000  
  \[Prune\] features.12 filter 58: score=0.218675, benefit=2235340.750000  
  \[Prune\] features.12 filter 153: score=0.231641, benefit=2235340.750000  
  \[Prune\] features.12 filter 133: score=0.238268, benefit=2235340.750000  
  \[Prune\] features.12 filter 167: score=0.243606, benefit=2235340.750000  
  \[Prune\] features.12 filter 4: score=0.256874, benefit=2235340.750000  
\[Global\] Round 70: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 182 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0380 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.1010 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0125 (Max: 0.0150) ✓  
     Step Class Drop: 0.0460 (Max: 0.0450) ❌ EXCEEDED  
     Accuracy: 0.8890 → 0.8765 (Δ=0.0125)  
     Per-class: {0: 0.7820000052452087, 1: 0.9710000157356262}  
     Filters pruned this chunk: 2  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.05GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
     Chunk size halved to 1\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 70 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             184 → 184               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             328           1,434         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 71 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 696/696 candidates from whitelist layers.  
  \[Budget\] H\_global=496, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 696). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.188983, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.198451, benefit=2235340.750000  
  \[Prune\] features.12 filter 162: score=0.199554, benefit=2235340.750000  
  \[Prune\] features.12 filter 46: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 28: score=0.217837, benefit=2235340.750000  
  \[Prune\] features.12 filter 58: score=0.220082, benefit=2235340.750000  
  \[Prune\] features.12 filter 153: score=0.230247, benefit=2235340.750000  
  \[Prune\] features.12 filter 133: score=0.233435, benefit=2235340.750000  
  \[Prune\] features.12 filter 167: score=0.242416, benefit=2235340.750000  
  \[Prune\] features.12 filter 4: score=0.260292, benefit=2235340.750000  
\[Global\] Round 71: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 182 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0365 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0980 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0365 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0980 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8780  
     Per-class: {0: 0.7850000262260437, 1: 0.9710000157356262}  
     Total rounds completed: 71  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 71 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             184 → 184               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             328           1,459         
features.8              0             0             
features.4              0             0             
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
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 696/696 candidates from whitelist layers.  
  \[Budget\] H\_global=496, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 696). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.187492, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.196941, benefit=2235340.750000  
  \[Prune\] features.12 filter 162: score=0.197681, benefit=2235340.750000  
  \[Prune\] features.12 filter 46: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 28: score=0.215638, benefit=2235340.750000  
  \[Prune\] features.12 filter 58: score=0.220454, benefit=2235340.750000  
  \[Prune\] features.12 filter 153: score=0.229590, benefit=2235340.750000  
  \[Prune\] features.12 filter 133: score=0.230351, benefit=2235340.750000  
  \[Prune\] features.12 filter 167: score=0.241512, benefit=2235340.750000  
  \[Prune\] features.12 filter 4: score=0.258796, benefit=2235340.750000  
\[Global\] Round 72: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 182 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0350 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0940 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0350 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0940 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8795  
     Per-class: {0: 0.7889999747276306, 1: 0.9700000286102295}  
     Total rounds completed: 72  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 72 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             184 → 184               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             328           1,484         
features.8              0             0             
features.4              0             0             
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
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 696/696 candidates from whitelist layers.  
  \[Budget\] H\_global=496, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 696). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.187304, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.196836, benefit=2235340.750000  
  \[Prune\] features.12 filter 162: score=0.199959, benefit=2235340.750000  
  \[Prune\] features.12 filter 46: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 28: score=0.216448, benefit=2235340.750000  
  \[Prune\] features.12 filter 58: score=0.221325, benefit=2235340.750000  
  \[Prune\] features.12 filter 153: score=0.230441, benefit=2235340.750000  
  \[Prune\] features.12 filter 133: score=0.230848, benefit=2235340.750000  
  \[Prune\] features.12 filter 167: score=0.241424, benefit=2235340.750000  
  \[Prune\] features.12 filter 4: score=0.256757, benefit=2235340.750000  
\[Global\] Round 73: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 182 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0330 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0900 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0330 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0900 (Max: 0.0900) ❌ EXCEEDED  
     Baseline: 0.9145, Current: 0.8815  
     Per-class: {0: 0.7929999828338623, 1: 0.9700000286102295}  
     Total rounds completed: 73  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 73 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             184 → 184               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             328           1,509         
features.8              0             0             
features.4              0             0             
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
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 696/696 candidates from whitelist layers.  
  \[Budget\] H\_global=496, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 696). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.186112, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.196516, benefit=2235340.750000  
  \[Prune\] features.12 filter 162: score=0.201568, benefit=2235340.750000  
  \[Prune\] features.12 filter 46: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 28: score=0.215682, benefit=2235340.750000  
  \[Prune\] features.12 filter 58: score=0.223854, benefit=2235340.750000  
  \[Prune\] features.12 filter 133: score=0.226822, benefit=2235340.750000  
  \[Prune\] features.12 filter 153: score=0.229894, benefit=2235340.750000  
  \[Prune\] features.12 filter 167: score=0.240368, benefit=2235340.750000  
  \[Prune\] features.12 filter 4: score=0.254368, benefit=2235340.750000  
\[Global\] Round 74: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 182 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0320 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0880 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0320 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0880 (Max: 0.0900) ✓  
     Baseline: 0.9145, Current: 0.8825  
     Per-class: {0: 0.7950000166893005, 1: 0.9700000286102295}  
     Total rounds completed: 74  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 74 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             184 → 184               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             328           1,534         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 74 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 75 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 696/696 candidates from whitelist layers.  
  \[Budget\] H\_global=496, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 174 (25.0% of 696). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 0: score=0.184945, benefit=2235340.750000  
  \[Prune\] features.12 filter 18: score=0.195959, benefit=2235340.750000  
  \[Prune\] features.12 filter 162: score=0.204451, benefit=2235340.750000  
  \[Prune\] features.12 filter 46: score=0.208991, benefit=2235340.750000  
  \[Prune\] features.12 filter 28: score=0.216804, benefit=2235340.750000  
  \[Prune\] features.12 filter 58: score=0.225718, benefit=2235340.750000  
  \[Prune\] features.12 filter 133: score=0.228642, benefit=2235340.750000  
  \[Prune\] features.12 filter 153: score=0.229921, benefit=2235340.750000  
  \[Prune\] features.12 filter 167: score=0.239446, benefit=2235340.750000  
  \[Prune\] features.12 filter 4: score=0.253167, benefit=2235340.750000  
\[Global\] Round 75: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 182 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0315 \>= threshold 0.0250 ❌  
       \- Per-class drop: 0.0870 \>= threshold 0.0500 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0315 (Max: 0.0300) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0870 (Max: 0.0900) ✓  
     Baseline: 0.9145, Current: 0.8830  
     Per-class: {0: 0.7960000038146973, 1: 0.9700000286102295}  
     Total rounds completed: 75  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 10.2% (4.04GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}  
\[Cache\] Building 2000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 1000, Floor: 200  
ℹ️ \[GPU\] Memory usage in Cache Building: 13.1% (5.17GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Cache\] Stratified active set created: 2000 samples (2000 unique)  
  Drawn per class: {0: 1000, 1: 1000}  
  Unique per class: {0: 1000, 1: 1000}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 75 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     0         160     
features.12             184 → 184               −0          0.00%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             0             0             
features.12             328           1,559         
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 75 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

# Post Pruning

══════════════════════════════════════════════════════════════════════  
PHASE A.5: Alignment Sweep  
══════════════════════════════════════════════════════════════════════  
\[Alignment\] Target plateaus: {'features.8': 192, 'features.4': 112, 'features.0': 56}  
\[Alignment\] features.8: 256 → 192 (gap: 64\)  
\[Alignment\] features.4: 128 → 112 (gap: 16\)  
\[Alignment\] features.0: 64 → 56 (gap: 8\)

\[Alignment\] Processing features.8...  
\[Alignment\] Round 1: 256 → 248  
\[surgery\] Resized ChannelGate mask: 248 channels at features.8  
  ✓ Guards passed (acc: 0.9055, drop: \-0.0020)  
\[Alignment\] Round 2: 248 → 240  
\[surgery\] Resized ChannelGate mask: 240 channels at features.8  
  ✓ Guards passed (acc: 0.9040, drop: 0.0015)  
\[Alignment\] Round 3: 240 → 232  
\[surgery\] Resized ChannelGate mask: 232 channels at features.8  
  ✓ Guards passed (acc: 0.9015, drop: 0.0025)

\[Alignment\] Processing features.4...  
\[Alignment\] Round 1: 128 → 120  
\[surgery\] Resized ChannelGate mask: 120 channels at features.4  
  ⚠️  Step guard violated  
      Acc drop: 0.0110 (max: 0.0150)  
      Class guard: Class 0: 4.98% rel drop (4.40 pts) \> 4.50% max (N=1000)  
      Layer: features.4, Target: 120 channels  
  🔄 Restoring model structure from snapshot...  
\[Rollback\] Restoring model structure from snapshot...  
  🔄 Loading weights from snapshot...  
  🔄 Synchronizing channel tracker...  
  🔄 Synchronizing ChannelGate masks...  
  🔄 Invalidating caches for rolled-back layer and dependents...  
  ✓ Successfully rolled back to snapshot  
\[Alignment\] Guards violated for features.4, stopping alignment

\[Alignment\] Processing features.0...  
\[Alignment\] Round 1: 64 → 56  
\[surgery\] Resized ChannelGate mask: 56 channels at features.0  
  ⚠️  Step guard violated  
      Acc drop: 0.0820 (max: 0.0150)  
      Class guard: Class 0: 25.23% rel drop (22.30 pts) \> 4.50% max (N=1000)  
      Layer: features.0, Target: 56 channels  
  🔄 Restoring model structure from snapshot...  
\[Rollback\] Restoring model structure from snapshot...  
  🔄 Loading weights from snapshot...  
  🔄 Synchronizing channel tracker...  
  🔄 Synchronizing ChannelGate masks...  
  🔄 Invalidating caches for rolled-back layer and dependents...  
  ✓ Successfully rolled back to snapshot  
\[Alignment\] Guards violated for features.0, stopping alignment

\[Alignment\] Sweep complete. Results:  
  ⚠ features.8: 256 → 232 (target: 192, pruned: 24\)  
  ⚠ features.4: 128 → 128 (target: 112, pruned: 0\)  
  ⚠ features.0: 64 → 64 (target: 56, pruned: 0\)

══════════════════════════════════════════════════════════════════════  
PHASE B: Linear1 Dimension Alignment (Pruning Disabled)  
══════════════════════════════════════════════════════════════════════  
\[Linear1\] Dimensions already aligned: 25088 features  
          (Conv output: 512 channels × 49 spatial)  
\[Linear1\] Independent input pruning DISABLED (would break dimension constraints)  
          To reduce Linear1 size, increase pruning of features.16 in Phase A

══════════════════════════════════════════════════════════════════════  
PHASE C: Final Compile & Evaluation  
══════════════════════════════════════════════════════════════════════  
\[Phase C\] Using in-memory committed model (already validated)  
\[Phase C\] Skipping reload \- model topology matches snapshot  
\[hb\] after BN recal | \+2829.1s elapsed  
✅ recompiled FINAL eval graph (no ChannelGate x5) \+ warm-up complete

\[Eval Top1\]: 100%|██████████| 2000/2000 \[00:16\<00:00, 121.64it/s\]

\[hb\] after post eval | \+92.3s elapsed

══════════════════════════════════════════════════════════════════════  
PRUNING COMPLETE — SUMMARY (Global/Hybrid)  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Δ           %         
────────────────────────────────────────────────────────────────────  
features.16             512 → 512               −0          0.00%     
features.12             512 → 184               −328        64.06%    
features.8              256 → 232               −24         9.38%     
features.4              128 → 128               −0          0.00%     
features.0              64 → 64                 −0          0.00%     
──────────────────────────────────────────────────────────────────────  
Total channels (all pruned layers) 1,472 → 1,120  (−352)  
──────────────────────────────────────────────────────────────────────  
Round-by-round deltas (removed / layer):  
  R1: features.12=30  
  R2: features.12=31  
  R3: features.12=30  
  R4: features.12=30  
  R5: features.12=32  
  R6: features.12=32  
  R7: features.12=4  
  R8: features.12=16  
  R9: features.12=22  
  R10: features.12=6  
  R11: features.12=2  
  R12: —  
  R13: —  
  R14: —  
  R15: features.12=5  
  R16: —  
  R17: features.12=3  
  R18: —  
  R19: —  
  R20: —  
  R21: —  
  R22: features.12=2  
  R23: features.12=4  
  R24: features.12=4  
  R25: features.12=18  
  R26: features.12=6  
  R27: features.12=21  
  R28: features.12=6  
  R29: features.12=4  
  R30: —  
  R31: —  
  R32: features.12=2  
  R33: features.12=6  
  R34: —  
  R35: —  
  R36: —  
  R37: —  
  R38: —  
  R39: features.12=2  
  R40: —  
  R41: —  
  R42: —  
  R43: —  
  R44: —  
  R45: —  
  R46: —  
  R47: —  
  R48: features.12=2  
  R49: —  
  R50: features.12=4  
  R51: —  
  R52: features.12=2  
  R53: —  
  R54: —  
  R55: —  
  R56: —  
  R57: —  
  R58: —  
  R59: —  
  R60: —  
  R61: features.12=2  
  R62: —  
  R63: —  
  R64: —  
  R65: —  
  R66: —  
  R67: —  
  R68: —  
  R69: —  
  R70: —  
  R71: —  
  R72: —  
  R73: —  
  R74: —  
  R75: —  
──────────────────────────────────────────────────────────────────────  
Model-wide totals (params, FLOPs\*)  
Metric              Before → After                  Δ                 
────────────────────────────────────────────────────────────────────  
Params total        29,606,914 → 27,271,330         \-2,335,584        
Conv params (Σ)     3,913,728 → 1,578,144           \-2,335,584        
Linear1 params      25,691,136 → 25,691,136         0                 
Conv FLOPs\* (Σ)     3,323,658,240.0 → 2,317,077,504.0  \-1,006,580,736.0  
Linear1 FLOPs\*      25,690,112.0 → 25,690,112.0     0.0             

\======================================================================  
DETAILED TIMING BREAKDOWN  
\======================================================================

📊 PHASE-LEVEL SUMMARY  
\----------------------------------------------------------------------  
  Baseline \+ Cache              :    38.80s  (  1.3%)  
  Phase A (Pruning)             :  2804.61s  ( 94.9%)  
  Phase A.5 (Alignment)         :    14.15s  (  0.5%)  
  Phase B (Linear1)             :     0.00s  (  0.0%)  
  Phase C (Strip+Compile)       :    75.82s  (  2.6%)  
  Phase C (BN+Eval)             :    16.74s  (  0.6%)  
  Total Measured                :  2950.12s  ( 99.8%)  
  Unmeasured Residual           :     5.54s  (  0.2%)  
  TOTAL RUNTIME                 :  2955.66s  (100.0%)

📊 PER-ROUND BREAKDOWN  
\----------------------------------------------------------------------  
Round         Total      Score     Select    Surgery     Recomp  
\----------------------------------------------------------------------  
R1           170.5s     144.1s       0.0s      26.4s       0.0s  
R2            89.4s      63.5s       0.0s      25.9s       0.0s  
R3            88.6s      63.3s       0.0s      25.3s       0.0s  
R4            86.5s      63.1s       0.0s      23.4s       0.0s  
R5            89.6s      63.5s       0.0s      26.1s       0.0s  
R6            89.0s      63.2s       0.0s      25.8s       0.0s  
R7            68.7s      62.9s       0.0s       5.7s       0.0s  
R8            77.3s      63.0s       0.0s      14.3s       0.0s  
R9            83.3s      63.0s       0.0s      20.3s       0.0s  
R10           69.1s      62.9s       0.0s       6.2s       0.0s  
R11           66.2s      63.0s       0.0s       3.2s       0.0s  
R12           64.9s      63.2s       0.0s       1.7s       0.0s  
R13           13.0s      11.3s       0.0s       1.7s       0.0s  
R14           12.2s      10.6s       0.0s       1.7s       0.0s  
R15           18.1s      11.8s       0.0s       6.3s       0.0s  
R16           64.6s      62.9s       0.0s       1.6s       0.0s  
R17           16.4s      11.7s       0.0s       4.7s       0.0s  
R18           64.7s      63.0s       0.0s       1.6s       0.0s  
R19           13.3s      11.6s       0.0s       1.6s       0.0s  
R20           12.9s      11.2s       0.0s       1.6s       0.0s  
R21           12.9s      11.3s       0.0s       1.7s       0.0s  
R22           14.5s      11.2s       0.0s       3.2s       0.0s  
R23           67.9s      63.1s       0.0s       4.8s       0.0s  
R24           68.0s      63.4s       0.0s       4.7s       0.0s  
R25           80.1s      63.5s       0.0s      16.6s       0.0s  
R26           69.0s      63.0s       0.0s       6.0s       0.0s  
R27           80.8s      62.8s       0.0s      18.0s       0.0s  
R28           68.9s      62.9s       0.0s       6.0s       0.0s  
R29           67.6s      63.1s       0.0s       4.5s       0.0s  
R30           64.6s      63.0s       0.0s       1.6s       0.0s  
R31           12.8s      11.2s       0.0s       1.6s       0.0s  
R32           14.5s      11.4s       0.0s       3.1s       0.0s  
R33           69.0s      63.1s       0.0s       5.9s       0.0s  
R34           64.5s      62.9s       0.0s       1.6s       0.0s  
R35           13.3s      11.6s       0.0s       1.6s       0.0s  
R36           12.8s      11.2s       0.0s       1.6s       0.0s  
R37           13.4s      11.5s       0.3s       1.6s       0.0s  
R38           12.0s      10.4s       0.0s       1.6s       0.0s  
R39           14.1s      11.1s       0.0s       3.0s       0.0s  
R40           64.5s      62.9s       0.0s       1.6s       0.0s  
R41           12.8s      11.2s       0.0s       1.6s       0.0s  
R42           12.1s      10.5s       0.0s       1.6s       0.0s  
R43           12.1s      10.5s       0.0s       1.6s       0.0s  
R44           13.2s      11.6s       0.0s       1.6s       0.0s  
R45           12.1s      10.5s       0.0s       1.6s       0.0s  
R46           12.2s      10.6s       0.0s       1.6s       0.0s  
R47           13.2s      11.6s       0.0s       1.6s       0.0s  
R48           13.5s      10.5s       0.0s       3.0s       0.0s  
R49           64.4s      62.8s       0.0s       1.6s       0.0s  
R50           16.1s      11.6s       0.0s       4.5s       0.0s  
R51           64.4s      62.8s       0.0s       1.6s       0.0s  
R52           14.1s      11.0s       0.0s       3.1s       0.0s  
R53           64.6s      63.0s       0.0s       1.6s       0.0s  
R54           12.8s      11.2s       0.0s       1.6s       0.0s  
R55           13.2s      11.6s       0.0s       1.6s       0.0s  
R56           12.1s      10.5s       0.0s       1.6s       0.0s  
R57           13.2s      11.6s       0.0s       1.6s       0.0s  
R58           12.1s      10.5s       0.0s       1.6s       0.0s  
R59           13.3s      11.7s       0.0s       1.6s       0.0s  
R60           13.0s      11.3s       0.0s       1.6s       0.0s  
R61           14.4s      11.3s       0.0s       3.1s       0.0s  
R62           64.7s      63.1s       0.0s       1.6s       0.0s  
R63           13.3s      11.7s       0.0s       1.6s       0.0s  
R64           13.2s      11.6s       0.0s       1.6s       0.0s  
R65           12.2s      10.6s       0.0s       1.6s       0.0s  
R66           13.4s      11.8s       0.0s       1.6s       0.0s  
R67           13.1s      11.5s       0.0s       1.6s       0.0s  
R68           13.0s      11.4s       0.0s       1.6s       0.0s  
R69           12.9s      11.3s       0.0s       1.6s       0.0s  
R70           13.2s      11.6s       0.0s       1.6s       0.0s  
R71           12.1s      10.5s       0.0s       1.6s       0.0s  
R72           12.6s      11.0s       0.0s       1.6s       0.0s  
R73           12.9s      11.3s       0.0s       1.6s       0.0s  
R74           13.2s      11.6s       0.0s       1.6s       0.0s  
R75           12.1s      10.5s       0.0s       1.6s       0.0s

📊 PHASE C BREAKDOWN  
\----------------------------------------------------------------------  
  Strip ChannelGates :     0.00s  
  torch.compile()    :    75.82s  
  BN Recalibration   :     0.30s  
  Final Evaluation   :    16.45s  
  Phase C Total      :    92.56s

📊 ALIGNMENT SWEEP  
\----------------------------------------------------------------------  
  Total Alignment Time:    14.15s  
\======================================================================

TIMING (Raw)  
  alignment\_total\_s: 14.15  
  baseline\_eval\_s: 33.65  
  bn\_recalibrate\_s: 0.30  
  eval\_cache\_s: 5.15  
  global\_score\_s\_R1: 144.06  
  global\_score\_s\_R10: 62.94  
  global\_score\_s\_R11: 62.98  
  global\_score\_s\_R12: 63.20  
  global\_score\_s\_R13: 11.31  
  global\_score\_s\_R14: 10.57  
  global\_score\_s\_R15: 11.81  
  global\_score\_s\_R16: 62.93  
  global\_score\_s\_R17: 11.73  
  global\_score\_s\_R18: 63.02  
  global\_score\_s\_R19: 11.61  
  global\_score\_s\_R2: 63.49  
  global\_score\_s\_R20: 11.25  
  global\_score\_s\_R21: 11.28  
  global\_score\_s\_R22: 11.20  
  global\_score\_s\_R23: 63.12  
  global\_score\_s\_R24: 63.36  
  global\_score\_s\_R25: 63.53  
  global\_score\_s\_R26: 62.95  
  global\_score\_s\_R27: 62.79  
  global\_score\_s\_R28: 62.93  
  global\_score\_s\_R29: 63.15  
  global\_score\_s\_R3: 63.28  
  global\_score\_s\_R30: 63.03  
  global\_score\_s\_R31: 11.19  
  global\_score\_s\_R32: 11.39  
  global\_score\_s\_R33: 63.09  
  global\_score\_s\_R34: 62.87  
  global\_score\_s\_R35: 11.64  
  global\_score\_s\_R36: 11.21  
  global\_score\_s\_R37: 11.53  
  global\_score\_s\_R38: 10.43  
  global\_score\_s\_R39: 11.07  
  global\_score\_s\_R4: 63.08  
  global\_score\_s\_R40: 62.92  
  global\_score\_s\_R41: 11.21  
  global\_score\_s\_R42: 10.47  
  global\_score\_s\_R43: 10.54  
  global\_score\_s\_R44: 11.61  
  global\_score\_s\_R45: 10.49  
  global\_score\_s\_R46: 10.60  
  global\_score\_s\_R47: 11.58  
  global\_score\_s\_R48: 10.47  
  global\_score\_s\_R49: 62.83  
  global\_score\_s\_R5: 63.46  
  global\_score\_s\_R50: 11.57  
  global\_score\_s\_R51: 62.78  
  global\_score\_s\_R52: 11.02  
  global\_score\_s\_R53: 63.02  
  global\_score\_s\_R54: 11.19  
  global\_score\_s\_R55: 11.63  
  global\_score\_s\_R56: 10.45  
  global\_score\_s\_R57: 11.56  
  global\_score\_s\_R58: 10.52  
  global\_score\_s\_R59: 11.69  
  global\_score\_s\_R6: 63.19  
  global\_score\_s\_R60: 11.35  
  global\_score\_s\_R61: 11.27  
  global\_score\_s\_R62: 63.05  
  global\_score\_s\_R63: 11.71  
  global\_score\_s\_R64: 11.64  
  global\_score\_s\_R65: 10.55  
  global\_score\_s\_R66: 11.78  
  global\_score\_s\_R67: 11.47  
  global\_score\_s\_R68: 11.39  
  global\_score\_s\_R69: 11.31  
  global\_score\_s\_R7: 62.91  
  global\_score\_s\_R70: 11.64  
  global\_score\_s\_R71: 10.46  
  global\_score\_s\_R72: 11.02  
  global\_score\_s\_R73: 11.31  
  global\_score\_s\_R74: 11.60  
  global\_score\_s\_R75: 10.49  
  global\_score\_s\_R8: 63.01  
  global\_score\_s\_R9: 63.02  
  phaseA\_total\_s: 2804.61  
  phaseB\_total\_s: 0.00  
  phaseC\_compile\_s: 75.82  
  phaseC\_strip\_gates\_s: 0.00  
  post\_eval\_s: 16.45  
  recompile\_s\_R1: 0.00  
  recompile\_s\_R10: 0.00  
  recompile\_s\_R11: 0.00  
  recompile\_s\_R15: 0.00  
  recompile\_s\_R17: 0.00  
  recompile\_s\_R2: 0.00  
  recompile\_s\_R22: 0.00  
  recompile\_s\_R23: 0.00  
  recompile\_s\_R24: 0.00  
  recompile\_s\_R25: 0.00  
  recompile\_s\_R26: 0.00  
  recompile\_s\_R27: 0.00  
  recompile\_s\_R28: 0.00  
  recompile\_s\_R29: 0.00  
  recompile\_s\_R3: 0.00  
  recompile\_s\_R32: 0.00  
  recompile\_s\_R33: 0.00  
  recompile\_s\_R39: 0.00  
  recompile\_s\_R4: 0.00  
  recompile\_s\_R48: 0.00  
  recompile\_s\_R5: 0.00  
  recompile\_s\_R50: 0.00  
  recompile\_s\_R52: 0.00  
  recompile\_s\_R6: 0.00  
  recompile\_s\_R61: 0.00  
  recompile\_s\_R7: 0.00  
  recompile\_s\_R8: 0.00  
  recompile\_s\_R9: 0.00  
  round\_total\_s\_R1: 170.50  
  round\_total\_s\_R10: 69.14  
  round\_total\_s\_R11: 66.18  
  round\_total\_s\_R12: 64.85  
  round\_total\_s\_R13: 12.97  
  round\_total\_s\_R14: 12.24  
  round\_total\_s\_R15: 18.07  
  round\_total\_s\_R16: 64.59  
  round\_total\_s\_R17: 16.39  
  round\_total\_s\_R18: 64.68  
  round\_total\_s\_R19: 13.27  
  round\_total\_s\_R2: 89.38  
  round\_total\_s\_R20: 12.90  
  round\_total\_s\_R21: 12.94  
  round\_total\_s\_R22: 14.46  
  round\_total\_s\_R23: 67.88  
  round\_total\_s\_R24: 68.05  
  round\_total\_s\_R25: 80.12  
  round\_total\_s\_R26: 69.00  
  round\_total\_s\_R27: 80.82  
  round\_total\_s\_R28: 68.94  
  round\_total\_s\_R29: 67.62  
  round\_total\_s\_R3: 88.55  
  round\_total\_s\_R30: 64.64  
  round\_total\_s\_R31: 12.81  
  round\_total\_s\_R32: 14.48  
  round\_total\_s\_R33: 69.03  
  round\_total\_s\_R34: 64.48  
  round\_total\_s\_R35: 13.25  
  round\_total\_s\_R36: 12.83  
  round\_total\_s\_R37: 13.43  
  round\_total\_s\_R38: 12.05  
  round\_total\_s\_R39: 14.10  
  round\_total\_s\_R4: 86.50  
  round\_total\_s\_R40: 64.53  
  round\_total\_s\_R41: 12.83  
  round\_total\_s\_R42: 12.08  
  round\_total\_s\_R43: 12.15  
  round\_total\_s\_R44: 13.23  
  round\_total\_s\_R45: 12.10  
  round\_total\_s\_R46: 12.21  
  round\_total\_s\_R47: 13.21  
  round\_total\_s\_R48: 13.53  
  round\_total\_s\_R49: 64.44  
  round\_total\_s\_R5: 89.61  
  round\_total\_s\_R50: 16.05  
  round\_total\_s\_R51: 64.39  
  round\_total\_s\_R52: 14.08  
  round\_total\_s\_R53: 64.63  
  round\_total\_s\_R54: 12.79  
  round\_total\_s\_R55: 13.24  
  round\_total\_s\_R56: 12.06  
  round\_total\_s\_R57: 13.18  
  round\_total\_s\_R58: 12.13  
  round\_total\_s\_R59: 13.30  
  round\_total\_s\_R6: 89.04  
  round\_total\_s\_R60: 12.96  
  round\_total\_s\_R61: 14.36  
  round\_total\_s\_R62: 64.66  
  round\_total\_s\_R63: 13.32  
  round\_total\_s\_R64: 13.24  
  round\_total\_s\_R65: 12.17  
  round\_total\_s\_R66: 13.38  
  round\_total\_s\_R67: 13.07  
  round\_total\_s\_R68: 13.00  
  round\_total\_s\_R69: 12.92  
  round\_total\_s\_R7: 68.67  
  round\_total\_s\_R70: 13.25  
  round\_total\_s\_R71: 12.06  
  round\_total\_s\_R72: 12.63  
  round\_total\_s\_R73: 12.92  
  round\_total\_s\_R74: 13.21  
  round\_total\_s\_R75: 12.10  
  round\_total\_s\_R8: 77.31  
  round\_total\_s\_R9: 83.32  
  selection\_s\_R1: 0.01  
  selection\_s\_R10: 0.01  
  selection\_s\_R11: 0.01  
  selection\_s\_R12: 0.01  
  selection\_s\_R13: 0.01  
  selection\_s\_R14: 0.01  
  selection\_s\_R15: 0.01  
  selection\_s\_R16: 0.01  
  selection\_s\_R17: 0.01  
  selection\_s\_R18: 0.01  
  selection\_s\_R19: 0.01  
  selection\_s\_R2: 0.01  
  selection\_s\_R20: 0.01  
  selection\_s\_R21: 0.01  
  selection\_s\_R22: 0.01  
  selection\_s\_R23: 0.01  
  selection\_s\_R24: 0.01  
  selection\_s\_R25: 0.01  
  selection\_s\_R26: 0.01  
  selection\_s\_R27: 0.01  
  selection\_s\_R28: 0.01  
  selection\_s\_R29: 0.01  
  selection\_s\_R3: 0.01  
  selection\_s\_R30: 0.01  
  selection\_s\_R31: 0.01  
  selection\_s\_R32: 0.01  
  selection\_s\_R33: 0.01  
  selection\_s\_R34: 0.01  
  selection\_s\_R35: 0.01  
  selection\_s\_R36: 0.01  
  selection\_s\_R37: 0.29  
  selection\_s\_R38: 0.01  
  selection\_s\_R39: 0.01  
  selection\_s\_R4: 0.01  
  selection\_s\_R40: 0.01  
  selection\_s\_R41: 0.01  
  selection\_s\_R42: 0.01  
  selection\_s\_R43: 0.01  
  selection\_s\_R44: 0.01  
  selection\_s\_R45: 0.01  
  selection\_s\_R46: 0.01  
  selection\_s\_R47: 0.01  
  selection\_s\_R48: 0.01  
  selection\_s\_R49: 0.01  
  selection\_s\_R5: 0.01  
  selection\_s\_R50: 0.01  
  selection\_s\_R51: 0.01  
  selection\_s\_R52: 0.01  
  selection\_s\_R53: 0.01  
  selection\_s\_R54: 0.01  
  selection\_s\_R55: 0.01  
  selection\_s\_R56: 0.01  
  selection\_s\_R57: 0.01  
  selection\_s\_R58: 0.01  
  selection\_s\_R59: 0.01  
  selection\_s\_R6: 0.01  
  selection\_s\_R60: 0.01  
  selection\_s\_R61: 0.01  
  selection\_s\_R62: 0.01  
  selection\_s\_R63: 0.01  
  selection\_s\_R64: 0.01  
  selection\_s\_R65: 0.01  
  selection\_s\_R66: 0.01  
  selection\_s\_R67: 0.01  
  selection\_s\_R68: 0.01  
  selection\_s\_R69: 0.01  
  selection\_s\_R7: 0.01  
  selection\_s\_R70: 0.01  
  selection\_s\_R71: 0.01  
  selection\_s\_R72: 0.01  
  selection\_s\_R73: 0.01  
  selection\_s\_R74: 0.01  
  selection\_s\_R75: 0.01  
  selection\_s\_R8: 0.01  
  selection\_s\_R9: 0.01  
  surgery\_guard\_s\_R1: 26.43  
  surgery\_guard\_s\_R10: 6.18  
  surgery\_guard\_s\_R11: 3.19  
  surgery\_guard\_s\_R12: 1.65  
  surgery\_guard\_s\_R13: 1.66  
  surgery\_guard\_s\_R14: 1.66  
  surgery\_guard\_s\_R15: 6.25  
  surgery\_guard\_s\_R16: 1.65  
  surgery\_guard\_s\_R17: 4.65  
  surgery\_guard\_s\_R18: 1.65  
  surgery\_guard\_s\_R19: 1.65  
  surgery\_guard\_s\_R2: 25.88  
  surgery\_guard\_s\_R20: 1.65  
  surgery\_guard\_s\_R21: 1.65  
  surgery\_guard\_s\_R22: 3.25  
  surgery\_guard\_s\_R23: 4.75  
  surgery\_guard\_s\_R24: 4.68  
  surgery\_guard\_s\_R25: 16.58  
  surgery\_guard\_s\_R26: 6.04  
  surgery\_guard\_s\_R27: 18.02  
  surgery\_guard\_s\_R28: 6.00  
  surgery\_guard\_s\_R29: 4.47  
  surgery\_guard\_s\_R3: 25.26  
  surgery\_guard\_s\_R30: 1.61  
  surgery\_guard\_s\_R31: 1.62  
  surgery\_guard\_s\_R32: 3.09  
  surgery\_guard\_s\_R33: 5.94  
  surgery\_guard\_s\_R34: 1.60  
  surgery\_guard\_s\_R35: 1.61  
  surgery\_guard\_s\_R36: 1.62  
  surgery\_guard\_s\_R37: 1.61  
  surgery\_guard\_s\_R38: 1.61  
  surgery\_guard\_s\_R39: 3.02  
  surgery\_guard\_s\_R4: 23.41  
  surgery\_guard\_s\_R40: 1.61  
  surgery\_guard\_s\_R41: 1.61  
  surgery\_guard\_s\_R42: 1.61  
  surgery\_guard\_s\_R43: 1.60  
  surgery\_guard\_s\_R44: 1.61  
  surgery\_guard\_s\_R45: 1.60  
  surgery\_guard\_s\_R46: 1.60  
  surgery\_guard\_s\_R47: 1.62  
  surgery\_guard\_s\_R48: 3.04  
  surgery\_guard\_s\_R49: 1.60  
  surgery\_guard\_s\_R5: 26.14  
  surgery\_guard\_s\_R50: 4.47  
  surgery\_guard\_s\_R51: 1.60  
  surgery\_guard\_s\_R52: 3.05  
  surgery\_guard\_s\_R53: 1.61  
  surgery\_guard\_s\_R54: 1.60  
  surgery\_guard\_s\_R55: 1.60  
  surgery\_guard\_s\_R56: 1.60  
  surgery\_guard\_s\_R57: 1.61  
  surgery\_guard\_s\_R58: 1.60  
  surgery\_guard\_s\_R59: 1.60  
  surgery\_guard\_s\_R6: 25.84  
  surgery\_guard\_s\_R60: 1.61  
  surgery\_guard\_s\_R61: 3.08  
  surgery\_guard\_s\_R62: 1.60  
  surgery\_guard\_s\_R63: 1.60  
  surgery\_guard\_s\_R64: 1.60  
  surgery\_guard\_s\_R65: 1.60  
  surgery\_guard\_s\_R66: 1.60  
  surgery\_guard\_s\_R67: 1.60  
  surgery\_guard\_s\_R68: 1.60  
  surgery\_guard\_s\_R69: 1.60  
  surgery\_guard\_s\_R7: 5.75  
  surgery\_guard\_s\_R70: 1.60  
  surgery\_guard\_s\_R71: 1.60  
  surgery\_guard\_s\_R72: 1.60  
  surgery\_guard\_s\_R73: 1.60  
  surgery\_guard\_s\_R74: 1.61  
  surgery\_guard\_s\_R75: 1.60  
  surgery\_guard\_s\_R8: 14.30  
  surgery\_guard\_s\_R9: 20.29  
  total\_s: 2955.66

PERF SUMMARY  
Latency per sample             16.825 ms → 8.223 ms (2.05×)  
Optimization overhead (s)      2905.57  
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
  Baseline:      91.45%  
  Post-Pruning:  90.15%  
  Drop:          1.30% (1.4% relative)  
  Status:        ✅ PASS

📊 PER-CLASS ACCURACY  
\--------------------------------------------------------------------------------  
  Class Baseline Post-Pruning Abs Drop Rel Drop Status  
Class 0   88.30%       88.40%   \-0.10%    \-0.1%      ✅  
Class 1   94.60%       91.90%    2.70%     2.9%      ✅

📈 SUMMARY STATISTICS  
\--------------------------------------------------------------------------------  
  Max per-class drop:  2.70%  
  Avg per-class drop:  1.30%  
  Classes affected:    1/2

🗜️ MODEL COMPRESSION  
\--------------------------------------------------------------------------------  
  Parameters:      29,606,914 → 27,271,330  
  Reduction:       7.9%  
  Latency:         16.825ms → 8.223ms  
  Speedup:         2.05×

![][image1]  
\================================================================================  
✅ Comparison complete\!  
\================================================================================

[image1]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAnAAAADcCAYAAADwUpwfAAAtUElEQVR4Xu2dCbRVZf3+U1FABBQcUFEiIk1NTQNFSXRlRs7ociyHTM3AoURdPzNDy6lU1ByWw1LRJExMUDTNATEjB3BARQZjUFT6WQo5hQa8///39fduz3nuuZx7Xs7ZL8/Zz2etzzpn733uAN97n/c5+wz3C04IIYQQQlDxBdwhhBBCCCFWbVTghBBCCCHIUIETQgghhCBDBU5U5Qtf+OzH5Jhjjik/IDyPP/64VwixahIyTKwct956q5s3bx7uFonQT3UTsdZaa7lzzjnH/fznP/fX60W1AreqhWPfvn3dzTff7HbffXc3evRoPFx3li1b5hVC1AcrCr/85S/dTTfd5Hr37o2HV8jgwYPdpZde6s4991y32mqr+X31yqgvfvGLuCsZy5cvd1//+td91u24445u8uTJeJO6s3TpUv91xapBfX6qxSrBX/7yl+z6E0884S9Lg+v666/3lzNmzHDrrbee/6U3LCwnTZrkNthgA7/9la98xXXr1i27p1WtwA0dOtRdeOGF2fbTTz/t1l57bXfllVf6bft666+/vvvZz37mt3v16uUvR4wY8X8f4dywYcPcVltt5a8PGDDAdejQwY0dOzY73q9fP7fuuuu6P//5z6579+7Z/m9/+9vZdWPLLbcs2w5suOGGbtttt822LeBtYbCPt0DadNNN3bvvvuuP2fdnX+erX/1qdvvhw4e7Tp06uRdffNFv2xm3MWPG+AWi9AzcRhtt5D/X4sWL/bYtQvb5lixZ4rftuv1bal2UhCgSlklTpkzx10P+/O53v/O58MYbb/jtQYMGualTp7qOHTtmH7dgwYIWmWCEz7H33nv7O7f2e2nMnj07+501Hn74Yde1a1efgcjHH3/sFi5cWHan8E9/+pPr3Llztg+zz75HI2SnZaplz+qrr+4++eQTt8MOO/jbB+yO4DbbbOPz0ijNrL322iu7blhGI3PmzPHZvtNOO2X7/vCHP7hNNtnEHXzwwT6HLMdCHtn/i/1b7fsI/PjHPy7Lf5uF7bP8LT0DZzlcWmh79uzpP1coeJbpW2+9dZbrov6owDUJoTCU8v7777sjjjjC32syLDSMr33ta/4y/KLZL+XAgQM/+6ASQuitqMCdfPLJ/vOE29jXCgUtfH4LuNLtSgUufG+lWJAZdiyc4bLPYUERCPewA5XuaYcw/fTTT90666zjr4eyevbZZ7vtttvOXw9nLe37++Mf/+j+/e9/+3u4Rvj67du395dW2L70pS9l180XXnjBbwes7B1//PH+evi+wr/9nXfe8aVQCNESy6RHH33UFzIraPPnz8/uJLZr185fWjkKd0oDP/3pT1v8HhqYCz/60Y8q7sftUvbdd19/Gb6+ZW4oSpZLlbKvUoHr0qWLvx5y2TjuuOP8JX59K6yBDz/8sORIy9uW7vvggw+ychVy1NaC7373u/56+D7D7V9//XU3ZMgQfz0QjtkswvcaCty4ceNKb+rGjx+fXQ+ZHPJ02rRp7uqrr86Oi/rR8idAUFKpwFkBsXtaJ5xwgt/efvvt3TPPPON/MYPPP/+8/6UsPXtnBSkcN8JlpQJnx1577TV32GGH+ZJz5513ukceeSQ7bvdI7WGQUioVuBBghoVi6dfHcjd9+nR32223uZkzZ7YI8EqhtsUWW2TXw/FLLrnEX1rxsu+59Fj4/kr3jRw50q2xxhrZtn3c7bffnl03DVtsrrnmGn/dFgkrjYbdezVKP7c9xCuEaIll0rXXXpv9XtkZoNLcMkI5MuzMmJ1Br1bgDjzwwLLPcfrpp5f9zu66667+7JedtUJC1oU7u5Yhth3A7DMqFbhw9s+wO9P2ecMZ+XAmMPDAAw/4R1Meeuihsv1Gpaw76qijsuvheMg3+z+1PC49Vvo5wnV76Ln0/8g+LhAKnBVUK6K33HKL3/+d73wnu034uJNOOinbd+yxx2bXRf1o+RMgaCk9VV163U6H77zzzmXbpdgvZXi4ohT8JccCZw9plBY/KylW4vBeKJ6BC58vnA0z7HS7YYH60Ucf+evhoQU8A2fYveBKAWZh9d///jfbnjBhQnYGzvaHr2kPYxi2QISHasPns+8/nIGz0muEshVuU/pxocDZ7Q0783nGGWf4M3Annnhi2ceVFrjSBUgI8TmYSX//+9/dkUce6a/j2S2kNBcuu+yybN99993nnypihN/rkBX2O1uKFaf7778/2/7Vr36VPXRr2FM17Pe9f//+ftu+p0rZF87YhzuhVn5C9hx00EFZroWPq5RppWWqFCuQ4esY4c65YWfrwhm4kFOl/6eY7fZvs3JrhLIVjlUqcO+9957ftjvTVn4rnYELmW7g2iHqQ8ufCkHLSy+95DbeeGPXo0cP9/LLL2f77V5h6UON9jwJu024t4dhafdA7R4Vhgr+EoaHEgKhcP31r3/1z7MIp81feeUVX+7snp1hzzOx0+v4HLiAvQjBArL0uD2Uac/tCPdw77rrrqwcIQcccID/3vbbb79sn/2bwkPHRrUCZ8+BK30+nT3caffUw6JRqcDNnTvXP+Sxxx57ZB93/vnnu80226zsOXCB1hYgIYoOZpJhd6osV0JWtPb7Yw/32fPY7HctnI0Lv9t2R9aeD2a/34ad+S/9nbXssGyyhxtLwQIVtq0U2pkoez6sgdl3xx13+M9XegYuZI+VL/seLdtCLtj3brkTnuJh/OY3v3EXXXRRtl2KPS/Oss4eATEs2y1rQ7E0qhU4y9vwVBHjBz/4QVn+Vypw9siNldPwsLJh/6/2uUKpVIFrPCpwgpJ99tmn7N5nPSktWUIIkZLSO571Boup4ELTE3RY6Pzwhz/E3XVDBU4IsSpgWRdevd8IVOC4WanpheGHMyH2RHo7lfzqq6/67QcffNC99dZb2e2FEIIJy7bwkJc9ZGTZFh6GwldACyFEntSlwJW+geChhx5a9p5g1113XXbdntNkHyOllI20Xli2vf322/76IYccUpZtpc9TUrZJKRutva1OKSuVdPYJDXviZODUU0/17wxt2Ct87rnnnuxYwF69E16xJ4QQ9STkUj2wbAtPhN9tt92ybDPsbWUQ5ZoQolFgvkQnnYWaBWUIt3vvvde/guc///mP37aXNNsrUiqhAieEaBQrW+DsTVAt10K22av67BXe4b267BV79mpDfKWioVwTQjQKzJeVS7pIVOCEEI1iZQvcyqBcE6Jx2Nus2EmioohgviRJOhU4IUSjUIETovkIL44sEv/617/K/uQa5kuSpFOBE0I0ChU4IZqPIhY4PBOH+ZIk6VTghBCNQgVOiOZjVStwV1xxBe6qOypwQohCoQInRPNRWuB+8vjwmq3E4MGD3cKFC/1f9qkVFbgmxl7JtsUWW/i/TWrYH0O2v4nX2uJif+czHLO/NRfe9+Wmm27y++zv682aNctf33vvvbOPE0KU09rvWB40e64JkYpGFDh7KyBbW8M6Hdhxxx3Lto3wt7dXX311f1la4ELmTJ8+3V+G2z755JMVX4zQVlTgEmEDveaaa9zs2bPd6NGj/RvwhTf7RC655BL/BsilBa4U+8Pthv2g2ZMaL7/88rLjQojPqfQ7lhfNnmtCpKIRBc7e+sywFwqcc8457oILLvBrdteuXf3+kSNH+hMvximnnOJee+01r1GpwC1atKjFbT/55JPsdrWiApeIbbbZxrf7Ll26uL322svva63AWft//PHHywrctttu67fPOussv2/ttdd2M2fOdGuuuaY7/fTT3WabbVb6KYQQ/0el37G8aPZcEzxggWG3EQUuPIQ6dOhQvwbbnwK96qqrfIH7+OOP3fz5812fPn38bTt27OjfG3LYsGF+e0UFLtx2/Pjx2W1iUIFLjP3nW+EyWitwdmatQ4cO/tjhhx+e7R8+fHjZ7W3bPp/tszcWFc3F7rvv7kt/586d/V8xGTRokC/sdsr+qKOOKrutBUzpz4aFz0477eR99tln3cMPP+x+8YtfuCOPPNIfx4cImplKv2N5UZRcE6s+WGDYXdVexJAHKnCJuO222/xZs/BYui3GtrCYt956a9kZN6N0e+rUqf5jd9lll+z4r3/9a7d48WJ/3f5cWY8ePbJjojnAs7bh58FO71cqJfjzE87ahr8/vMkmm/h7l1b2jj322OyeZLNT6f8qL5o91wQPWIDYVYFrmS9Jkq4IBU6IWMJZWysiy5Ytc2+99VbFUlJp38EHH+zP2pVuL1++3HXr1s3dd999JbdsXir9v+SFck2sKmABYlcFrmW+JEk6FTghWmLPrbCzcKGADBw4MHsI1R4KtTO34Vg4o2tn1Z5++ml3zDHHZGfgRo0alX3OCy+80F/afntibRFQgRNCBa4ZUIETQhQKFTghmq/ATZr6ipv97tKmsS00TYHbd9yBklwh8kAFTojmLnB7jfmwZrFAmZYV9ijHqf8zosUxvF2lfWu1b99ifzWfee1//WVbUIGTq4xC5IEKnBAqcCgWKfNb393/s8vB+3nvfeI51+tLX/b7dt19T3fD78e7Ge984jNl8qtvln3sMT869bPvZd8hrv+uu7njTxnuHnp6uhs/aarfH0qfXf5p8ktuh/4D/PaW22znhhx+tDvppJPchAkT3I033ujnZU+FsafGlL49iQqcXGXMm97XfSDJjUEFTggVOBTLm2mv+l9zrbXcgYcd5dq1a+f3ffVr2/tL277vL8+XlbHLrr/drd2pk79uZ+7Mmf/81Be48DkrFbjSy1DgAnvssUfZ+8WpwMlV0rzBMiD5jEEFTggVOLS0uAXDGbjSgtWhY8ds34mnnVV2rNRwBs4sLXA33nlf2cfgJRY4O+s2Y8YMf93+coMKnFwlzRssA5LPGFTghFCBQ7GAmaUFbsqcf/ry9vCzM/z25r37uAMO/b6/ftrZ57nVVlut7GNbK3Bf77ezP4uHxW1FBc5o3769+/3vf++uv/767JgKnFxlzBssA5LPGFTg0rPf2I+aSkawALHb7K9CtT+/deCB5eukCpxcZcwbLAOSzxjYChwuVM0gFiB2GcGZsNvsBa4SKnBylTFvsAxIPmNQgUsvFiB2GcGZsPv4lOIVuI8++kgFTq4a5g2WAclnDCpw6cUCxC4jOBN2j7xnsXvs2Vf8mbhm0P6yRDXnz59fNlPMlyRJpwJXTPMGy4DkMwYVuPRiAWKXEZwJuzgTdmPAfEmSdCpwxTRvsAxIPmNQgUsvLlbsMoIzYRdnwm4MmC9Jkk4FrpjmDZYByWcMKnDpxcWKXUZwJuziTNiNAfMlSdKpwBXTvMEyIPmMQQUuvbhYscsIzoRdnAm7MWC+JEk6FbhimjdYBiSfMajApRcXK3YZwZmwizNhNwbMlyRJpwJXTPMGy4DkMwYVuPTiYsUuIzgTdnEm7MaA+ZIk6VTgimneYBmQfMagApdeXKzYZQRnwi7OhN0YMF+SJJ0KXDHNGywDks8YVODSi4sVu4zgTNjFmbAbA+ZLkqRTgSumeYNlQPIZgwpcenGxYpcRnAm7OBN2Y8B8SZJ0KnDFNG+wDEg+Y1CBSy8uVuwygjNhF2fCbgyYL3VLuvvvv9+NHTvWXXXVVX57/Pjxbv/99y/7O14BFbhimjdYBiSfMdS7wHXv3t3NmzfPrbPOOn67a9eubtq0aa53795wy5YB2xZwoWoGcbFilxGcCbs4E3ZjwHypW9LNmjXLvfjii+6OO+5wc+bMyfafeuqp2fUlS5b4b2DBggVu0aJFbtmyZW12v3FDJLk400bb57p/S3Jxpm2x3gWuV69e/nLDDTf02fbCCy/47d122y27TWm24fdTzZ9OHN507j/2g6YSZ8YgzoRdnAm7OK+22LACN2bMGHf77be7UaNGucmTJ2f7Dz300Oy6ClyxxZk2WiwDkk+caVusd4Hr2bOne+mll1y3bt18tr399tt+/yGHHJLdRgWuXFys2MWZMYgzYRdnwi7Oqy02rMAF+vbt65YvX+6v2xezYofoIdRimjf4cJzkM4Z6F7jrrrvOX1500UU+2y677DK/3b59+9KbeWrNNQMfKmoG8eEidhnBmbCLM2E3BsyX+iZdG1GBK6Z5g2VA8hlDvQtcLdSaawYuVM0gLlbsMoIzYRdnwm4MmC9Jkk4FrpjmDZYByWcMKnDpxcWKXUZwJuziTNiNAfMlSdKpwBXTvMEyIPmMQQUuvbhYscsIzoRdnAm7MWC+JEk6FbhimjdYBiSfMajApRcXK3YZwZmwizNhNwbMlyRJpwJXTPMGy4DkMwYVuPTiYsUuIzgTdnEm7MaA+ZIk6VTgimneYBmQfMagApdeXKzYZQRnwi7OhN0YMF+SJJ0KXDHNGywDks8YVODSi4sVu4zgTNjFmbAbA+ZLkqRTgSumeYNlQPIZgwpcenGxYpcRnAm7OBN2Y8B8SZJ0KnDFNG+wDEg+Y1CBSy8uVuwygjNhF2fCbgyYL0mSTgWumOYNlgHJZwwqcOnFxYpdRnAm7OJM2I0B8yVJ0qnAFdO8wTIg+YxBBS69uFixywjOhF2cCbsxYL4kSToVuGKaN1gGJJ8xqMClFxcrdhnBmbCLM2E3BsyXJEmnAldM8wbLgOQzBhW49OJixS4jOBN2cSbsxoD5kiTpVOCKad5gGZB8xqACl15crNhlBGfCLs6E3RgwX5IknQpcMc0bLAOSzxhU4NKLixW7jOBM2MWZsBsD5kuSpFOBK6Z5g2VA8hmDClx6cbFilxGcCbs4E3ZjwHxJknQqcMU0b7AMSD5jUIFLLy5W7DKCM2EXZ8JuDJgvSZJOBa6Y5g2WAclnDCpw6cXFil1GcCbs4kzYjQHzJUnSqcAV07zBMiD5jEEFLr24WLHLCM6EXZwJuzFgviRJOhW4Ypo3WAYknzGowKUXFyt2GcGZsIszYTcGzJckSacCV0zzBsuA5DMGFbj04mLFLiM4E3ZxJuzGgPmSJOlU4Ipp3mAZkHzGoAKXXlys2GUEZ8IuzoTdGDBfkiSdClwxzRssA5LPGFTg0ouLFbuM4EzYxZmwGwPmS5KkU4ErpnmDZUDyGYMKXHpxsWKXEZwJuzgTdmPAfEmSdCpwxTRvsAxIPmNQgUsvLlbsMoIzYRdnwm4MmC9Jkk4FrpjmDZYByWcMKnDpxcWKXUZwJuziTNiNAfMlSdKpwBXTvMEyIPmMQQUuvbhYscsIzoRdnAm7MWC+JEk6FbhimjdYBiSfMajApRcXK3YZwZmwizNhNwbMlyRJpwJXTPMGy4DkMwYVuPTiYsUuIzgTdnEm7MaA+ZIk6VTgimneYBmQfMagApdeXKzYZQRnwi7OhN0YMF+SJJ0KXDHNGywDks8YVODSi4sVu4zgTNjFmbAbA+ZLkqRTgSumeYNlQPIZgwpcenGxYpcRnAm7OBN2Y8B8qZh0EydOdMcdd5w75ZRT3BtvvIGHK/K9733PdejQwU2ZMsVv9+jRw33rW9+CW32GClwxzRssA5LPGFZU4JYtW+bOP/98d/jhh7c52958803XrVs3t8022/jtc88912fd7Nmz4ZYtA7Yt4ELVDOJixS4jOBN2cSbsxoD50iLpDjnkEPfpp59m2/Pnz3c33nhjyS2qs3z5cn+5ePFiN2bMGDiqAldU8wbLgOQzhtYKXM+ePd0DDzyQbVu29erV6/MbtMLAgQOz65Ztl156qb/evn37bH+g1lwzcKFqBnGxYpcRnAm7OBN2Y8B8qZx0EZx99tnuhhtucKNGjXKTJ0/O9h966KHZ9REjRvhwNe3e68KFC9vs0HEnS3Jxpo1235vnSnJxpm2xtQIXixW1559/3p91s2x7++23/X67sxsozTb8fqr5q4cvbDqH3j2/qcSZMYgzYRdnwi7Oqy1WLXD33HOPv+zTp4+/nDFjRunhqgwYMCA7A2dfTGfgZDBv8GyO5DOGthS4pUuXtjnbwhm4n/zkJz7bLrvsMr+tM3Cti2cb2GUEZ8IuzoTdGDBfKiZd37593aJFi9wOO+zghg4diocrYs8P2XLLLbPtjTbaSM+Bk2XmDZYByWcMKypwd955p/vtb3/rTj/99DZn24QJE3xZC08lsefA2fasWbPgli0Dti3gQtUM4mLFLiM4E3ZxJuzGgPnSatI98cQT7owzzsDddUEFrpjmDZYByWcMKypwgfCChHpTa64ZuFA1g7hYscsIzoRdnAm7MWC+tEi6QYMGuQcffNDtt99+fvub3/wm3GLlUYErpnmDZUDyGcOKCtxhhx3mHwo1GpVttYILVTOIixW7jOBM2MWZsBsD5kuLpLNXZm211VburbfewkN1QwWumOYNlgHJZwwrKnAHH3ywO/LII3F33ag11wxcqJpBXKzYZQRnwi7OhN0YMF9aT7oSPvzwQ9y1UqjAFdO8wTIg+YyhtQJX7xyrRK25ZuBC1QziYsUuIzgTdnEm7MaA+dIi6Q466CDXv39/d8EFF7hzzjnHvyGvvWKrnqjAFdO8wTIg+YyhtQI3c+ZM/+IDe/GCvZLUsu3aa6/Fm60UteaagQtVM4iLFbuM4EzYxZmwGwPmS+WkazAqcMU0b7AMSD5jaK3A5UGtuWbgQtUM4mLFLiM4E3ZxJuzGgPmSJOlU4Ipp3mAZkHzGoAKXXlys2GUEZ8IuzoTdGDBfkiSdClwxzRssA5LPGFTg0ouLFbuM4EzYxZmwGwPmS8Wku+KKK9waa6xR8a8o1AMVuGKaN1gGJJ8xVCtw2223ndtzzz1xd12oNdcMXKiaQVys2GUEZ8IuzoTdGDBfVph09kft7Um/N998Mx5aKVTgimneYBmQfMZQrcAFLNuszIU//VcPas01AxeqZhAXK3YZwZmwizNhNwbMl4pJ99xzz7nu3bu74cOH++2XX34ZbrFyqMAV07zBMiD5jKFagTv55JPdBhtskG3bH6mvF7XmmoELVTOIixW7jOBM2MWZsBsD5kvFpHv22Wez608//XTJkfqgAldM8wbLgOQzhmoFLmRao7KtVnChagZxsWKXEZwJuzgTdmPAfKmYdJ06dcquz507t+RIfVCBK6Z5g2VA8hlDtQI3Z84cf9mobKsVXKiaQVys2GUEZ8IuzoTdGDBfKibd4Ycf7hYvXuyv299GrTcqcMU0b7AMSD5jqFbgQqY1KttqBReqZhAXK3YZwZmwizNhNwbMl1aT7oYbbvDPgbMXMtQbFbhimjdYBiSfMVQrcPYnteyvMTQq22oFF6pmEBcrdhnBmbCLM2E3BsyXVpNu+vTp7t577/XWGxW4Ypo3WAYknzFUK3DGgw8+2LBsqxVcqJpBXKzYZQRnwi7OhN0YMF8qJp29AtWwvx342GOPwdGVRwWumOYNlgHJZwzVCty0adNcly5dGpZttYILVTOIixW7jOBM2MWZsBsD5kvFpBs4cKC/HDx4sDv66KPh6MqjAldM8wbLgOQzhmoFbty4ce6II45oWLbVCi5UzSAuVuwygjNhF2fCbgyYLytOuv9PPd/kMqACV0zzBsuA5DOGagUu0KhsqxVcqJpBXKzYZQRnwi7OhN0YMF8qJl3v3r1xV11RgSumeYNlQPIZQ7UC9+KLL+KuulFrrhm4UDWDuFixywjOhF2cCbsxYL5UTLrzzjuvzHqjAldM8wbLgOQzhmoFrtHZViu4UDWDuFixywjOhF2cCbsxYL6sOOkahApcMc0bLAOSzxiqFbhGUmuuGbhQNYO4WLHLCM6EXZwJuzFgvlRMuvHjx3vHjh3rNt10Uzy80qjAFdO8wTIg+YyhWoEL+daobKsVXKiaQVys2GUEZ8IuzoTdGDBfVpx07vM/O1NPVOCKad5gGZB8xlCtwAUalW21ggtVM4iLFbuM4EzYxZmwGwPmS8Wku/XWW92oUaPc7bff7t577z08vNKowBXTvMEyIPmMoVqBs2wzG5VttYILVTOIixW7jOBM2MWZsBsD5kvFpLvllluy63fddVfJkfqgAldM8wbLgOQzhmoFLmRao7KtVnChagZxsWKXEZwJuzgTdmPAfKmYdO3bt8+uz5s37/MDdUIFrpjmDZYByWcM1QpcyLRGZVut4ELVDOJixS4jOBN2cSbsxoD5UjHpzjrrLDdx4kS3dOlS16tXLzy80qjAFdO8wTIg+YyhWoGzTGtkttUKLlTNIC5W7DKCM2EXZ8JuDJgvrSbd7Nmz3YQJE3B3XVCBK6Z5g2VA8hlDtQJnNOLhU6PWXDNwoWoGcbFilxGcCbs4E3ZjwHypmHTrr79+dv2ll14qOVIfVOCKad5gGZB8xlCtwIVMa1S21QouVM0gLlbsMoIzYRdnwm4MmC8Vk65fv37Z9REjRnx+oE6owBXTvMEyIPmMoVqBO//88/1lo7KtVnChagZxsWKXEZwJuzgTdmPAfGk16XbZZRfXvXt3N2nSJDzUKhdffLE77bTT/PVu3bq5gw46CG7xGSpwxTRvsAxIPmOoVuDuv/9+t/baa9eUbUb4vEOHDnWdOnVy//jHP+AWLQO2LeBC1QziYsUuIzgTdnEm7MaA+bLCpHv//ffLzsatiA8++MA98sgjvsAtXrzY75sxY4Z76qmn4JYqcEU1b7AMSD5jqFbgAm3NNqNv375u0KBBPtvsL9QYlb5Orblm4ELVDOJixS4jOBN2cSbsxoD50iKB9t13X3fEEUf4V2m1a9cOD7fKtGnT/KUVuNGjR2f77RWtAXvIwkLPtBdJLFy4sM0OHXeyJBdn2mj3vXmuJBdn2hYrFatAly5d/Bm4Wthwww39pRW40mzDp5qEbMPvp5q/evjCpnPo3fObSpwZgzgTdnEm7OK82mLVAmdnzDp37uyuvvrqmgrcyy+/7P3+97+fnYGbOXOmzsDJzLzBszmSzxhWVOCOP/54179/f/fPf/4TD7VKyLZvfOMbPtvuvvtuv7/S16k11ww809AM4tkGdhnBmbCLM2E3BsyXlglUwplnnuk6dOiAu1dIeA7ceuut54YMGQJHP0MFrpjmDZYByWcMlYoVYncua802OwNn2HPg7Dl0do8YqTXXDFyomkFcrNhlBGfCLs6E3RgwX6onXQNQgSumeYNlQPIZQ1sKXKOoNdcMXKiaQVys2GUEZ8IuzoTdGDBfkiSdClwxzRssA5LPGFTg0ouLFbuM4EzYxZmwGwPmS5KkU4ErpnmDZUDyGYMKXHpxsWKXEZwJuzgTdmPAfEmSdCpwxTRvsAxIPmNQgUsvLlbsMoIzYRdnwm4MmC9Jkk4FrpjmDZYByWcMKnDpxcWKXUZwJuziTNiNAfMlSdKpwBXTvMEyIPmMQQUuvbhYscsIzoRdnAm7MWC+JEk6FbhimjdYBiSfMajApRcXK3YZwZmwizNhNwbMlyRJpwJXTPMGy4DkMwYVuPTiYsUuIzgTdnEm7MaA+ZIk6VTgimneYBmQfMagApdeXKzYZQRnwi7OhN0YMF+SJJ0KXDHNGywDks8YVODSi4sVu4zgTNjFmbAbA+ZLkqRTgSumeYNlQPIZgwpcenGxYpcRnAm7OBN2Y8B8SZJ0KnDFNG+wDEg+Y1CBSy8uVuwygjNhF2fCbgyYL0mSTgWumOYNlgHJZwwqcOnFxYpdRnAm7OJM2I0B8yVJ0qnAFdO8wTIg+YxBBS69uFixywjOhF2cCbsxYL4kSToVuGKaN1gGJJ8xqMClFxcrdhnBmbCLM2E3BsyXJEmnAldM8wbLgOQzBhW49OJixS4jOBN2cSbsxoD5kiTpVOCKad5gGZB8xqACl15crNhlBGfCLs6E3RgwX5IknQpcMc0bLAOSzxhU4NKLixW7jOBM2MWZsBsD5kuSpFOBK6Z5g2VA8hmDClx6cbFilxGcCbs4E3ZjwHxJknQqcMU0b7AMSD5jUIFLLy5W7DKCM2EXZ8JuDJgvSZJOBa6Y5g2WAclnDCpw6cXFil1GcCbs4kzYjQHzJUnSqcAV07zBMiD5jEEFLr24WLHLCM6EXZwJuzFgviRJOhW4Ypo3WAYknzGowKUXFyt2GcGZsIszYTcGzJckSacCV0zzBsuA5DMGFbj04mLFLiM4E3ZxJuzGgPmSJOlU4Ipp3mAZkHzGoAKXXlys2GUEZ8IuzoTdGDBfkiSdClwxzRssA5LPGFTg0ouLFbuM4EzYxZmwGwPmS5KkU4ErpnmDZUDyGYMKXHpxsWKXEZwJuzgTdmPAfEmSdCpwxTRvsAxIPmNQgUsvLlbsMoIzYRdnwm4MmC9Jkk4FrpjmDZYByWcMKnDpxcWKXUZwJuziTNiNAfMlSdKpwBXTvMEyIPmMQQUuvbhYscsIzoRdnAm7MWC+JEk6FbhimjdYBiSfMajApRcXK3YZwZmwizNhNwbMlyRJpwJXTPMGy4DkMwYVuPTiYsUuIzgTdnEm7MaA+VLXpHvnnXfcE0884RYvXuy3Z8yY4Z566im4lQpcUc0bLAOSzxgaVeDs81q2jR07NttGas01AxeqZhAXK3YZwZmwizNhNwbMl5YJtBLss88+/nL06NHZvrPOOiu7vmTJEv8NLFiwwC1atMgtW7asze43bogkF2faaPtc929JLs60LVYqViuLfd5dd921LNv69euXXS/NNvx+qvnTicObzv3HftBU4swYxJmwizNhF+fVFhtW4IYNG+bmzp3rrz/22GPZ/pEjR2bXVeCKLc600WIZkHziTNtiIwpcz549/aVlm2WXsfnmm2fHVeDKxcWKXZwZgzgTdnEm7OK82mLDCtykSZPcwoUL3ccff+y3J06c6AYMGAC3+gw9hFpM8wYfjpN8xlDvAte1a1efbaZhxW3q1KkV863WXDPwoaJmEB8uYpcRnAm7OBN2Y8B8qW/StREVuGKaN1gGJJ8x1LvA1UKtuWbgQtUM4mLFLiM4E3ZxJuzGgPmSJOlU4Ipp3mAZkHzGoAKXXlys2GUEZ8IuzoTdGDBfkiSdClwxzRssA5LPGFTg0ouLFbuM4EzYxZmwGwPmS5KkU4ErpnmDZUDyGYMKXHpxsWKXEZwJuzgTdmPAfEmSdCpwxTRvsAxIPmNQgUsvLlbsMoIzYRdnwm4MmC9Jkk4FrpjmDZYByWcMKnDpxcWKXUZwJuziTNiNAfMlSdKpwBXTvMEyIPmMQQUuvbhYscsIzoRdnAm7MWC+JEk6FbhimjdYBiSfMajApRcXK3YZwZmwizNhNwbMlyRJpwJXTPMGy4DkMwYVuPTiYsUuIzgTdnEm7MaA+ZIk6VTgimneYBmQfMagApdeXKzYZQRnwi7OhN0YMF+SJJ0KXDHNGywDks8YVODSi4sVu4zgTNjFmbAbA+ZLkqRTgSumeYNlQPIZgwpcenGxYpcRnAm7OBN2Y8B8SZJ0KnDFNG+wDEg+Y1CBSy8uVuwygjNhF2fCbgyYL0mSTgWumOYNlgHJZwwqcOnFxYpdRnAm7OJM2I0B8yVJ0qnAFdO8wTIg+YxBBS69uFixywjOhF2cCbsxYL4kSToVuGKaN1gGJJ8xqMClFxcrdhnBmbCLM2E3BsyXJEmnAldM8wbLgOQzBhW49OJixS4jOBN2cSbsxoD5kiTpVOCKad5gGZB8xqACl15crNhlBGfCLs6E3RgwX5IknQpcMc0bLAOSzxhU4NKLixW7jOBM2MWZsBsD5kuSpFOBK6Z5g2VA8hmDClx6cbFilxGcCbs4E3ZjwHxJknQqcMU0b7AMSD5jUIFLLy5W7DKCM2EXZ8JuDJgvSZJOBa6Y5g2WAclnDCpw6cXFil1GcCbs4kzYjQHzJUnSqcAV07zBMiD5jEEFLr24WLHLCM6EXZwJuzFgviRJOhW4Ypo3WAYknzGowKUXFyt2GcGZsIszYTcGzJckSacCV0zzBsuA5DMGFbj04mLFLiM4E3ZxJuzGgPmSJOlU4Ipp3mAZkHzGoAKXXlys2GUEZ8IuzoTdGDBfkiSdClwxzRssA5LPGFTg0ouLFbuM4EzYxZmwGwPmS5KkU4ErpnmDZUDyGYMKXHpxsWKXEZwJuzgTdmPAfEmSdCpwxTRvsAxIPmNQgUsvLlbsMoIzYRdnwm4MmC9Jkk4FrpjmDZYByWcMKnDpxcWKXUZwJuziTNiNAfMlSdKpwBXTvMEyIPmMQQUuvbhYscsIzoRdnAm7MWC+JEk6FbhimjdYBiSfMajApRcXK3YZwZmwizNhNwbMl4Yl3VprreWmT5/u1l13XTykAldQ8wbLgOQzhkYXuDvvvNPdcsst7oQTTsBDNeeagQtVM4iLFbuM4EzYxZmwGwPmS8OSbty4cf7y6KOPhiMqcEU1b7AMSD5jaHSBW2ONNXBXRq25ZuBC1QziYsUuIzgTdnEm7MaA+dKwpPvb3/7mL88888xs34gRI3y4SillI20klT6/sk1K2WgXLFhQljstk6hOnHzyyf5y0003hSOiEjFnJUWx0c9MGvr37+8vly1bBkeEoZ9LUW/0M1WZhhU4URtLlizxCtFW9DMjVkX0cynqjX6mKqMCJ4QQQghBhgrcKsgVV1zhH+8Wol5st912uEsIIQQxagkNYvDgwW7hwoVun332wUNVsQInmhf72Zg/f75bbbXV8FAZlUq8vXXFnDlzyo598sknJbcQIn/mzZvn7r77bvfKK6+4LbbYwp100klu6tSpbpdddsGbCtFmNtlkEzdr1ix3+eWX++2LL764Yi4WFf1PNAh7q4FOnTq5jTfeuGz/jjvu6Dp37ly2L7D66qv7y9IzcHh54okn+ssnn3zSXwo+DjjgALd8+XLXvn37bK4dO3b0l+edd152u0pBddppp7mlS5f6Y4MGDcr2488JXoYzcPaxxmGHHeZmzJjhpkyZ4l577TXdaRArBf6s2vuAGv369SvbL0RbeeaZZ9w999yDu1v8rBUZ/U80CFukDVsw7S1VLrjgAjd79mzXtWtXv3/kyJFZyNkCGjRWVOBOOeWUstsKPvbcc0/3+uuv++vt2rXzl9tvv72/fOONN9yQIUP89TDz999/P5v3scce6958801/PabABexjx48fn72SUgVOrAx4Njn83G2++eZl+4VoK++++6676KKLcLcKXAn6n2gQ4SHUoUOHunvvvdeNGTPGXXXVVb7ADRs2zD+E1qdPH39b27ZyZ5fGigqcnal54YUX/OIrOAnlPly3s6lf/vKX/fZDDz3knnvuOX/dFsV33nknu61hZ+ACpQVu5513dpMmTWrx87KiAmfssMMObo899nBXXnll2XEhasEe1reHUF999VW35ZZbZg+hDhgwAG8qRJvp0aOHXxtt7TRs7bNMs3InVOCEKDz25pCPPvoo7hZCCLEKowInRIHZeuut3YEH5v9nzoQQQqwcKnBCCCGEEGSowAkhhBBCkKECJ4QQQuSEXkUp6oV+koQQQogGgW9yrAIn6oV+koQQQogGgYUNtyu9uXvpG3oL0RoqcEIIIUSDqPQmx9Xe3N3e0HvNNdcs/TAhWqACJ4QQQjQIfJNjK3DV3tzd3tB7p512gs8kRDkqcEIIIYQQZKjACSGEEEKQoQInhBBCCEGGCpwQQgghBBkqcEIIIYQQZKjACSGEEEKQ8f8AJ+G3GO0/1dsAAAAASUVORK5CYII=>