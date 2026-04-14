# Round Logs

**Streaming output truncated to the last 5000 lines.**  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 284 channels at features.30  
  \> Chunk 2/16: PASSED. Acc: 0.9645 (Δ: \-0.0025)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 282 channels at features.30  
  \> Chunk 3/16: PASSED. Acc: 0.9627 (Δ: \-0.0018)  
  \> Chunk 4/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 280 channels at features.30  
  \> Chunk 4/16: PASSED. Acc: 0.9630 (Δ: \+0.0002)  
  \> Chunk 5/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 282 channels at features.27  
  \> Chunk 5/16: PASSED. Acc: 0.9633 (Δ: \+0.0003)  
  \> Chunk 6/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 291 channels at features.24  
  \> Chunk 6/16: PASSED. Acc: 0.9637 (Δ: \+0.0005)  
  \> Chunk 7/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 289 channels at features.24  
  \> Chunk 7/16: PASSED. Acc: 0.9645 (Δ: \+0.0008)  
  \> Chunk 8/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 288 channels at features.24  
  \> Chunk 8/16: PASSED. Acc: 0.9637 (Δ: \-0.0008)  
  \> Chunk 9/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 286 channels at features.24  
  \> Chunk 9/16: PASSED. Acc: 0.9633 (Δ: \-0.0005)  
  \> Chunk 10/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 284 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0178 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0310 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 10/16: PASSED. Acc: 0.9615 (Δ: \-0.0018)  
  \> Chunk 11/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 282 channels at features.24  
  \> Chunk 11/16: PASSED. Acc: 0.9625 (Δ: \+0.0010)  
  \> Chunk 12/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 280 channels at features.24  
  \> Chunk 12/16: PASSED. Acc: 0.9615 (Δ: \-0.0010)  
  \> Chunk 13/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 278 channels at features.24  
  \> Chunk 13/16: PASSED. Acc: 0.9630 (Δ: \+0.0015)  
  \> Chunk 14/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 276 channels at features.24  
  \> Chunk 14/16: PASSED. Acc: 0.9625 (Δ: \-0.0005)  
  \> Chunk 15/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 274 channels at features.24  
  \> Chunk 15/16: PASSED. Acc: 0.9625 (Δ: \+0.0000)  
  \> Chunk 16/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 406 channels at features.40  
\[surgery\] Terminal: kept=406/408 channels; lin1: 408×7×7=19992 → 406×7×7=19894  
  \> Chunk 16/16: PASSED. Acc: 0.9627 (Δ: \+0.0002)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 27 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             408 → 406               −2          0.49%     2         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             288 → 280               −8          2.78%     8         128     
features.27             284 → 282               −2          0.70%     2         128     
features.24             293 → 274               −19         6.48%     19        128     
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
features.40             106           106           
features.37             4             4             
features.34             0             0             
features.30             232           232           
features.27             230           244           
features.24             238           248           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Plateau\] Deferred commit: recompiling once for all plateaus hit this round...  
  \[Plateau\] Recompilation complete. Saved 15 redundant recompiles.  
  \[Recompile\] Deferred recompilation after round 27...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 28 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 14.0% (11.13GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2262/2262 candidates from whitelist layers.  
  \[Budget\] H\_global=1638, pct=5.0%, pace=82, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 565 (25.0% of 2262). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 70: score=0.167341, benefit=2267092.750000  
  \[Prune\] features.27 filter 57: score=0.175632, benefit=2267092.750000  
  \[Prune\] features.27 filter 69: score=0.191555, benefit=2267092.750000  
  \[Prune\] features.27 filter 81: score=0.194246, benefit=2267092.750000  
  \[Prune\] features.27 filter 62: score=0.200235, benefit=2267092.750000  
  \[Prune\] features.27 filter 120: score=0.214514, benefit=2267092.750000  
  \[Prune\] features.27 filter 24: score=0.217738, benefit=2267092.750000  
  \[Prune\] features.27 filter 276: score=0.224426, benefit=2267092.750000  
  \[Prune\] features.27 filter 242: score=0.225094, benefit=2267092.750000  
  \[Prune\] features.27 filter 91: score=0.227400, benefit=2267092.750000  
\[Global\] Round 28: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 280 channels at features.27  
  \> Chunk 1/16: PASSED. Acc: 0.9627 (Δ: \+0.0000)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 278 channels at features.27  
  \> Chunk 2/16: PASSED. Acc: 0.9645 (Δ: \+0.0018)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 276 channels at features.27  
  \> Chunk 3/16: PASSED. Acc: 0.9640 (Δ: \-0.0005)  
  \> Chunk 4/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 275 channels at features.27  
  \> Chunk 4/16: PASSED. Acc: 0.9643 (Δ: \+0.0003)  
  \> Chunk 5/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 273 channels at features.27  
  \> Chunk 5/16: PASSED. Acc: 0.9627 (Δ: \-0.0015)  
  \> Chunk 6/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 272 channels at features.24  
  \> Chunk 6/16: PASSED. Acc: 0.9635 (Δ: \+0.0008)  
  \> Chunk 7/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 270 channels at features.24  
  \> Chunk 7/16: PASSED. Acc: 0.9653 (Δ: \+0.0018)  
  \> Chunk 8/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 268 channels at features.24  
  \> Chunk 8/16: PASSED. Acc: 0.9625 (Δ: \-0.0028)  
  \> Chunk 9/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 266 channels at features.24  
  \> Chunk 9/16: PASSED. Acc: 0.9627 (Δ: \+0.0002)  
  \> Chunk 10/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 264 channels at features.24  
  \> Chunk 10/16: PASSED. Acc: 0.9643 (Δ: \+0.0015)  
  \> Chunk 11/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 262 channels at features.24  
  \> Chunk 11/16: PASSED. Acc: 0.9627 (Δ: \-0.0015)  
  \> Chunk 12/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 260 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0178 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0297 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 12/16: PASSED. Acc: 0.9615 (Δ: \-0.0012)  
  \> Chunk 13/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 258 channels at features.24  
  \> Chunk 13/16: PASSED. Acc: 0.9597 (Δ: \-0.0018)  
  \> Chunk 14/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 256 channels at features.24  
  \> Chunk 14/16: PASSED. Acc: 0.9613 (Δ: \+0.0015)  
  \> Chunk 15/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 405 channels at features.40  
\[surgery\] Terminal: kept=405/406 channels; lin1: 406×7×7=19894 → 405×7×7=19845  
\[surgery\] Resized ChannelGate mask: 255 channels at features.24  
  \> Chunk 15/16: PASSED. Acc: 0.9633 (Δ: \+0.0020)  
  \> Chunk 16/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 403 channels at features.40  
\[surgery\] Terminal: kept=403/405 channels; lin1: 405×7×7=19845 → 403×7×7=19747  
  \> Chunk 16/16: PASSED. Acc: 0.9630 (Δ: \-0.0003)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 28 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             406 → 403               −3          0.74%     3         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             280 → 280               −0          0.00%     0         128     
features.27             282 → 273               −9          3.19%     9         128     
features.24             274 → 255               −19         6.93%     19        128     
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
features.40             109           109           
features.37             4             4             
features.34             0             0             
features.30             232           232           
features.27             239           253           
features.24             257           267           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Plateau\] Deferred commit: recompiling once for all plateaus hit this round...  
  \[Plateau\] Recompilation complete. Saved 15 redundant recompiles.  
  \[Recompile\] Deferred recompilation after round 28...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 29 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 14.0% (11.12GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2231/2231 candidates from whitelist layers.  
  \[Budget\] H\_global=1607, pct=5.0%, pace=81, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 557 (25.0% of 2231). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.30 filter 205: score=0.202216, benefit=2324246.500000  
  \[Prune\] features.30 filter 96: score=0.202345, benefit=2324246.500000  
  \[Prune\] features.30 filter 81: score=0.211628, benefit=2324246.500000  
  \[Prune\] features.27 filter 94: score=0.144649, benefit=2126325.500000  
  \[Prune\] features.27 filter 230: score=0.151815, benefit=2126325.500000  
  \[Prune\] features.27 filter 76: score=0.157883, benefit=2126325.500000  
  \[Prune\] features.27 filter 39: score=0.158344, benefit=2126325.500000  
  \[Prune\] features.27 filter 264: score=0.163062, benefit=2126325.500000  
  \[Prune\] features.27 filter 65: score=0.167005, benefit=2126325.500000  
  \[Prune\] features.27 filter 239: score=0.167399, benefit=2126325.500000  
\[Global\] Round 29: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 278 channels at features.30  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0173 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0279 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9620 (Δ: \-0.0010)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 277 channels at features.30  
\[surgery\] Resized ChannelGate mask: 272 channels at features.27  
  \> Chunk 2/16: PASSED. Acc: 0.9613 (Δ: \-0.0007)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 270 channels at features.27  
  \> Chunk 3/16: PASSED. Acc: 0.9620 (Δ: \+0.0007)  
  \> Chunk 4/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 268 channels at features.27  
  \> Chunk 4/16: PASSED. Acc: 0.9615 (Δ: \-0.0005)  
  \> Chunk 5/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 266 channels at features.27  
  \> Chunk 5/16: PASSED. Acc: 0.9613 (Δ: \-0.0002)  
  \> Chunk 6/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 264 channels at features.27  
  \> Chunk 6/16: PASSED. Acc: 0.9613 (Δ: \+0.0000)  
  \> Chunk 7/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 262 channels at features.27  
  \> Chunk 7/16: PASSED. Acc: 0.9595 (Δ: \-0.0018)  
  \> Chunk 8/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 260 channels at features.27  
  \> Chunk 8/16: PASSED. Acc: 0.9600 (Δ: \+0.0005)  
  \> Chunk 9/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 258 channels at features.27  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0233 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0247 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9560  
     Per-class: {0: 0.9603739976882935, 1: 0.9503991007804871}  
     Total rounds completed: 29  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.11GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 29 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     0         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             280 → 277               −3          1.07%     3         128     
features.27             273 → 260               −13         4.76%     13        128     
features.24             255 → 255               −0          0.00%     0         128     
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
features.40             109           109           
features.37             4             4             
features.34             0             0             
features.30             235           235           
features.27             252           266           
features.24             257           267           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.36GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2215/2215 candidates from whitelist layers.  
  \[Budget\] H\_global=1591, pct=5.0%, pace=80, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 553 (25.0% of 2215). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.30 filter 183: score=0.158797, benefit=2225180.250000  
  \[Prune\] features.30 filter 195: score=0.160283, benefit=2225180.250000  
  \[Prune\] features.30 filter 263: score=0.175101, benefit=2225180.250000  
  \[Prune\] features.30 filter 37: score=0.176370, benefit=2225180.250000  
  \[Prune\] features.30 filter 87: score=0.195338, benefit=2225180.250000  
  \[Prune\] features.30 filter 182: score=0.202239, benefit=2225180.250000  
  \[Prune\] features.30 filter 220: score=0.212660, benefit=2225180.250000  
  \[Prune\] features.30 filter 228: score=0.215691, benefit=2225180.250000  
  \[Prune\] features.27 filter 221: score=0.169931, benefit=2126325.500000  
  \[Prune\] features.27 filter 63: score=0.176694, benefit=2126325.500000  
\[Global\] Round 30: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 275 channels at features.30  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0198 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0285 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9595 (Δ: \-0.0005)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 273 channels at features.30  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0201 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0228 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9593  
     Per-class: {0: 0.9674977660179138, 1: 0.9486886858940125}  
     Total rounds completed: 30  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.11GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 30 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     0         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             277 → 275               −2          0.72%     2         128     
features.27             260 → 260               −0          0.00%     23        128     
features.24             255 → 255               −0          0.00%     1         128     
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
features.40             109           109           
features.37             4             4             
features.34             0             0             
features.30             237           237           
features.27             252           289           
features.24             257           268           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.36GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2213/2213 candidates from whitelist layers.  
  \[Budget\] H\_global=1589, pct=5.0%, pace=80, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 553 (25.0% of 2213). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.30 filter 37: score=0.162150, benefit=2225180.250000  
  \[Prune\] features.30 filter 261: score=0.172104, benefit=2225180.250000  
  \[Prune\] features.30 filter 87: score=0.174378, benefit=2225180.250000  
  \[Prune\] features.30 filter 182: score=0.187976, benefit=2225180.250000  
  \[Prune\] features.30 filter 218: score=0.197088, benefit=2225180.250000  
  \[Prune\] features.30 filter 226: score=0.202622, benefit=2225180.250000  
  \[Prune\] features.30 filter 274: score=0.203132, benefit=2225180.250000  
  \[Prune\] features.30 filter 0: score=0.204684, benefit=2225180.250000  
  \[Prune\] features.30 filter 125: score=0.207302, benefit=2225180.250000  
  \[Prune\] features.30 filter 49: score=0.213211, benefit=2225180.250000  
\[Global\] Round 31: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 273 channels at features.30  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0201 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0268 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0201 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0268 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9593  
     Per-class: {0: 0.9706144332885742, 1: 0.9446978569030762}  
     Total rounds completed: 31  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 31 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     0         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             275 → 275               −0          0.00%     13        128     
features.27             260 → 260               −0          0.00%     18        128     
features.24             255 → 255               −0          0.00%     1         128     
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
features.40             109           109           
features.37             4             4             
features.34             0             0             
features.30             237           250           
features.27             252           307           
features.24             257           269           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.36GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2213/2213 candidates from whitelist layers.  
  \[Budget\] H\_global=1589, pct=5.0%, pace=80, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 553 (25.0% of 2213). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.30 filter 37: score=0.166237, benefit=2225180.250000  
  \[Prune\] features.30 filter 87: score=0.174378, benefit=2225180.250000  
  \[Prune\] features.30 filter 261: score=0.187427, benefit=2225180.250000  
  \[Prune\] features.30 filter 182: score=0.192683, benefit=2225180.250000  
  \[Prune\] features.30 filter 218: score=0.199963, benefit=2225180.250000  
  \[Prune\] features.30 filter 274: score=0.203145, benefit=2225180.250000  
  \[Prune\] features.30 filter 0: score=0.206436, benefit=2225180.250000  
  \[Prune\] features.30 filter 226: score=0.207634, benefit=2225180.250000  
  \[Prune\] features.30 filter 125: score=0.209541, benefit=2225180.250000  
  \[Prune\] features.27 filter 81: score=0.182736, benefit=2126325.500000  
\[Global\] Round 32: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 273 channels at features.30  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0188 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0279 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9605 (Δ: \+0.0010)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 271 channels at features.30  
  \> Chunk 2/16: PASSED. Acc: 0.9595 (Δ: \-0.0010)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 270 channels at features.30  
  \> Chunk 3/16: PASSED. Acc: 0.9600 (Δ: \+0.0005)  
  \> Chunk 4/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 268 channels at features.30  
  \> Chunk 4/16: PASSED. Acc: 0.9600 (Δ: \+0.0000)  
  \> Chunk 5/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 267 channels at features.30  
\[surgery\] Resized ChannelGate mask: 259 channels at features.27  
  \> Chunk 5/16: PASSED. Acc: 0.9600 (Δ: \+0.0000)  
  \> Chunk 6/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 257 channels at features.27  
  \> Chunk 6/16: PASSED. Acc: 0.9595 (Δ: \-0.0005)  
  \> Chunk 7/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 255 channels at features.27  
  \> Chunk 7/16: PASSED. Acc: 0.9607 (Δ: \+0.0012)  
  \> Chunk 8/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 253 channels at features.27  
  \> Chunk 8/16: PASSED. Acc: 0.9597 (Δ: \-0.0010)  
  \> Chunk 9/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 251 channels at features.27  
  \> Chunk 9/16: PASSED. Acc: 0.9603 (Δ: \+0.0005)  
  \> Chunk 10/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 249 channels at features.27  
  \> Chunk 10/16: PASSED. Acc: 0.9613 (Δ: \+0.0010)  
  \> Chunk 11/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 247 channels at features.27  
  \> Chunk 11/16: PASSED. Acc: 0.9603 (Δ: \-0.0010)  
  \> Chunk 12/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 245 channels at features.27  
  \> Chunk 12/16: PASSED. Acc: 0.9605 (Δ: \+0.0002)  
  \> Chunk 13/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 253 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0211 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0252 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9583  
     Per-class: {0: 0.9599287509918213, 1: 0.956100344657898}  
     Total rounds completed: 32  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.34GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 32 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     6         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             275 → 267               −8          2.91%     8         128     
features.27             260 → 245               −15         5.77%     15        128     
features.24             255 → 255               −0          0.00%     2         128     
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
features.40             109           115           
features.37             4             4             
features.34             0             0             
features.30             245           258           
features.27             267           322           
features.24             257           271           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2190/2190 candidates from whitelist layers.  
  \[Budget\] H\_global=1566, pct=5.0%, pace=79, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 547 (25.0% of 2190). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 95: score=0.197956, benefit=2126325.500000  
  \[Prune\] features.27 filter 216: score=0.209235, benefit=2126325.500000  
  \[Prune\] features.27 filter 210: score=0.209892, benefit=2126325.500000  
  \[Prune\] features.27 filter 192: score=0.213870, benefit=2126325.500000  
  \[Prune\] features.27 filter 83: score=0.215715, benefit=2126325.500000  
  \[Prune\] features.27 filter 173: score=0.218287, benefit=2126325.500000  
  \[Prune\] features.27 filter 142: score=0.219576, benefit=2126325.500000  
  \[Prune\] features.27 filter 211: score=0.219860, benefit=2126325.500000  
  \[Prune\] features.27 filter 178: score=0.220028, benefit=2126325.500000  
  \[Prune\] features.27 filter 6: score=0.223472, benefit=2126325.500000  
\[Global\] Round 33: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 243 channels at features.27  
  \> Chunk 1/16: PASSED. Acc: 0.9625 (Δ: \+0.0020)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 241 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0186 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0278 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 2/16: PASSED. Acc: 0.9607 (Δ: \-0.0018)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 239 channels at features.27  
  \> Chunk 3/16: PASSED. Acc: 0.9605 (Δ: \-0.0002)  
  \> Chunk 4/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 237 channels at features.27  
  \> Chunk 4/16: PASSED. Acc: 0.9620 (Δ: \+0.0015)  
  \> Chunk 5/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 235 channels at features.27  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0206 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0222 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9587  
     Per-class: {0: 0.9661620855331421, 1: 0.9492588639259338}  
     Total rounds completed: 33  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.11GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 33 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     0         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     19        128     
features.27             245 → 237               −8          3.27%     8         128     
features.24             255 → 255               −0          0.00%     0         128     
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
features.40             109           115           
features.37             4             4             
features.34             0             0             
features.30             245           277           
features.27             275           330           
features.24             257           271           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2182/2182 candidates from whitelist layers.  
  \[Budget\] H\_global=1558, pct=5.0%, pace=78, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 545 (25.0% of 2182). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 205: score=0.217446, benefit=2126325.500000  
  \[Prune\] features.27 filter 188: score=0.220321, benefit=2126325.500000  
  \[Prune\] features.27 filter 170: score=0.221336, benefit=2126325.500000  
  \[Prune\] features.27 filter 174: score=0.222148, benefit=2126325.500000  
  \[Prune\] features.24 filter 95: score=0.210300, benefit=2072770.500000  
  \[Prune\] features.24 filter 165: score=0.211847, benefit=2072770.500000  
  \[Prune\] features.24 filter 231: score=0.215188, benefit=2072770.500000  
  \[Prune\] features.24 filter 214: score=0.215486, benefit=2072770.500000  
  \[Prune\] features.24 filter 211: score=0.218794, benefit=2072770.500000  
  \[Prune\] features.24 filter 122: score=0.218881, benefit=2072770.500000  
\[Global\] Round 34: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 235 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0186 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0225 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9607 (Δ: \-0.0012)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 233 channels at features.27  
  \> Chunk 2/16: PASSED. Acc: 0.9607 (Δ: \+0.0000)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 253 channels at features.24  
  \> Chunk 3/16: PASSED. Acc: 0.9603 (Δ: \-0.0005)  
  \> Chunk 4/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 251 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0216 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0222 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9577  
     Per-class: {0: 0.9643810987472534, 1: 0.9492588639259338}  
     Total rounds completed: 34  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 34 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     0         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     19        128     
features.27             237 → 233               −4          1.69%     4         128     
features.24             255 → 253               −2          0.78%     2         128     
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
features.40             109           115           
features.37             4             4             
features.34             0             0             
features.30             245           296           
features.27             279           334           
features.24             259           273           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 34...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 34 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 35 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2176/2176 candidates from whitelist layers.  
  \[Budget\] H\_global=1552, pct=5.0%, pace=78, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 544 (25.0% of 2176). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 184: score=0.211346, benefit=2111508.000000  
  \[Prune\] features.27 filter 205: score=0.218080, benefit=2111508.000000  
  \[Prune\] features.27 filter 106: score=0.221150, benefit=2111508.000000  
  \[Prune\] features.27 filter 6: score=0.222015, benefit=2111508.000000  
  \[Prune\] features.27 filter 98: score=0.222329, benefit=2111508.000000  
  \[Prune\] features.24 filter 212: score=0.216257, benefit=2072770.500000  
  \[Prune\] features.24 filter 229: score=0.216782, benefit=2072770.500000  
  \[Prune\] features.24 filter 209: score=0.218794, benefit=2072770.500000  
  \[Prune\] features.24 filter 180: score=0.219152, benefit=2072770.500000  
  \[Prune\] features.24 filter 121: score=0.219451, benefit=2072770.500000  
\[Global\] Round 35: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 231 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0201 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0243 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0201 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0243 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9593  
     Per-class: {0: 0.9608192443847656, 1: 0.9572405815124512}  
     Total rounds completed: 35  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.11GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 35 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     0         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     20        128     
features.27             233 → 233               −0          0.00%     5         128     
features.24             253 → 253               −0          0.00%     7         128     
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
features.40             109           115           
features.37             4             4             
features.34             0             0             
features.30             245           316           
features.27             279           339           
features.24             259           280           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2176/2176 candidates from whitelist layers.  
  \[Budget\] H\_global=1552, pct=5.0%, pace=78, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 544 (25.0% of 2176). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 184: score=0.215270, benefit=2111508.000000  
  \[Prune\] features.27 filter 205: score=0.222958, benefit=2111508.000000  
  \[Prune\] features.27 filter 6: score=0.223899, benefit=2111508.000000  
  \[Prune\] features.27 filter 106: score=0.224556, benefit=2111508.000000  
  \[Prune\] features.24 filter 212: score=0.217096, benefit=2072770.500000  
  \[Prune\] features.24 filter 229: score=0.218204, benefit=2072770.500000  
  \[Prune\] features.24 filter 209: score=0.218794, benefit=2072770.500000  
  \[Prune\] features.24 filter 180: score=0.219058, benefit=2072770.500000  
  \[Prune\] features.24 filter 121: score=0.219339, benefit=2072770.500000  
  \[Prune\] features.24 filter 181: score=0.220238, benefit=2072770.500000  
\[Global\] Round 36: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 231 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0198 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0234 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9595 (Δ: \-0.0008)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 229 channels at features.27  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0201 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0252 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9593  
     Per-class: {0: 0.9599287509918213, 1: 0.9583808183670044}  
     Total rounds completed: 36  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.11GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 36 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     0         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     21        128     
features.27             233 → 231               −2          0.86%     2         128     
features.24             253 → 253               −0          0.00%     7         128     
features.20             256 → 256               −0          0.00%     0         192     
features.17             256 → 256               −0          0.00%     0         192     
features.14             256 → 256               −0          0.00%     0         192     
features.10             128 → 128               −0          0.00%     0         112     
features.7              128 → 128               −0          0.00%     0         112     
features.3             64 → 64                 −0          0.00%     0         56      
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.40             109           115           
features.37             4             4             
features.34             0             0             
features.30             245           337           
features.27             281           341           
features.24             259           287           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2174/2174 candidates from whitelist layers.  
  \[Budget\] H\_global=1550, pct=5.0%, pace=78, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 543 (25.0% of 2174). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.27 filter 6: score=0.225457, benefit=2111508.000000  
  \[Prune\] features.27 filter 106: score=0.226949, benefit=2111508.000000  
  \[Prune\] features.24 filter 212: score=0.216166, benefit=2072770.500000  
  \[Prune\] features.24 filter 229: score=0.217743, benefit=2072770.500000  
  \[Prune\] features.24 filter 180: score=0.218329, benefit=2072770.500000  
  \[Prune\] features.24 filter 121: score=0.218481, benefit=2072770.500000  
  \[Prune\] features.24 filter 209: score=0.218794, benefit=2072770.500000  
  \[Prune\] features.24 filter 181: score=0.219653, benefit=2072770.500000  
  \[Prune\] features.24 filter 146: score=0.220338, benefit=2072770.500000  
  \[Prune\] features.30 filter 96: score=0.148366, benefit=2004186.375000  
\[Global\] Round 37: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 229 channels at features.27  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0198 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0243 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9595 (Δ: \+0.0000)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 251 channels at features.24  
  \> Chunk 2/16: PASSED. Acc: 0.9597 (Δ: \+0.0002)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 249 channels at features.24  
  \> Chunk 3/16: PASSED. Acc: 0.9603 (Δ: \+0.0005)  
  \> Chunk 4/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 247 channels at features.24  
  \> Chunk 4/16: PASSED. Acc: 0.9610 (Δ: \+0.0007)  
  \> Chunk 5/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 266 channels at features.30  
\[surgery\] Resized ChannelGate mask: 246 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0208 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0228 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9585  
     Per-class: {0: 0.9661620855331421, 1: 0.9486886858940125}  
     Total rounds completed: 37  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.34GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 37 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     0         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     23        128     
features.27             231 → 229               −2          0.87%     2         128     
features.24             253 → 247               −6          2.37%     6         128     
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
features.40             109           115           
features.37             4             4             
features.34             0             0             
features.30             245           360           
features.27             283           343           
features.24             265           293           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2166/2166 candidates from whitelist layers.  
  \[Budget\] H\_global=1542, pct=5.0%, pace=78, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 541 (25.0% of 2166). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 206: score=0.218794, benefit=2072770.500000  
  \[Prune\] features.24 filter 179: score=0.219663, benefit=2072770.500000  
  \[Prune\] features.24 filter 145: score=0.219760, benefit=2072770.500000  
  \[Prune\] features.24 filter 42: score=0.229885, benefit=2072770.500000  
  \[Prune\] features.24 filter 217: score=0.230310, benefit=2072770.500000  
  \[Prune\] features.30 filter 263: score=0.147516, benefit=1988945.375000  
  \[Prune\] features.30 filter 96: score=0.157298, benefit=1988945.375000  
  \[Prune\] features.30 filter 77: score=0.159506, benefit=1988945.375000  
  \[Prune\] features.30 filter 43: score=0.161851, benefit=1988945.375000  
  \[Prune\] features.30 filter 213: score=0.162616, benefit=1988945.375000  
\[Global\] Round 38: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 245 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0181 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0194 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9613 (Δ: \+0.0003)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 243 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0211 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0297 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9583  
     Per-class: {0: 0.9710596799850464, 1: 0.9418472051620483}  
     Total rounds completed: 38  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.11GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 38 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     0         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     27        128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             247 → 245               −2          0.81%     2         128     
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
features.40             109           115           
features.37             4             4             
features.34             0             0             
features.30             245           387           
features.27             283           343           
features.24             267           295           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2164/2164 candidates from whitelist layers.  
  \[Budget\] H\_global=1540, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 541 (25.0% of 2164). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 145: score=0.183588, benefit=2072770.500000  
  \[Prune\] features.24 filter 42: score=0.189545, benefit=2072770.500000  
  \[Prune\] features.24 filter 4: score=0.190061, benefit=2072770.500000  
  \[Prune\] features.24 filter 215: score=0.192185, benefit=2072770.500000  
  \[Prune\] features.24 filter 96: score=0.195349, benefit=2072770.500000  
  \[Prune\] features.24 filter 148: score=0.195838, benefit=2072770.500000  
  \[Prune\] features.24 filter 198: score=0.197257, benefit=2072770.500000  
  \[Prune\] features.24 filter 122: score=0.197381, benefit=2072770.500000  
  \[Prune\] features.24 filter 184: score=0.198232, benefit=2072770.500000  
  \[Prune\] features.24 filter 71: score=0.198469, benefit=2072770.500000  
\[Global\] Round 39: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 243 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0211 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0291 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0211 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0291 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9583  
     Per-class: {0: 0.9706144332885742, 1: 0.942417323589325}  
     Total rounds completed: 39  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 39 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     0         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     4         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             245 → 245               −0          0.00%     28        128     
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
features.40             109           115           
features.37             4             4             
features.34             0             0             
features.30             245           391           
features.27             283           343           
features.24             267           323           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 39 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 40 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2164/2164 candidates from whitelist layers.  
  \[Budget\] H\_global=1540, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 541 (25.0% of 2164). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 145: score=0.183839, benefit=2072770.500000  
  \[Prune\] features.24 filter 4: score=0.190061, benefit=2072770.500000  
  \[Prune\] features.24 filter 42: score=0.190266, benefit=2072770.500000  
  \[Prune\] features.24 filter 215: score=0.192524, benefit=2072770.500000  
  \[Prune\] features.24 filter 96: score=0.195067, benefit=2072770.500000  
  \[Prune\] features.24 filter 148: score=0.195182, benefit=2072770.500000  
  \[Prune\] features.24 filter 198: score=0.197011, benefit=2072770.500000  
  \[Prune\] features.24 filter 122: score=0.197248, benefit=2072770.500000  
  \[Prune\] features.24 filter 184: score=0.198324, benefit=2072770.500000  
  \[Prune\] features.24 filter 71: score=0.198596, benefit=2072770.500000  
\[Global\] Round 40: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 243 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0183 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0228 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9610 (Δ: \-0.0003)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 241 channels at features.24  
  \> Chunk 2/16: PASSED. Acc: 0.9600 (Δ: \-0.0010)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 239 channels at features.24  
  \> Chunk 3/16: PASSED. Acc: 0.9607 (Δ: \+0.0008)  
  \> Chunk 4/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 237 channels at features.24  
  \> Chunk 4/16: PASSED. Acc: 0.9617 (Δ: \+0.0010)  
  \> Chunk 5/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 235 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0208 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0225 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9585  
     Per-class: {0: 0.9626001715660095, 1: 0.9532496929168701}  
     Total rounds completed: 40  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 40 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     0         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     5         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             245 → 237               −8          3.27%     8         128     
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
features.40             109           115           
features.37             4             4             
features.34             0             0             
features.30             245           396           
features.27             283           343           
features.24             275           331           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2156/2156 candidates from whitelist layers.  
  \[Budget\] H\_global=1532, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 539 (25.0% of 2156). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 41: score=0.183591, benefit=2072770.500000  
  \[Prune\] features.24 filter 208: score=0.186709, benefit=2072770.500000  
  \[Prune\] features.24 filter 94: score=0.189207, benefit=2072770.500000  
  \[Prune\] features.24 filter 143: score=0.189534, benefit=2072770.500000  
  \[Prune\] features.24 filter 192: score=0.191075, benefit=2072770.500000  
  \[Prune\] features.24 filter 119: score=0.191141, benefit=2072770.500000  
  \[Prune\] features.24 filter 178: score=0.192103, benefit=2072770.500000  
  \[Prune\] features.24 filter 69: score=0.192899, benefit=2072770.500000  
  \[Prune\] features.24 filter 132: score=0.193222, benefit=2072770.500000  
  \[Prune\] features.24 filter 232: score=0.195113, benefit=2072770.500000  
\[Global\] Round 41: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 235 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0196 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0217 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9597 (Δ: \-0.0020)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 233 channels at features.24  
  \> Chunk 2/16: PASSED. Acc: 0.9610 (Δ: \+0.0012)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 231 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0201 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0238 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9593  
     Per-class: {0: 0.9612644910812378, 1: 0.9566704630851746}  
     Total rounds completed: 41  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 41 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     0         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             237 → 233               −4          1.69%     4         128     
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
features.40             109           115           
features.37             4             4             
features.34             0             0             
features.30             245           396           
features.27             283           343           
features.24             279           335           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2152/2152 candidates from whitelist layers.  
  \[Budget\] H\_global=1528, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 538 (25.0% of 2152). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 93: score=0.189556, benefit=2072770.500000  
  \[Prune\] features.24 filter 141: score=0.190033, benefit=2072770.500000  
  \[Prune\] features.24 filter 117: score=0.190972, benefit=2072770.500000  
  \[Prune\] features.24 filter 189: score=0.191265, benefit=2072770.500000  
  \[Prune\] features.24 filter 175: score=0.192677, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.192756, benefit=2072770.500000  
  \[Prune\] features.24 filter 130: score=0.193590, benefit=2072770.500000  
  \[Prune\] features.24 filter 69: score=0.195962, benefit=2072770.500000  
  \[Prune\] features.24 filter 228: score=0.196347, benefit=2072770.500000  
  \[Prune\] features.24 filter 121: score=0.196498, benefit=2072770.500000  
\[Global\] Round 42: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 231 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0198 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0203 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9595 (Δ: \-0.0015)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 229 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0221 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0287 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9573  
     Per-class: {0: 0.9563668966293335, 1: 0.9583808183670044}  
     Total rounds completed: 42  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 42 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     0         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     1         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             233 → 231               −2          0.86%     2         128     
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
features.40             109           115           
features.37             4             4             
features.34             0             0             
features.30             245           397           
features.27             283           343           
features.24             281           337           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2150/2150 candidates from whitelist layers.  
  \[Budget\] H\_global=1526, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 537 (25.0% of 2150). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 187: score=0.190278, benefit=2072770.500000  
  \[Prune\] features.24 filter 116: score=0.190394, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.192227, benefit=2072770.500000  
  \[Prune\] features.24 filter 173: score=0.192610, benefit=2072770.500000  
  \[Prune\] features.24 filter 129: score=0.193623, benefit=2072770.500000  
  \[Prune\] features.24 filter 226: score=0.195700, benefit=2072770.500000  
  \[Prune\] features.24 filter 69: score=0.195896, benefit=2072770.500000  
  \[Prune\] features.24 filter 120: score=0.196381, benefit=2072770.500000  
  \[Prune\] features.24 filter 35: score=0.197303, benefit=2072770.500000  
  \[Prune\] features.24 filter 92: score=0.198078, benefit=2072770.500000  
\[Global\] Round 43: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 229 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0186 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0207 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9607 (Δ: \+0.0012)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 227 channels at features.24  
  \> Chunk 2/16: PASSED. Acc: 0.9610 (Δ: \+0.0002)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 225 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0213 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0256 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9580  
     Per-class: {0: 0.9594835042953491, 1: 0.956100344657898}  
     Total rounds completed: 43  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.34GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 43 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     0         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     5         128     
features.27             229 → 229               −0          0.00%     1         128     
features.24             231 → 227               −4          1.73%     4         128     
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
features.40             109           115           
features.37             4             4             
features.34             0             0             
features.30             245           402           
features.27             283           344           
features.24             285           341           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2146/2146 candidates from whitelist layers.  
  \[Budget\] H\_global=1522, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 536 (25.0% of 2146). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 171: score=0.193630, benefit=2072770.500000  
  \[Prune\] features.24 filter 127: score=0.194269, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.196521, benefit=2072770.500000  
  \[Prune\] features.24 filter 118: score=0.196579, benefit=2072770.500000  
  \[Prune\] features.24 filter 222: score=0.197051, benefit=2072770.500000  
  \[Prune\] features.24 filter 35: score=0.197337, benefit=2072770.500000  
  \[Prune\] features.24 filter 91: score=0.198656, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.199699, benefit=2072770.500000  
  \[Prune\] features.24 filter 223: score=0.200695, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.205759, benefit=2072770.500000  
\[Global\] Round 44: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 225 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0216 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0314 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0216 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0314 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9577  
     Per-class: {0: 0.9536954760551453, 1: 0.9629418253898621}  
     Total rounds completed: 44  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 44 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     4         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     5         128     
features.27             229 → 229               −0          0.00%     3         128     
features.24             227 → 227               −0          0.00%     20        128     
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
features.40             109           119           
features.37             4             4             
features.34             0             0             
features.30             245           407           
features.27             283           347           
features.24             285           361           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 44 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 45 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2146/2146 candidates from whitelist layers.  
  \[Budget\] H\_global=1522, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 536 (25.0% of 2146). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 171: score=0.193029, benefit=2072770.500000  
  \[Prune\] features.24 filter 127: score=0.193829, benefit=2072770.500000  
  \[Prune\] features.24 filter 222: score=0.196148, benefit=2072770.500000  
  \[Prune\] features.24 filter 118: score=0.196194, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.196209, benefit=2072770.500000  
  \[Prune\] features.24 filter 35: score=0.197160, benefit=2072770.500000  
  \[Prune\] features.24 filter 91: score=0.198029, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.198940, benefit=2072770.500000  
  \[Prune\] features.24 filter 223: score=0.201487, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.204942, benefit=2072770.500000  
\[Global\] Round 45: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 225 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0201 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0283 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0201 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0283 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9593  
     Per-class: {0: 0.9568120837211609, 1: 0.9623717069625854}  
     Total rounds completed: 45  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.34GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 45 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     8         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     4         128     
features.27             229 → 229               −0          0.00%     1         128     
features.24             227 → 227               −0          0.00%     19        128     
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
features.40             109           127           
features.37             4             4             
features.34             0             0             
features.30             245           411           
features.27             283           348           
features.24             285           380           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 45 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 46 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2146/2146 candidates from whitelist layers.  
  \[Budget\] H\_global=1522, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 536 (25.0% of 2146). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 171: score=0.193131, benefit=2072770.500000  
  \[Prune\] features.24 filter 127: score=0.194925, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.196935, benefit=2072770.500000  
  \[Prune\] features.24 filter 222: score=0.197168, benefit=2072770.500000  
  \[Prune\] features.24 filter 118: score=0.197240, benefit=2072770.500000  
  \[Prune\] features.24 filter 35: score=0.198174, benefit=2072770.500000  
  \[Prune\] features.24 filter 91: score=0.198497, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.199189, benefit=2072770.500000  
  \[Prune\] features.24 filter 223: score=0.203063, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.205366, benefit=2072770.500000  
\[Global\] Round 46: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 225 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0201 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0270 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0201 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0270 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9593  
     Per-class: {0: 0.9581478238105774, 1: 0.9606613516807556}  
     Total rounds completed: 46  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 46 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     9         160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     4         128     
features.27             229 → 229               −0          0.00%     1         128     
features.24             227 → 227               −0          0.00%     18        128     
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
features.40             109           136           
features.37             4             4             
features.34             0             0             
features.30             245           415           
features.27             283           349           
features.24             285           398           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2146/2146 candidates from whitelist layers.  
  \[Budget\] H\_global=1522, pct=5.0%, pace=77, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 536 (25.0% of 2146). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 171: score=0.194178, benefit=2072770.500000  
  \[Prune\] features.24 filter 127: score=0.196592, benefit=2072770.500000  
  \[Prune\] features.24 filter 222: score=0.197147, benefit=2072770.500000  
  \[Prune\] features.24 filter 118: score=0.197671, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.197912, benefit=2072770.500000  
  \[Prune\] features.24 filter 35: score=0.198861, benefit=2072770.500000  
  \[Prune\] features.24 filter 91: score=0.199697, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.200092, benefit=2072770.500000  
  \[Prune\] features.24 filter 223: score=0.203926, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.206395, benefit=2072770.500000  
\[Global\] Round 47: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 225 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0196 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0261 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9597 (Δ: \-0.0012)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 223 channels at features.24  
  \> Chunk 2/16: PASSED. Acc: 0.9597 (Δ: \+0.0000)  
  \> Chunk 3/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 221 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0206 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0222 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9587  
     Per-class: {0: 0.9661620855331421, 1: 0.9492588639259338}  
     Total rounds completed: 47  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 47 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     12        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     3         128     
features.27             229 → 229               −0          0.00%     1         128     
features.24             227 → 223               −4          1.76%     4         128     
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
features.40             109           148           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           350           
features.24             289           402           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2142/2142 candidates from whitelist layers.  
  \[Budget\] H\_global=1518, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2142). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 219: score=0.197928, benefit=2072770.500000  
  \[Prune\] features.24 filter 35: score=0.198401, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.198895, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.199915, benefit=2072770.500000  
  \[Prune\] features.24 filter 91: score=0.200570, benefit=2072770.500000  
  \[Prune\] features.24 filter 220: score=0.203444, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.206401, benefit=2072770.500000  
  \[Prune\] features.24 filter 28: score=0.210266, benefit=2072770.500000  
  \[Prune\] features.24 filter 13: score=0.210985, benefit=2072770.500000  
  \[Prune\] features.24 filter 77: score=0.211150, benefit=2072770.500000  
\[Global\] Round 48: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 221 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0211 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0222 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0211 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0222 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9583  
     Per-class: {0: 0.9652715921401978, 1: 0.9492588639259338}  
     Total rounds completed: 48  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 48 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     16        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     3         128     
features.24             223 → 223               −0          0.00%     13        128     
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
features.40             109           164           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           353           
features.24             289           415           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 48 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 49 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2142/2142 candidates from whitelist layers.  
  \[Budget\] H\_global=1518, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2142). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 219: score=0.198402, benefit=2072770.500000  
  \[Prune\] features.24 filter 68: score=0.199138, benefit=2072770.500000  
  \[Prune\] features.24 filter 35: score=0.200271, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.201024, benefit=2072770.500000  
  \[Prune\] features.24 filter 91: score=0.201733, benefit=2072770.500000  
  \[Prune\] features.24 filter 220: score=0.204552, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.207335, benefit=2072770.500000  
  \[Prune\] features.24 filter 28: score=0.210791, benefit=2072770.500000  
  \[Prune\] features.24 filter 13: score=0.211267, benefit=2072770.500000  
  \[Prune\] features.24 filter 77: score=0.212316, benefit=2072770.500000  
\[Global\] Round 49: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 221 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0196 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0222 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9597 (Δ: \+0.0000)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0213 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0262 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9580  
     Per-class: {0: 0.967943012714386, 1: 0.9452679753303528}  
     Total rounds completed: 49  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 49 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     17        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     2         128     
features.24             223 → 221               −2          0.90%     2         128     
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
features.40             109           181           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           355           
features.24             291           417           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.200635, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.201022, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.201903, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.204808, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.208233, benefit=2072770.500000  
  \[Prune\] features.24 filter 28: score=0.210853, benefit=2072770.500000  
  \[Prune\] features.24 filter 13: score=0.212278, benefit=2072770.500000  
  \[Prune\] features.24 filter 76: score=0.212730, benefit=2072770.500000  
  \[Prune\] features.24 filter 16: score=0.213476, benefit=2072770.500000  
  \[Prune\] features.27 filter 76: score=0.180697, benefit=1874426.375000  
\[Global\] Round 50: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0216 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0262 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0216 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0262 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9577  
     Per-class: {0: 0.9674977660179138, 1: 0.9452679753303528}  
     Total rounds completed: 50  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.34GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 50 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     21        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     2         128     
features.24             221 → 221               −0          0.00%     9         128     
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
features.40             109           202           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           357           
features.24             291           426           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.199714, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.201478, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.202200, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.204913, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.208415, benefit=2072770.500000  
  \[Prune\] features.24 filter 28: score=0.210504, benefit=2072770.500000  
  \[Prune\] features.24 filter 76: score=0.212672, benefit=2072770.500000  
  \[Prune\] features.27 filter 76: score=0.183479, benefit=1874426.375000  
  \[Prune\] features.27 filter 62: score=0.205070, benefit=1874426.375000  
  \[Prune\] features.40 filter 330: score=0.139200, benefit=1030528.750000  
\[Global\] Round 51: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0208 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0262 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0208 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0262 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9585  
     Per-class: {0: 0.9688335061073303, 1: 0.9452679753303528}  
     Total rounds completed: 51  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 51 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     23        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     2         128     
features.24             221 → 221               −0          0.00%     7         128     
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
features.40             109           225           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           359           
features.24             291           433           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 51 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 52 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.199172, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.200556, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.202900, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.203858, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.207231, benefit=2072770.500000  
  \[Prune\] features.24 filter 28: score=0.210755, benefit=2072770.500000  
  \[Prune\] features.24 filter 13: score=0.212307, benefit=2072770.500000  
  \[Prune\] features.24 filter 76: score=0.212745, benefit=2072770.500000  
  \[Prune\] features.27 filter 76: score=0.187570, benefit=1874426.375000  
  \[Prune\] features.27 filter 62: score=0.206638, benefit=1874426.375000  
\[Global\] Round 52: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0216 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0268 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0216 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0268 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9577  
     Per-class: {0: 0.967943012714386, 1: 0.9446978569030762}  
     Total rounds completed: 52  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.34GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 52 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     22        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     2         128     
features.24             221 → 221               −0          0.00%     8         128     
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
features.40             109           247           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           361           
features.24             291           441           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 52 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 53 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.199031, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.200349, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.202986, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.203775, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.208459, benefit=2072770.500000  
  \[Prune\] features.24 filter 28: score=0.211607, benefit=2072770.500000  
  \[Prune\] features.24 filter 13: score=0.212031, benefit=2072770.500000  
  \[Prune\] features.27 filter 76: score=0.193251, benefit=1874426.375000  
  \[Prune\] features.27 filter 62: score=0.210534, benefit=1874426.375000  
  \[Prune\] features.40 filter 330: score=0.139881, benefit=1030528.750000  
\[Global\] Round 53: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0218 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0279 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0218 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0279 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9575  
     Per-class: {0: 0.9683882594108582, 1: 0.9435575604438782}  
     Total rounds completed: 53  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 53 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     23        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     2         128     
features.24             221 → 221               −0          0.00%     7         128     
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
features.40             109           270           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           363           
features.24             291           448           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 53 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 54 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.199578, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.200424, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.204011, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.205059, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.209850, benefit=2072770.500000  
  \[Prune\] features.24 filter 28: score=0.212258, benefit=2072770.500000  
  \[Prune\] features.27 filter 76: score=0.198676, benefit=1874426.375000  
  \[Prune\] features.40 filter 330: score=0.140214, benefit=1030528.750000  
  \[Prune\] features.40 filter 353: score=0.141048, benefit=1030528.750000  
  \[Prune\] features.40 filter 144: score=0.149676, benefit=1030528.750000  
\[Global\] Round 54: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0216 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0279 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0216 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0279 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9577  
     Per-class: {0: 0.9688335061073303, 1: 0.9435575604438782}  
     Total rounds completed: 54  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.34GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 54 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     25        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     1         128     
features.24             221 → 221               −0          0.00%     6         128     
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
features.40             109           295           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           364           
features.24             291           454           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 54 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 55 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.199334, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.200619, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.203490, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.204045, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.209200, benefit=2072770.500000  
  \[Prune\] features.27 filter 76: score=0.203442, benefit=1874426.375000  
  \[Prune\] features.40 filter 330: score=0.140518, benefit=1030528.750000  
  \[Prune\] features.40 filter 353: score=0.141165, benefit=1030528.750000  
  \[Prune\] features.40 filter 144: score=0.149712, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.149775, benefit=1030528.750000  
\[Global\] Round 55: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0216 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0279 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0216 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0279 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9577  
     Per-class: {0: 0.9688335061073303, 1: 0.9435575604438782}  
     Total rounds completed: 55  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 55 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     26        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     1         128     
features.24             221 → 221               −0          0.00%     5         128     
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
features.40             109           321           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           365           
features.24             291           459           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.197078, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.198505, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.201276, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.201354, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.207536, benefit=2072770.500000  
  \[Prune\] features.24 filter 13: score=0.210559, benefit=2072770.500000  
  \[Prune\] features.27 filter 76: score=0.207546, benefit=1874426.375000  
  \[Prune\] features.40 filter 330: score=0.140833, benefit=1030528.750000  
  \[Prune\] features.40 filter 353: score=0.141365, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.149576, benefit=1030528.750000  
\[Global\] Round 56: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0213 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0274 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0213 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0274 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9580  
     Per-class: {0: 0.9688335061073303, 1: 0.9441276788711548}  
     Total rounds completed: 56  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 56 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     25        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     1         128     
features.24             221 → 221               −0          0.00%     6         128     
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
features.40             109           346           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           366           
features.24             291           465           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.196477, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.198465, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.201171, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.201798, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.207188, benefit=2072770.500000  
  \[Prune\] features.24 filter 13: score=0.210098, benefit=2072770.500000  
  \[Prune\] features.40 filter 330: score=0.141080, benefit=1030528.750000  
  \[Prune\] features.40 filter 353: score=0.141506, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.149145, benefit=1030528.750000  
  \[Prune\] features.40 filter 144: score=0.149726, benefit=1030528.750000  
\[Global\] Round 57: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0211 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0274 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0211 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0274 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9583  
     Per-class: {0: 0.9692786931991577, 1: 0.9441276788711548}  
     Total rounds completed: 57  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 57 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     26        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             221 → 221               −0          0.00%     6         128     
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
features.40             109           372           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           366           
features.24             291           471           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 57 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 58 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.196944, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.199184, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.201496, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.203531, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.208489, benefit=2072770.500000  
  \[Prune\] features.40 filter 330: score=0.141360, benefit=1030528.750000  
  \[Prune\] features.40 filter 353: score=0.141663, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.148906, benefit=1030528.750000  
  \[Prune\] features.40 filter 144: score=0.149723, benefit=1030528.750000  
  \[Prune\] features.40 filter 14: score=0.152359, benefit=1030528.750000  
\[Global\] Round 58: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0206 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0268 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0206 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0268 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9587  
     Per-class: {0: 0.9697239398956299, 1: 0.9446978569030762}  
     Total rounds completed: 58  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 58 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     27        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             221 → 221               −0          0.00%     5         128     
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
features.40             109           399           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           366           
features.24             291           476           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 58 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 59 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.196644, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.199277, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.201791, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.203237, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.208397, benefit=2072770.500000  
  \[Prune\] features.24 filter 28: score=0.209903, benefit=2072770.500000  
  \[Prune\] features.24 filter 13: score=0.210154, benefit=2072770.500000  
  \[Prune\] features.40 filter 330: score=0.141649, benefit=1030528.750000  
  \[Prune\] features.40 filter 353: score=0.141845, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.148661, benefit=1030528.750000  
\[Global\] Round 59: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0206 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0268 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0206 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0268 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9587  
     Per-class: {0: 0.9697239398956299, 1: 0.9446978569030762}  
     Total rounds completed: 59  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 59 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     25        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             221 → 221               −0          0.00%     7         128     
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
features.40             109           424           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           366           
features.24             291           483           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.198087, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.200098, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.203270, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.204700, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.209288, benefit=2072770.500000  
  \[Prune\] features.40 filter 330: score=0.141862, benefit=1030528.750000  
  \[Prune\] features.40 filter 353: score=0.141996, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.148674, benefit=1030528.750000  
  \[Prune\] features.40 filter 144: score=0.149628, benefit=1030528.750000  
  \[Prune\] features.40 filter 14: score=0.151985, benefit=1030528.750000  
\[Global\] Round 60: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0208 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0274 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0208 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0274 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9585  
     Per-class: {0: 0.9697239398956299, 1: 0.9441276788711548}  
     Total rounds completed: 60  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 60 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     27        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             221 → 221               −0          0.00%     5         128     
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
features.40             109           451           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           366           
features.24             291           488           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 60 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 61 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.199433, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.201792, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.205451, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.206968, benefit=2072770.500000  
  \[Prune\] features.40 filter 330: score=0.142056, benefit=1030528.750000  
  \[Prune\] features.40 filter 353: score=0.142073, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.148533, benefit=1030528.750000  
  \[Prune\] features.40 filter 144: score=0.149606, benefit=1030528.750000  
  \[Prune\] features.40 filter 14: score=0.151921, benefit=1030528.750000  
  \[Prune\] features.40 filter 393: score=0.153788, benefit=1030528.750000  
\[Global\] Round 61: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0211 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0285 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0211 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0285 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9583  
     Per-class: {0: 0.970169186592102, 1: 0.9429874420166016}  
     Total rounds completed: 61  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.34GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 61 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     28        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             221 → 221               −0          0.00%     4         128     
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
features.40             109           479           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           366           
features.24             291           492           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.199799, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.201725, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.206425, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.207485, benefit=2072770.500000  
  \[Prune\] features.40 filter 353: score=0.142147, benefit=1030528.750000  
  \[Prune\] features.40 filter 330: score=0.142233, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.148159, benefit=1030528.750000  
  \[Prune\] features.40 filter 144: score=0.149569, benefit=1030528.750000  
  \[Prune\] features.40 filter 14: score=0.151764, benefit=1030528.750000  
  \[Prune\] features.40 filter 393: score=0.153978, benefit=1030528.750000  
\[Global\] Round 62: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0213 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0291 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0213 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0291 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9580  
     Per-class: {0: 0.970169186592102, 1: 0.942417323589325}  
     Total rounds completed: 62  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.34GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 62 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     28        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             221 → 221               −0          0.00%     4         128     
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
features.40             109           507           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           366           
features.24             291           496           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.199446, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.201143, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.205827, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.206131, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.209514, benefit=2072770.500000  
  \[Prune\] features.40 filter 353: score=0.142308, benefit=1030528.750000  
  \[Prune\] features.40 filter 330: score=0.142465, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.148186, benefit=1030528.750000  
  \[Prune\] features.40 filter 144: score=0.149610, benefit=1030528.750000  
  \[Prune\] features.40 filter 14: score=0.151621, benefit=1030528.750000  
\[Global\] Round 63: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0213 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0291 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0213 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0291 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9580  
     Per-class: {0: 0.970169186592102, 1: 0.942417323589325}  
     Total rounds completed: 63  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 63 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     27        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             221 → 221               −0          0.00%     5         128     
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
features.40             109           534           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           366           
features.24             291           501           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 63 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 64 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.199621, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.201295, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.205934, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.207138, benefit=2072770.500000  
  \[Prune\] features.40 filter 353: score=0.142448, benefit=1030528.750000  
  \[Prune\] features.40 filter 330: score=0.142688, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.148066, benefit=1030528.750000  
  \[Prune\] features.40 filter 144: score=0.149646, benefit=1030528.750000  
  \[Prune\] features.40 filter 14: score=0.151426, benefit=1030528.750000  
  \[Prune\] features.40 filter 393: score=0.154441, benefit=1030528.750000  
\[Global\] Round 64: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0211 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0291 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0211 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0291 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9583  
     Per-class: {0: 0.9706144332885742, 1: 0.942417323589325}  
     Total rounds completed: 64  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 64 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     28        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             221 → 221               −0          0.00%     4         128     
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
features.40             109           562           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           366           
features.24             291           505           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 64 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 65 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.199290, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.200929, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.205098, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.206639, benefit=2072770.500000  
  \[Prune\] features.40 filter 353: score=0.142549, benefit=1030528.750000  
  \[Prune\] features.40 filter 330: score=0.142875, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.147984, benefit=1030528.750000  
  \[Prune\] features.40 filter 144: score=0.149641, benefit=1030528.750000  
  \[Prune\] features.40 filter 14: score=0.151287, benefit=1030528.750000  
  \[Prune\] features.40 filter 393: score=0.154571, benefit=1030528.750000  
\[Global\] Round 65: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0211 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0291 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0211 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0291 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9583  
     Per-class: {0: 0.9706144332885742, 1: 0.942417323589325}  
     Total rounds completed: 65  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 65 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     28        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             221 → 221               −0          0.00%     4         128     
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
features.40             109           590           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           366           
features.24             291           509           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.198546, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.200033, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.204328, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.206216, benefit=2072770.500000  
  \[Prune\] features.40 filter 353: score=0.142645, benefit=1030528.750000  
  \[Prune\] features.40 filter 330: score=0.143035, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.147994, benefit=1030528.750000  
  \[Prune\] features.40 filter 144: score=0.149697, benefit=1030528.750000  
  \[Prune\] features.40 filter 14: score=0.151185, benefit=1030528.750000  
  \[Prune\] features.40 filter 393: score=0.154753, benefit=1030528.750000  
\[Global\] Round 66: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0213 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0291 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0213 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0291 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9580  
     Per-class: {0: 0.970169186592102, 1: 0.942417323589325}  
     Total rounds completed: 66  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.34GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 66 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     28        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             221 → 221               −0          0.00%     4         128     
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
features.40             109           618           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           366           
features.24             291           513           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 66 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 67 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.197662, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.199100, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.202560, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.204166, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.208140, benefit=2072770.500000  
  \[Prune\] features.24 filter 28: score=0.208374, benefit=2072770.500000  
  \[Prune\] features.40 filter 353: score=0.142660, benefit=1030528.750000  
  \[Prune\] features.40 filter 330: score=0.143161, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.147888, benefit=1030528.750000  
  \[Prune\] features.40 filter 144: score=0.149619, benefit=1030528.750000  
\[Global\] Round 67: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0216 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0297 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0216 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0297 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9577  
     Per-class: {0: 0.970169186592102, 1: 0.9418472051620483}  
     Total rounds completed: 67  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 67 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     26        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             221 → 221               −0          0.00%     6         128     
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
features.40             109           644           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           366           
features.24             291           519           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.197442, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.198439, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.202132, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.202931, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.206818, benefit=2072770.500000  
  \[Prune\] features.24 filter 28: score=0.208385, benefit=2072770.500000  
  \[Prune\] features.40 filter 353: score=0.142679, benefit=1030528.750000  
  \[Prune\] features.40 filter 330: score=0.143298, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.147909, benefit=1030528.750000  
  \[Prune\] features.40 filter 144: score=0.149608, benefit=1030528.750000  
\[Global\] Round 68: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0216 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0297 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0216 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0297 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9577  
     Per-class: {0: 0.970169186592102, 1: 0.9418472051620483}  
     Total rounds completed: 68  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 68 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     26        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     0         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             221 → 221               −0          0.00%     6         128     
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
features.40             109           670           
features.37             4             4             
features.34             0             0             
features.30             245           418           
features.27             283           366           
features.24             291           525           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.196704, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.198116, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.200884, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.202450, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.205014, benefit=2072770.500000  
  \[Prune\] features.24 filter 13: score=0.207947, benefit=2072770.500000  
  \[Prune\] features.24 filter 28: score=0.208132, benefit=2072770.500000  
  \[Prune\] features.30 filter 228: score=0.208713, benefit=1988945.375000  
  \[Prune\] features.40 filter 353: score=0.142795, benefit=1030528.750000  
  \[Prune\] features.40 filter 330: score=0.143500, benefit=1030528.750000  
\[Global\] Round 69: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0216 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0297 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0216 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0297 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9577  
     Per-class: {0: 0.970169186592102, 1: 0.9418472051620483}  
     Total rounds completed: 69  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 69 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     24        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     1         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             221 → 221               −0          0.00%     7         128     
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
features.40             109           694           
features.37             4             4             
features.34             0             0             
features.30             245           419           
features.27             283           366           
features.24             291           532           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.196229, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.198737, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.200412, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.202316, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.205037, benefit=2072770.500000  
  \[Prune\] features.24 filter 13: score=0.207595, benefit=2072770.500000  
  \[Prune\] features.30 filter 228: score=0.208572, benefit=1988945.375000  
  \[Prune\] features.40 filter 353: score=0.142911, benefit=1030528.750000  
  \[Prune\] features.40 filter 330: score=0.143618, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.147900, benefit=1030528.750000  
\[Global\] Round 70: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0218 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0302 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0218 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0302 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9575  
     Per-class: {0: 0.970169186592102, 1: 0.9412770867347717}  
     Total rounds completed: 70  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.34GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 70 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     25        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     1         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             221 → 221               −0          0.00%     6         128     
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
features.40             109           719           
features.37             4             4             
features.34             0             0             
features.30             245           420           
features.27             283           366           
features.24             291           538           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.196319, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.199502, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.200567, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.203107, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.205423, benefit=2072770.500000  
  \[Prune\] features.24 filter 13: score=0.208186, benefit=2072770.500000  
  \[Prune\] features.30 filter 228: score=0.208840, benefit=1988945.375000  
  \[Prune\] features.40 filter 353: score=0.143009, benefit=1030528.750000  
  \[Prune\] features.40 filter 330: score=0.143733, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.147994, benefit=1030528.750000  
\[Global\] Round 71: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0218 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0302 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0218 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0302 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9575  
     Per-class: {0: 0.970169186592102, 1: 0.9412770867347717}  
     Total rounds completed: 71  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 71 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     25        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     1         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             221 → 221               −0          0.00%     6         128     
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
features.40             109           744           
features.37             4             4             
features.34             0             0             
features.30             245           421           
features.27             283           366           
features.24             291           544           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.196779, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.200032, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.200366, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.204212, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.205101, benefit=2072770.500000  
  \[Prune\] features.30 filter 228: score=0.208169, benefit=1988945.375000  
  \[Prune\] features.40 filter 353: score=0.143092, benefit=1030528.750000  
  \[Prune\] features.40 filter 330: score=0.143792, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.148135, benefit=1030528.750000  
  \[Prune\] features.40 filter 144: score=0.149614, benefit=1030528.750000  
\[Global\] Round 72: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0218 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0302 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0218 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0302 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9575  
     Per-class: {0: 0.970169186592102, 1: 0.9412770867347717}  
     Total rounds completed: 72  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 72 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     26        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     1         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             221 → 221               −0          0.00%     5         128     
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
features.40             109           770           
features.37             4             4             
features.34             0             0             
features.30             245           422           
features.27             283           366           
features.24             291           549           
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
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2140/2140 candidates from whitelist layers.  
  \[Budget\] H\_global=1516, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 535 (25.0% of 2140). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 35: score=0.197462, benefit=2072770.500000  
  \[Prune\] features.24 filter 90: score=0.200943, benefit=2072770.500000  
  \[Prune\] features.24 filter 65: score=0.200986, benefit=2072770.500000  
  \[Prune\] features.24 filter 218: score=0.205154, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.206109, benefit=2072770.500000  
  \[Prune\] features.30 filter 228: score=0.207541, benefit=1988945.375000  
  \[Prune\] features.40 filter 353: score=0.143165, benefit=1030528.750000  
  \[Prune\] features.40 filter 330: score=0.143864, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.148041, benefit=1030528.750000  
  \[Prune\] features.40 filter 144: score=0.149716, benefit=1030528.750000  
\[Global\] Round 73: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 219 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0198 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0217 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/16: PASSED. Acc: 0.9595 (Δ: \-0.0002)  
  \> Chunk 2/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 217 channels at features.24  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0203 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0262 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9590  
     Per-class: {0: 0.9697239398956299, 1: 0.9452679753303528}  
     Total rounds completed: 73  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 73 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     26        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     1         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             221 → 219               −2          0.90%     2         128     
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
features.40             109           796           
features.37             4             4             
features.34             0             0             
features.30             245           423           
features.27             283           366           
features.24             293           551           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 73...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 73 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 74 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2138/2138 candidates from whitelist layers.  
  \[Budget\] H\_global=1514, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 534 (25.0% of 2138). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 64: score=0.201383, benefit=2072770.500000  
  \[Prune\] features.24 filter 216: score=0.204579, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.205783, benefit=2072770.500000  
  \[Prune\] features.30 filter 228: score=0.190718, benefit=1988945.375000  
  \[Prune\] features.30 filter 249: score=0.202596, benefit=1988945.375000  
  \[Prune\] features.40 filter 353: score=0.144760, benefit=1030528.750000  
  \[Prune\] features.40 filter 330: score=0.145734, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.149424, benefit=1030528.750000  
  \[Prune\] features.40 filter 144: score=0.150621, benefit=1030528.750000  
  \[Prune\] features.40 filter 14: score=0.150833, benefit=1030528.750000  
\[Global\] Round 74: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 217 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0218 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0291 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0218 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0291 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9575  
     Per-class: {0: 0.9692786931991577, 1: 0.942417323589325}  
     Total rounds completed: 74  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 74 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     27        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     2         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             219 → 219               −0          0.00%     3         128     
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
features.40             109           823           
features.37             4             4             
features.34             0             0             
features.30             245           425           
features.27             283           366           
features.24             293           554           
features.20             0             0             
features.17             0             0             
features.14             0             0             
features.10             0             0             
features.7              0             0             
features.3              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 74 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 75 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.24', 'features.27', 'features.30', 'features.34', 'features.37', 'features.40'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Taylor\] Layer chunking enabled: 2 layers/pass, 7 chunks (expected: \~40-50% memory reduction)  
\[Phase-4\] Shortlisted 2138/2138 candidates from whitelist layers.  
  \[Budget\] H\_global=1514, pct=5.0%, pace=76, budget=32 (min=1, max=32)  
  \[Select\] eligible=13, active=6, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 534 (25.0% of 2138). Stage 2 (Benefit): Picking 32 from this list.  
  \[Prune\] features.24 filter 64: score=0.202436, benefit=2072770.500000  
  \[Prune\] features.24 filter 216: score=0.204982, benefit=2072770.500000  
  \[Prune\] features.24 filter 26: score=0.205983, benefit=2072770.500000  
  \[Prune\] features.30 filter 228: score=0.190353, benefit=1988945.375000  
  \[Prune\] features.30 filter 249: score=0.205041, benefit=1988945.375000  
  \[Prune\] features.40 filter 353: score=0.144460, benefit=1030528.750000  
  \[Prune\] features.40 filter 330: score=0.145477, benefit=1030528.750000  
  \[Prune\] features.40 filter 217: score=0.149154, benefit=1030528.750000  
  \[Prune\] features.40 filter 144: score=0.150504, benefit=1030528.750000  
  \[Prune\] features.40 filter 14: score=0.150771, benefit=1030528.750000  
\[Global\] Round 75: Budget 32 filters in 16 chunks of \~2.  
  \> Chunk 1/16: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 217 channels at features.24  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0221 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0297 \< threshold 0.0320 ✓  
     Locked layers: {'features.0', 'features.8', 'features.4'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0221 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0297 (Max: 0.0600) ✓  
     Baseline: 0.9793, Current: 0.9573  
     Per-class: {0: 0.9692786931991577, 1: 0.9418472051620483}  
     Total rounds completed: 75  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 14.0% (11.10GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 16.8% (13.35GB / 79.32GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 75 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.40             403 → 403               −0          0.00%     27        160     
features.37             508 → 508               −0          0.00%     0         160     
features.34             512 → 512               −0          0.00%     0         160     
features.30             267 → 267               −0          0.00%     2         128     
features.27             229 → 229               −0          0.00%     0         128     
features.24             219 → 219               −0          0.00%     3         128     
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
features.40             109           850           
features.37             4             4             
features.34             0             0             
features.30             245           427           
features.27             283           366           
features.24             293           557           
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
      Acc drop: 0.0203 (max: 0.0200)  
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
  ⚠️  Cumulative guard violated  
      Acc drop: 0.0231 (max: 0.0200)  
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
  ⚠️  Cumulative guard violated  
      Acc drop: 0.0211 (max: 0.0200)  
      Layer: features.14, Target: 248 channels  
  🔄 Restoring model structure from snapshot...  
\[Rollback\] Restoring model structure from snapshot...  
  🔄 Loading weights from snapshot...  
  🔄 Synchronizing channel tracker...  
  🔄 Synchronizing ChannelGate masks...  
  🔄 Invalidating caches for rolled-back layer and dependents...  
  ✓ Successfully rolled back to snapshot  
\[Alignment\] Guards violated for features.14, stopping alignment

\[Alignment\] Processing features.10...  
\[Alignment\] Round 1: 128 → 120  
\[surgery\] Resized ChannelGate mask: 120 channels at features.10  
  ⚠️  Cumulative guard violated  
      Acc drop: 0.0218 (max: 0.0200)  
      Layer: features.10, Target: 120 channels  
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
  ⚠️  Cumulative guard violated  
      Acc drop: 0.0211 (max: 0.0200)  
      Layer: features.7, Target: 120 channels  
  🔄 Restoring model structure from snapshot...  
\[Rollback\] Restoring model structure from snapshot...  
  🔄 Loading weights from snapshot...  
  🔄 Synchronizing channel tracker...  
  🔄 Synchronizing ChannelGate masks...  
  🔄 Invalidating caches for rolled-back layer and dependents...  
  ✓ Successfully rolled back to snapshot  
\[Alignment\] Guards violated for features.7, stopping alignment

\[Alignment\] Processing features.3...  
\[Alignment\] Round 1: 64 → 56  
\[surgery\] Resized ChannelGate mask: 56 channels at features.3  
  ⚠️  Cumulative guard violated  
      Acc drop: 0.0281 (max: 0.0200)  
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
  ⚠️  Cumulative guard violated  
      Acc drop: 0.0211 (max: 0.0200)  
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
  ⚠ features.20: 256 → 256 (target: 192, pruned: 0\)  
  ⚠ features.17: 256 → 256 (target: 192, pruned: 0\)  
  ⚠ features.14: 256 → 256 (target: 192, pruned: 0\)  
  ⚠ features.10: 128 → 128 (target: 112, pruned: 0\)  
  ⚠ features.7: 128 → 128 (target: 112, pruned: 0\)  
  ⚠ features.3: 64 → 64 (target: 56, pruned: 0\)  
  ⚠ features.0: 64 → 64 (target: 56, pruned: 0\)

══════════════════════════════════════════════════════════════════════  
PHASE B: Linear1 Dimension Alignment (Pruning Disabled)  
══════════════════════════════════════════════════════════════════════  
\[Linear1\] Dimensions already aligned: 19747 features  
          (Conv output: 403 channels × 49 spatial)  
\[Linear1\] Independent input pruning DISABLED (would break dimension constraints)  
          To reduce Linear1 size, increase pruning of features.16 in Phase A

══════════════════════════════════════════════════════════════════════  
PHASE C: Final Compile & Evaluation  
══════════════════════════════════════════════════════════════════════  
\[Phase C\] Using in-memory committed model (already validated)  
\[Phase C\] Skipping reload \- model topology matches snapshot  
\[hb\] after BN recal | \+12354.3s elapsed  
✅ recompiled FINAL eval graph (no ChannelGate x13) \+ warm-up complete

\[Eval Top1\]: 100%|██████████| 19867/19867 \[01:12\<00:00, 273.13it/s\]

\[hb\] after post eval | \+155.7s elapsed

══════════════════════════════════════════════════════════════════════  
PRUNING COMPLETE — SUMMARY (Global/Hybrid)  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Δ           %         
────────────────────────────────────────────────────────────────────  
features.40             512 → 403               −109        21.29%    
features.37             512 → 508               −4          0.78%     
features.34             512 → 512               −0          0.00%     
features.30             512 → 267               −245        47.85%    
features.27             512 → 229               −283        55.27%    
features.24             512 → 219               −293        57.23%    
features.20             256 → 256               −0          0.00%     
features.17             256 → 256               −0          0.00%     
features.14             256 → 256               −0          0.00%     
features.10             128 → 128               −0          0.00%     
features.7              128 → 128               −0          0.00%     
features.3              64 → 64                 −0          0.00%     
features.0              64 → 64                 −0          0.00%     
──────────────────────────────────────────────────────────────────────  
Total channels (all pruned layers) 4,224 → 3,290  (−934)  
──────────────────────────────────────────────────────────────────────  
Round-by-round deltas (removed / layer):  
  R1: features.40=11 features.37=4 features.30=8 features.27=7 features.24=2  
  R2: features.40=21 features.30=6 features.27=4 features.24=1  
  R3: features.40=17 features.30=3 features.27=2 features.24=10  
  R4: features.40=5 features.30=18 features.27=2 features.24=7  
  R5: features.30=6 features.27=15 features.24=10  
  R6: features.30=13 features.27=19  
  R7: features.30=6 features.27=17 features.24=8  
  R8: features.30=12 features.27=12 features.24=8  
  R9: features.30=14 features.27=17 features.24=1  
  R10: features.40=7 features.30=2 features.27=10 features.24=13  
  R11: features.40=15 features.30=1 features.27=8 features.24=8  
  R12: features.40=19 features.30=7 features.27=3 features.24=3  
  R13: features.40=3 features.30=1 features.27=2 features.24=25  
  R14: features.40=6 features.27=7 features.24=19  
  R15: features.30=1 features.27=16 features.24=14  
  R16: features.30=9 features.27=6 features.24=17  
  R17: features.30=8 features.27=7 features.24=16  
  R18: features.30=7 features.27=4 features.24=21  
  R19: features.30=8 features.27=4 features.24=20  
  R20: features.30=4  
  R21: features.30=2 features.27=11 features.24=9  
  R22: features.30=6 features.27=21 features.24=3  
  R23: features.30=23 features.27=6  
  R24: features.30=15 features.27=16  
  R25: features.30=29  
  R26: features.30=15 features.27=12 features.24=4  
  R27: features.40=2 features.30=8 features.27=2 features.24=19  
  R28: features.40=3 features.27=9 features.24=19  
  R29: features.30=3 features.27=13  
  R30: features.30=2  
  R31: —  
  R32: features.30=8 features.27=15  
  R33: features.27=8  
  R34: features.27=4 features.24=2  
  R35: —  
  R36: features.27=2  
  R37: features.27=2 features.24=6  
  R38: features.24=2  
  R39: —  
  R40: features.24=8  
  R41: features.24=4  
  R42: features.24=2  
  R43: features.24=4  
  R44: —  
  R45: —  
  R46: —  
  R47: features.24=4  
  R48: —  
  R49: features.24=2  
  R50: —  
  R51: —  
  R52: —  
  R53: —  
  R54: —  
  R55: —  
  R56: —  
  R57: —  
  R58: —  
  R59: —  
  R60: —  
  R61: —  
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
  R73: features.24=2  
  R74: —  
  R75: —  
──────────────────────────────────────────────────────────────────────  
Model-wide totals (params, FLOPs\*)  
Metric              Before → After                  Δ                 
────────────────────────────────────────────────────────────────────  
Params total        134,277,186 → 106,341,458       \-27,935,728       
Conv params (Σ)     14,723,136 → 8,664,144          \-6,058,992        
Linear1 params      102,764,544 → 80,887,808        \-21,876,736       
Conv FLOPs\* (Σ)     15,346,630,656.0 → 11,577,110,832.0  \-3,769,519,824.0  
Linear1 FLOPs\*      102,760,448.0 → 80,883,712.0    \-21,876,736.0   

\======================================================================  
DETAILED TIMING BREAKDOWN  
\======================================================================

📊 PHASE-LEVEL SUMMARY  
\----------------------------------------------------------------------  
  Baseline \+ Cache              :    98.99s  (  0.8%)  
  Phase A (Pruning)             : 12277.19s  ( 97.4%)  
  Phase A.5 (Alignment)         :    52.41s  (  0.4%)  
  Phase B (Linear1)             :     0.00s  (  0.0%)  
  Phase C (Strip+Compile)       :    82.95s  (  0.7%)  
  Phase C (BN+Eval)             :    73.16s  (  0.6%)  
  Total Measured                : 12584.69s  ( 99.9%)  
  Unmeasured Residual           :    15.50s  (  0.1%)  
  TOTAL RUNTIME                 : 12600.19s  (100.0%)

📊 PER-ROUND BREAKDOWN  
\----------------------------------------------------------------------  
Round         Total      Score     Select    Surgery     Recomp  
\----------------------------------------------------------------------  
R1           439.4s     374.4s       0.0s      65.0s       0.0s  
R2           425.7s     262.6s       0.0s      68.7s       0.0s  
R3           300.4s     230.9s       0.0s      69.4s       0.0s  
R4           300.6s     233.0s       0.0s      67.6s       0.0s  
R5           301.9s     232.2s       0.0s      69.7s       0.0s  
R6           265.6s     199.8s       0.0s      65.8s       0.0s  
R7           231.9s     163.7s       0.0s      68.3s       0.0s  
R8           263.8s     198.4s       0.0s      65.4s       0.0s  
R9           265.6s     199.0s       0.0s      66.6s       0.0s  
R10          264.4s     198.4s       0.0s      66.0s       0.0s  
R11          298.0s     231.2s       0.0s      66.7s       0.0s  
R12          382.0s     229.3s       0.0s      65.7s       0.0s  
R13          368.2s     230.7s       0.0s      64.2s       0.0s  
R14          292.1s     229.5s       0.0s      62.6s       0.0s  
R15          257.5s     196.7s       0.0s      60.7s       0.0s  
R16          254.2s     196.1s       0.0s      58.1s       0.0s  
R17          253.5s     195.7s       0.0s      57.8s       0.0s  
R18          252.4s     194.8s       0.0s      57.6s       0.0s  
R19          251.6s     195.8s       0.0s      55.7s       0.0s  
R20          207.8s     193.5s       0.0s      14.2s       0.0s  
R21          175.2s     125.7s       0.0s      49.4s       0.0s  
R22          255.7s     197.5s       0.0s      58.1s       0.0s  
R23          253.2s     194.6s       0.0s      58.6s       0.0s  
R24          214.8s     160.1s       0.0s      54.7s       0.0s  
R25          203.3s     148.9s       0.0s      54.4s       0.0s  
R26          268.1s     124.5s       0.0s      59.0s       0.0s  
R27          236.1s     183.1s       0.0s      53.0s       0.0s  
R28          287.1s     229.2s       0.0s      57.8s       0.0s  
R29          233.0s     194.6s       0.0s      38.4s       0.0s  
R30          173.5s     161.6s       0.0s      11.9s       0.0s  
R31          134.3s     127.2s       0.0s       7.1s       0.0s  
R32          111.7s      58.6s       0.0s      53.0s       0.0s  
R33          183.5s     160.0s       0.0s      23.5s       0.0s  
R34          143.7s     125.9s       0.0s      17.8s       0.0s  
R35          169.0s     160.8s       0.0s       8.2s       0.0s  
R36           67.1s      56.2s       0.0s      10.9s       0.0s  
R37          149.2s     127.9s       0.0s      21.2s       0.0s  
R38          171.0s     160.1s       0.0s      10.9s       0.0s  
R39          133.5s     126.4s       0.0s       7.0s       0.0s  
R40           79.1s      58.0s       0.0s      21.0s       0.0s  
R41          138.6s     125.0s       0.0s      13.6s       0.0s  
R42          137.2s     126.6s       0.0s      10.6s       0.0s  
R43          139.0s     125.3s       0.0s      13.7s       0.0s  
R44          133.4s     126.3s       0.0s       7.0s       0.0s  
R45           65.6s      58.5s       0.0s       7.0s       0.0s  
R46           63.1s      56.0s       0.0s       7.0s       0.0s  
R47           69.7s      55.8s       0.0s      13.9s       0.0s  
R48          132.5s     125.4s       0.0s       7.0s       0.0s  
R49           66.4s      56.0s       0.0s      10.3s       0.0s  
R50          133.4s     126.4s       0.0s       7.0s       0.0s  
R51           62.9s      55.8s       0.0s       7.0s       0.0s  
R52           63.0s      56.0s       0.0s       7.0s       0.0s  
R53           66.8s      59.8s       0.0s       7.0s       0.0s  
R54           65.8s      58.8s       0.0s       7.0s       0.0s  
R55           62.8s      55.8s       0.0s       7.0s       0.0s  
R56           62.8s      55.8s       0.0s       7.0s       0.0s  
R57           64.8s      57.8s       0.0s       7.0s       0.0s  
R58           65.4s      58.3s       0.0s       7.0s       0.0s  
R59           62.9s      55.8s       0.0s       7.0s       0.0s  
R60           62.5s      55.5s       0.0s       7.0s       0.0s  
R61           65.0s      57.9s       0.0s       7.0s       0.0s  
R62           63.0s      55.9s       0.0s       7.0s       0.0s  
R63           62.8s      55.7s       0.0s       7.0s       0.0s  
R64           66.2s      59.2s       0.0s       7.0s       0.0s  
R65           65.3s      58.3s       0.0s       7.0s       0.0s  
R66           62.9s      55.8s       0.0s       7.0s       0.0s  
R67           62.9s      55.8s       0.0s       7.0s       0.0s  
R68           65.6s      58.5s       0.0s       7.0s       0.0s  
R69           64.9s      57.9s       0.0s       7.0s       0.0s  
R70           63.3s      56.3s       0.0s       7.0s       0.0s  
R71           63.1s      56.0s       0.0s       7.0s       0.0s  
R72           66.0s      59.0s       0.0s       7.0s       0.0s  
R73           68.5s      58.2s       0.0s      10.3s       0.0s  
R74          133.1s     126.1s       0.0s       7.0s       0.0s  
R75           67.1s      60.0s       0.0s       7.0s       0.0s

📊 PHASE C BREAKDOWN  
\----------------------------------------------------------------------  
  Strip ChannelGates :     0.00s  
  torch.compile()    :    82.94s  
  BN Recalibration   :     0.41s  
  Final Evaluation   :    72.75s  
  Phase C Total      :   156.10s

📊 ALIGNMENT SWEEP  
\----------------------------------------------------------------------  
  Total Alignment Time:    52.41s  
\======================================================================

TIMING (Raw)  
  alignment\_total\_s: 52.41  
  baseline\_eval\_s: 87.96  
  bn\_recalibrate\_s: 0.41  
  eval\_cache\_s: 11.04  
  global\_score\_s\_R1: 374.44  
  global\_score\_s\_R10: 198.37  
  global\_score\_s\_R11: 231.24  
  global\_score\_s\_R12: 229.30  
  global\_score\_s\_R13: 230.70  
  global\_score\_s\_R14: 229.52  
  global\_score\_s\_R15: 196.73  
  global\_score\_s\_R16: 196.10  
  global\_score\_s\_R17: 195.68  
  global\_score\_s\_R18: 194.83  
  global\_score\_s\_R19: 195.82  
  global\_score\_s\_R2: 262.60  
  global\_score\_s\_R20: 193.54  
  global\_score\_s\_R21: 125.72  
  global\_score\_s\_R22: 197.53  
  global\_score\_s\_R23: 194.64  
  global\_score\_s\_R24: 160.06  
  global\_score\_s\_R25: 148.92  
  global\_score\_s\_R26: 124.53  
  global\_score\_s\_R27: 183.06  
  global\_score\_s\_R28: 229.21  
  global\_score\_s\_R29: 194.61  
  global\_score\_s\_R3: 230.92  
  global\_score\_s\_R30: 161.56  
  global\_score\_s\_R31: 127.22  
  global\_score\_s\_R32: 58.62  
  global\_score\_s\_R33: 160.01  
  global\_score\_s\_R34: 125.86  
  global\_score\_s\_R35: 160.78  
  global\_score\_s\_R36: 56.19  
  global\_score\_s\_R37: 127.94  
  global\_score\_s\_R38: 160.09  
  global\_score\_s\_R39: 126.43  
  global\_score\_s\_R4: 232.95  
  global\_score\_s\_R40: 58.02  
  global\_score\_s\_R41: 124.96  
  global\_score\_s\_R42: 126.58  
  global\_score\_s\_R43: 125.27  
  global\_score\_s\_R44: 126.31  
  global\_score\_s\_R45: 58.53  
  global\_score\_s\_R46: 56.04  
  global\_score\_s\_R47: 55.85  
  global\_score\_s\_R48: 125.44  
  global\_score\_s\_R49: 56.02  
  global\_score\_s\_R5: 232.17  
  global\_score\_s\_R50: 126.36  
  global\_score\_s\_R51: 55.82  
  global\_score\_s\_R52: 56.00  
  global\_score\_s\_R53: 59.76  
  global\_score\_s\_R54: 58.76  
  global\_score\_s\_R55: 55.78  
  global\_score\_s\_R56: 55.75  
  global\_score\_s\_R57: 57.81  
  global\_score\_s\_R58: 58.35  
  global\_score\_s\_R59: 55.83  
  global\_score\_s\_R6: 199.78  
  global\_score\_s\_R60: 55.46  
  global\_score\_s\_R61: 57.95  
  global\_score\_s\_R62: 55.94  
  global\_score\_s\_R63: 55.75  
  global\_score\_s\_R64: 59.17  
  global\_score\_s\_R65: 58.28  
  global\_score\_s\_R66: 55.83  
  global\_score\_s\_R67: 55.85  
  global\_score\_s\_R68: 58.53  
  global\_score\_s\_R69: 57.88  
  global\_score\_s\_R7: 163.66  
  global\_score\_s\_R70: 56.27  
  global\_score\_s\_R71: 56.00  
  global\_score\_s\_R72: 59.00  
  global\_score\_s\_R73: 58.15  
  global\_score\_s\_R74: 126.10  
  global\_score\_s\_R75: 60.04  
  global\_score\_s\_R8: 198.37  
  global\_score\_s\_R9: 198.99  
  phaseA\_total\_s: 12277.19  
  phaseB\_total\_s: 0.00  
  phaseC\_compile\_s: 82.94  
  phaseC\_strip\_gates\_s: 0.00  
  post\_eval\_s: 72.75  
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
  recompile\_s\_R34: 0.00  
  recompile\_s\_R36: 0.00  
  recompile\_s\_R37: 0.00  
  recompile\_s\_R38: 0.00  
  recompile\_s\_R4: 0.00  
  recompile\_s\_R40: 0.00  
  recompile\_s\_R41: 0.00  
  recompile\_s\_R42: 0.00  
  recompile\_s\_R43: 0.00  
  recompile\_s\_R47: 0.00  
  recompile\_s\_R49: 0.00  
  recompile\_s\_R5: 0.00  
  recompile\_s\_R6: 0.00  
  recompile\_s\_R7: 0.00  
  recompile\_s\_R73: 0.00  
  recompile\_s\_R8: 0.00  
  recompile\_s\_R9: 0.00  
  round\_total\_s\_R1: 439.45  
  round\_total\_s\_R10: 264.44  
  round\_total\_s\_R11: 297.96  
  round\_total\_s\_R12: 382.01  
  round\_total\_s\_R13: 368.22  
  round\_total\_s\_R14: 292.12  
  round\_total\_s\_R15: 257.48  
  round\_total\_s\_R16: 254.18  
  round\_total\_s\_R17: 253.49  
  round\_total\_s\_R18: 252.44  
  round\_total\_s\_R19: 251.57  
  round\_total\_s\_R2: 425.69  
  round\_total\_s\_R20: 207.80  
  round\_total\_s\_R21: 175.17  
  round\_total\_s\_R22: 255.66  
  round\_total\_s\_R23: 253.22  
  round\_total\_s\_R24: 214.82  
  round\_total\_s\_R25: 203.31  
  round\_total\_s\_R26: 268.08  
  round\_total\_s\_R27: 236.13  
  round\_total\_s\_R28: 287.07  
  round\_total\_s\_R29: 233.03  
  round\_total\_s\_R3: 300.37  
  round\_total\_s\_R30: 173.49  
  round\_total\_s\_R31: 134.33  
  round\_total\_s\_R32: 111.68  
  round\_total\_s\_R33: 183.52  
  round\_total\_s\_R34: 143.72  
  round\_total\_s\_R35: 168.98  
  round\_total\_s\_R36: 67.06  
  round\_total\_s\_R37: 149.15  
  round\_total\_s\_R38: 171.01  
  round\_total\_s\_R39: 133.47  
  round\_total\_s\_R4: 300.59  
  round\_total\_s\_R40: 79.10  
  round\_total\_s\_R41: 138.62  
  round\_total\_s\_R42: 137.23  
  round\_total\_s\_R43: 138.99  
  round\_total\_s\_R44: 133.36  
  round\_total\_s\_R45: 65.59  
  round\_total\_s\_R46: 63.11  
  round\_total\_s\_R47: 69.75  
  round\_total\_s\_R48: 132.49  
  round\_total\_s\_R49: 66.38  
  round\_total\_s\_R5: 301.87  
  round\_total\_s\_R50: 133.39  
  round\_total\_s\_R51: 62.87  
  round\_total\_s\_R52: 63.05  
  round\_total\_s\_R53: 66.81  
  round\_total\_s\_R54: 65.81  
  round\_total\_s\_R55: 62.82  
  round\_total\_s\_R56: 62.80  
  round\_total\_s\_R57: 64.85  
  round\_total\_s\_R58: 65.41  
  round\_total\_s\_R59: 62.86  
  round\_total\_s\_R6: 265.59  
  round\_total\_s\_R60: 62.51  
  round\_total\_s\_R61: 65.01  
  round\_total\_s\_R62: 62.98  
  round\_total\_s\_R63: 62.80  
  round\_total\_s\_R64: 66.23  
  round\_total\_s\_R65: 65.32  
  round\_total\_s\_R66: 62.87  
  round\_total\_s\_R67: 62.90  
  round\_total\_s\_R68: 65.58  
  round\_total\_s\_R69: 64.92  
  round\_total\_s\_R7: 231.94  
  round\_total\_s\_R70: 63.31  
  round\_total\_s\_R71: 63.05  
  round\_total\_s\_R72: 66.04  
  round\_total\_s\_R73: 68.49  
  round\_total\_s\_R74: 133.15  
  round\_total\_s\_R75: 67.10  
  round\_total\_s\_R8: 263.79  
  round\_total\_s\_R9: 265.63  
  selection\_s\_R1: 0.03  
  selection\_s\_R10: 0.02  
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
  selection\_s\_R63: 0.02  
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
  selection\_s\_R8: 0.03  
  selection\_s\_R9: 0.03  
  surgery\_guard\_s\_R1: 64.97  
  surgery\_guard\_s\_R10: 66.04  
  surgery\_guard\_s\_R11: 66.69  
  surgery\_guard\_s\_R12: 65.71  
  surgery\_guard\_s\_R13: 64.18  
  surgery\_guard\_s\_R14: 62.57  
  surgery\_guard\_s\_R15: 60.72  
  surgery\_guard\_s\_R16: 58.06  
  surgery\_guard\_s\_R17: 57.78  
  surgery\_guard\_s\_R18: 57.58  
  surgery\_guard\_s\_R19: 55.73  
  surgery\_guard\_s\_R2: 68.71  
  surgery\_guard\_s\_R20: 14.23  
  surgery\_guard\_s\_R21: 49.43  
  surgery\_guard\_s\_R22: 58.11  
  surgery\_guard\_s\_R23: 58.56  
  surgery\_guard\_s\_R24: 54.74  
  surgery\_guard\_s\_R25: 54.36  
  surgery\_guard\_s\_R26: 58.96  
  surgery\_guard\_s\_R27: 53.05  
  surgery\_guard\_s\_R28: 57.84  
  surgery\_guard\_s\_R29: 38.40  
  surgery\_guard\_s\_R3: 69.42  
  surgery\_guard\_s\_R30: 11.91  
  surgery\_guard\_s\_R31: 7.09  
  surgery\_guard\_s\_R32: 53.03  
  surgery\_guard\_s\_R33: 23.49  
  surgery\_guard\_s\_R34: 17.83  
  surgery\_guard\_s\_R35: 8.17  
  surgery\_guard\_s\_R36: 10.85  
  surgery\_guard\_s\_R37: 21.19  
  surgery\_guard\_s\_R38: 10.89  
  surgery\_guard\_s\_R39: 7.02  
  surgery\_guard\_s\_R4: 67.60  
  surgery\_guard\_s\_R40: 21.05  
  surgery\_guard\_s\_R41: 13.64  
  surgery\_guard\_s\_R42: 10.63  
  surgery\_guard\_s\_R43: 13.70  
  surgery\_guard\_s\_R44: 7.03  
  surgery\_guard\_s\_R45: 7.03  
  surgery\_guard\_s\_R46: 7.04  
  surgery\_guard\_s\_R47: 13.88  
  surgery\_guard\_s\_R48: 7.03  
  surgery\_guard\_s\_R49: 10.34  
  surgery\_guard\_s\_R5: 69.67  
  surgery\_guard\_s\_R50: 7.01  
  surgery\_guard\_s\_R51: 7.03  
  surgery\_guard\_s\_R52: 7.03  
  surgery\_guard\_s\_R53: 7.02  
  surgery\_guard\_s\_R54: 7.02  
  surgery\_guard\_s\_R55: 7.02  
  surgery\_guard\_s\_R56: 7.02  
  surgery\_guard\_s\_R57: 7.01  
  surgery\_guard\_s\_R58: 7.04  
  surgery\_guard\_s\_R59: 7.01  
  surgery\_guard\_s\_R6: 65.79  
  surgery\_guard\_s\_R60: 7.02  
  surgery\_guard\_s\_R61: 7.04  
  surgery\_guard\_s\_R62: 7.02  
  surgery\_guard\_s\_R63: 7.03  
  surgery\_guard\_s\_R64: 7.04  
  surgery\_guard\_s\_R65: 7.02  
  surgery\_guard\_s\_R66: 7.02  
  surgery\_guard\_s\_R67: 7.03  
  surgery\_guard\_s\_R68: 7.03  
  surgery\_guard\_s\_R69: 7.02  
  surgery\_guard\_s\_R7: 68.25  
  surgery\_guard\_s\_R70: 7.02  
  surgery\_guard\_s\_R71: 7.03  
  surgery\_guard\_s\_R72: 7.02  
  surgery\_guard\_s\_R73: 10.31  
  surgery\_guard\_s\_R74: 7.02  
  surgery\_guard\_s\_R75: 7.04  
  surgery\_guard\_s\_R8: 65.40  
  surgery\_guard\_s\_R9: 66.62  
  total\_s: 12600.19

PERF SUMMARY  
Latency per sample             4.427 ms → 3.662 ms (1.21×)  
Optimization overhead (s)      12439.49  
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
  Baseline:      97.93%  
  Post-Pruning:  95.95%  
  Drop:          1.98% (2.0% relative)  
  Status:        ✅ PASS

📊 PER-CLASS ACCURACY  
\--------------------------------------------------------------------------------  
  Class Baseline Post-Pruning Abs Drop Rel Drop Status  
Class 0   98.51%       96.71%    1.80%     1.8%      ✅  
Class 1   97.15%       94.98%    2.17%     2.2%      ✅

📈 SUMMARY STATISTICS  
\--------------------------------------------------------------------------------  
  Max per-class drop:  2.17%  
  Avg per-class drop:  1.99%  
  Classes affected:    2/2

🗜️ MODEL COMPRESSION  
\--------------------------------------------------------------------------------  
  Parameters:      134,277,186 → 106,341,458  
  Reduction:       20.8%  
  Latency:         4.427ms → 3.662ms  
  Speedup:         1.21×

![][image1]  
\================================================================================  
✅ Comparison complete\!  
\================================================================================

[image1]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAnAAAADcCAYAAADwUpwfAAAtVUlEQVR4Xu2dC7SUVf3+UxFUVBS8SxIRaWppGihqkisryiu6vJeZqRmilLf1N3Ohv7y00lAzXWrLS6ZiYlxC07wgZqQGXkARxbgoKv0thbyFBuz/77v977c5z5nDnNnM7H2eeZ/PWp81M+87Z86B75lnP/PO5XzMCSGEEEIIKj6GG4QQQgghRNdGBU4IIYQQggwVOCGEEEIIMlTgRE0+9rGPfk2+/e1vt90hPA8//LBXCNE1CRkmVo+bbrrJLViwADeLTOi3uoXo3r27O/fcc92Pf/xjf75R1CpwXS0cBw4c6G644Qb3pS99yd122224u+GsWLHCK4RoDFYU/ud//sf96le/cv3798fdq2TYsGHu0ksvdeedd55bY401/LZGZdQnPvEJ3JSNlStXus9//vM+63bddVc3bdo0vErDWb58uf++omvQmN9q0SX405/+VJx/5JFH/GllcF177bX+dM6cOW7jjTf2d3rDwnLq1Klu00039Zc//elPu969exePtGoVuBEjRriLLrqouPz444+79dZbz11xxRX+sn2/TTbZxP3oRz/yl/v16+dPR48e/f+/wrlTTjnFbb/99v78kCFD3DrrrOPGjRtX7B80aJDbaKON3B//+EfXp0+fYvtXvvKV4ryx3Xbbtbkc2GyzzdznPve54rIFvC0M9vUWSFtvvbV78803/T77+ez7fOYznymuf8YZZ7iePXu6Z555xl+2I25jx471C0TlEbjNN9/c39bSpUv9ZVuE7PaWLVvmL9t5+7fUuygJUSYsk6ZPn+7Ph/z5zW9+43PhlVde8ZeHDh3qZsyY4dZdd93i6xYtWtQuE4xwG9/4xjf8g1u7Xxpz584t7rPG/fff73r16uUzEHn//ffd4sWL2zwo/MMf/uA22GCDYhtmn/2MRshOy1TLnjXXXNN98MEHbpdddvHXD9gDwR133NHnpVGZWV/96leL84ZlNDJv3jyf7bvttlux7be//a3baqut3KGHHupzyHIs5JH9v9i/1X6OwPe///02+W+zsG2Wv5VH4CyHKwtt3759/W2FgmeZvsMOOxS5LhqPClyLEApDJW+//bY76qij/KMmw0LD+OxnP+tPwx3N7pR77bXXR19UQQi9VRW4kSNH+tsJ17HvFQpauH0LuMrL1Qpc+NkqsSAzbF84wmW3YUERCI+wA9UeaYcw/fDDD93666/vz4eyes4557iddtrJnw9HLe3n+93vfuf+9a9/+Ue4Rvj+PXr08KdW2D75yU8W582nn37aXw5Y2TvhhBP8+fBzhX/7G2+84UuhEKI9lkkPPvigL2RW0BYuXFg8SOzWrZs/tXIUHpQGfvjDH7a7HxqYC9/73veqbsfLley///7+NHx/y9xQlCyXqmVftQK34YYb+vMhl43jjz/en+L3t8IaePfddyv2tL9u5bZ33nmnKFchR20t+PrXv+7Ph58zXP/ll192w4cP9+cDYZ/NIvysocBNmDCh8qpu4sSJxfmQySFPZ86c6a666qpiv2gc7X8DBCXVCpwVEHukdeKJJ/rLO++8s3viiSf8HTP41FNP+Ttl5dE7K0hhvxFOqxU42/fSSy+5I444wpecO+64wz3wwAPFfntEak+DVFKtwIUAMywUK78/lrvZs2e7X//61+6FF15oF+DVQm3bbbctzof9P/3pT/2pFS/7mSv3hZ+vctuYMWPcWmutVVy2r7vllluK86Zhi80vf/lLf94WCSuNhj16NSpv257iFUK0xzLp6quvLu5XdgSoMreMUI4MOzJmR9BrFbiDDz64zW2cfvrpbe6ze+65pz/6ZUetkJB14cGuZYhdDmD2GdUKXDj6Z9iDabvdcEQ+HAkM3HPPPf7ZlPvuu6/NdqNa1n3rW98qzof9Id/s/9TyuHJf5W2E8/bUc+X/kX1dIBQ4K6hWRG+88Ua//Wtf+1pxnfB1J598crHtuOOOK86LxtH+N0DQUnmouvK8HQ7ffffd21yuxO6U4emKSvBOjgXOntKoLH5WUqzE4aNQPAIXbi8cDTPscLthgfree+/58+GpBTwCZ9ij4GoBZmH1n//8p7g8efLk4gicbQ/f057GMGyBCE/Vhtuznz8cgbPSa4SyFa5T+XWhwNn1DTvyeeaZZ/ojcCeddFKbr6sscJULkBDiv2Am/e1vf3NHH320P49Ht5DKXLjsssuKbb///e/9S0WMcL8OWWH32UqsON19993F5Z/85CfFU7eGvVTD7u+DBw/2l+1nqpZ94Yh9eBBq5SdkzyGHHFLkWvi6aplWWaYqsQIZvo8RHpwbdrQuHIELOVX5f4rZbv82K7dGKFthX7UC99Zbb/nL9mDaym+1I3Ah0w1cO0RjaP9bIWiZNWuW23LLLd0WW2zhnn322WK7PSqsfKrRXidh1wmP9jAs7RGoPaLCUME7YXgqIRAK15///Gf/Ootw2Py5557z5c4e2Rn2OhM7vI6vgQvYmxAsICv321OZ9tqO8Aj3zjvvLMoRctBBB/mf7YADDii22b8pPHVs1Cpw9hq4ytfT2dOd9kg9LBrVCtz8+fP9Ux777LNP8XUXXHCB+/jHP97mNXCBjhYgIcoOZpJhD6osV0JWdHT/saf77HVsdl8LR+PCfdseyNrrwez+bdiR/8r7rGWHZZM93VgJFqhw2UqhHYmy18MamH233nqrv73KI3Ahe6x82c9o2RZywX52y53wEg/jZz/7mbv44ouLy5XY6+Is6+wZEMOy3bI2FEujVoGzvA0vFTG+853vtMn/agXOnrmxchqeVjbs/9VuK5RKFbjmowLXJOyIjT3lZkef7FGePS1o2tEvfLrT7kT2NF8oWaNGjSoOrdudxV78b09DXn/99X6/vRC37Oy3335tHn02ksqSJYQQOal84NlosJgKLjS9JmF3jGuuucYf+rdHNJXbkfCifNtnLyY1QoGzF+9WFrjw7qQyY/8v3/3ud3Fzw1CBE0J0BSzrwrv3m0G19UjwsFrTC8MPR0LsyJIdSn7++ef95Xvvvde99tprxfXLyL///W//ui5jjz32aPNaNMT+PyuPztlle5dkwIqFvVbDXjsRblMI0Tws28JTXvaUkWVbeBoK3wEthBApaUiBq/wAwcMPP7zNZ4LZUaiAvabJvkZKKZtpo7Bse/311/35ww47rE22Vb5OSdkmpWy29rE6laxW0tkNGvbCycBpp53mPxnasNd+jR8/vtgXsHfvhHfsCSE+wu5P9o4u+3BR+2BQO+Jqb46oRrjv2al9wChez174bG8WsQ/StNuzF4CXhfB/0wgs28IL4ffee+8i2wx7jSuiXBNCNAvMl+iks1CzoAzhNmnSJP8OHnvK0LC3NNs7UqqhAidEe+wDN60U2Lva7N1lVuDCayHxqXe7Xth3++23+wJnn9pul8NRb3tXmH0+lr0jzz4aYMCAAW1uo1VZ3QJnH4JquRayzd7VZ+/wDp/VZe/Ys3cb4jsVDeWaEKJZYL6sXtJFogInRMdUvm7SsM+y66iU2HYrFwH7czlrr712m8v2Oi5797N95EEZ6Oj/KgUxufaDh89oOYVoBvYxK5aPZRHBfMmSdDEFbv8JB0tyxaqxvy5hn6UX/katlTg7emZH2sLTpKGcHHnkkb6U2Z+pMezPDtnnWe27777F7Rnhg0qPOeaY0ry7VgUuv0I0mvDmyDLxz3/+s82fXMN8yZJ0KnDlVIgUqMDlV4hGU8YCh0fiMF+yJJ0KXDkVIgUqcPkV+cGZsNvVCtzll1+OmxqOCpzsMgqRAhW4/B4w7r2WkhGcCbuVBQ73dcZqDBs2zL/Ry/6yT72owNUBlgHJZ2r6X/OOJDcGFbj8YgFilxGcCbvNKHD2bn7727X2N8QrCa9DriT87e0111zTn1YWuJA5s2fP9qfhuo8++mjVNyN0FhU42WVMDZYByWcMKnD5xQLELiM4E3abUeDso88Me6PAueee6y688EL/uZn25jFjzJgxrnv37v78qaee6l566SWvUa3ALVmypN11P/jgg+J69aICJ7uMqcEyIPmMQQUuv1iA2GUEZ8Lu1BnPublvLvee/MDpdRu+ttIvfvlrbtrzr7qjj/+++82kB92YX93mfnzx5W6DDXu5Wa++4x5+Zp7bpv8Af9111l3XTZw6wx3z3RH+8o8u+nlxO5Y5djpj/j/bXPea34xv9z2DnUEFTnYZU4NlQPIZgwpcfrEAscsIzoTdygLXCnYGFTjZZUwNlgHJZwwqcPnFAsQuIzgTdlXg2udLlqRTgSunqcEyIPmMQQUuv1iA2GUEZ8KuClz7fMmSdCpw5TQ1WAYknzGowOUXCxC7jOBM2FWBa58vWZJOBa6cpgbLgOQzBhW4/GIBYpcRnAm7KnDt8yVL0qnAldPUYBmQfMagApdfLEDsMoIzYbeywH117Lt1iwXKtKxYe+213Wn/Z3S7fXi9atu69+jRbnstn3jp//rTzqACJ7uMqcEyIPmMQQUuv1iA2GUEZ8JuMwrcl79+4Eenww7wTnrkSdfvk5/y2/b80r7uutsnujlvfOAzxT5upPJrv/290z76WfYf7gbvubc74dQz3H2Pz/YfH2LbQ+mz0z9Mm+V2GTzEX95ux53c8COPdSeffLKbPHmyu/766/28Hn/8cTd06NA2ny+nAie7jKnBMiD5jEEFLr9YgNhlBGfCbjMKnP0lhrW7d3cHH/Et161bN7/tM5/d2Z/a5d//6ak2Zeyya29x6/Xs6c/bkTvzhX986AtcuM1qBa7yNBS4wD777OMmTpxYXFaBk13S1GAZkHzGoAKXXyxA7DKCM2G3GQUuHIGrLFj2Ibxh20mjzm6zr9JwBM6sLHDX3/H7Nl+Dp1jg7KjbnDlz/Hn7yw0qcLJLmhosA5LPGFTg8osFiF1GcCbsNrvATZ/3D1/e7v/rHH/Z/gLDQYd/058fdc75bo011mjztR0VuM8P2t0fxcPitqoCZ/To0cPdfvvt7tprry32qcDJLmNqsAxIPmNQgcsvFiB2GcGZsNvq70Jd93/L48EHt10nVeBklzE1WAYknzGowOUXCxC7jOBM2G31AlcNFTjZZUwNlgHJZwwqcPnFAsQuIzgTdh+eXr4C995776nAya5harAMSD5jUIHLLxYgdhnBmbB79Pil7qG/PuePxLWCzz//fE0XLlzYZqaYL1mSTgWunKYGy4DkMwYVuPxiAWKXEZwJuzgTdmPAfMmSdCpw5TQ1WAYknzGowOUXFyt2GcGZsIszYTcGzJcsSacCV05Tg2VA8hmDClx+cbFilxGcCbs4E3ZjwHzJknQqcOU0NVgGJJ8xqMDlFxcrdhnBmbCLM2E3BsyXLEmnAldOU4NlQPIZgwpcfnGxYpcRnAm7OBN2Y8B8yZJ0KnDlNDVYBiSfMajA5RcXK3YZwZmwizNhNwbMlyxJpwJXTlODZUDyGYMKXH5xsWKXEZwJuzgTdmPAfMmSdCpw5TQ1WAYknzGowOUXFyt2GcGZsIszYTcGzJcsSacCV05Tg2VA8hmDClx+cbFilxGcCbs4E3ZjwHzJknQqcOU0NVgGJJ8xqMDlFxcrdhnBmbCLM2E3BsyXhiXd3Xff7caNG+euvPJKf3nixInuwAMPbPN3vAIqcOU0NVgGJJ8xNLrA9enTxy1YsMCtv/76/nKvXr3czJkzXf/+/eGa7QO2M+BC1QriYsUuIzgTdnEm7MaA+dKwpHvxxRfdM88842699VY3b968Yvtpp51WnF+2bJn/ARYtWuSWLFniVqxY0WkPmDBckoszbbYDrvmXJBdn2hkbXeD69evnTzfbbDOfbU8//bS/vPfeexfXqcw2/Hlq+cMpZ7ScB457p6XEmTGIM2EXZ8IuzqszNq3AjR071t1yyy3u5ptvdtOmTSu2H3744cV5FbhyizNttlgGJJ84087Y6ALXt29fN2vWLNe7d2+fba+//rrffthhhxXXUYFrKy5W7OLMGMSZsIszYRfn1RmbVuACAwcOdCtXrvTn7ZtZsUP0FGo5TQ0+HSf5jKHRBe6aa67xpxdffLHPtssuu8xf7tGjR+XVPPXmmoFPFbWC+HQRu4zgTNjFmbAbA+ZLY5Ouk6jAldPUYBmQfMbQ6AJXD/XmmoELVSuIixW7jOBM2MWZsBsD5kuWpFOBK6epwTIg+YxBBS6/uFixywjOhF2cCbsxYL5kSToVuHKaGiwDks8YVODyi4sVu4zgTNjFmbAbA+ZLlqRTgSunqcEyIPmMQQUuv7hYscsIzoRdnAm7MWC+ZEk6FbhymhosA5LPGFTg8ouLFbuM4EzYxZmwGwPmS5akU4Erp6nBMiD5jEEFLr+4WLHLCM6EXZwJuzFgvmRJOhW4cpoaLAOSzxhU4PKLixW7jOBM2MWZsBsD5kuWpFOBK6epwTIg+YxBBS6/uFixywjOhF2cCbsxYL5kSToVuHKaGiwDks8YVODyi4sVu4zgTNjFmbAbA+ZLlqRTgSunqcEyIPmMQQUuv7hYscsIzoRdnAm7MWC+ZEk6FbhymhosA5LPGFTg8ouLFbuM4EzYxZmwGwPmS5akU4Erp6nBMiD5jEEFLr+4WLHLCM6EXZwJuzFgvmRJOhW4cpoaLAOSzxhU4PKLixW7jOBM2MWZsBsD5kuWpFOBK6epwTIg+YxBBS6/uFixywjOhF2cCbsxYL5kSToVuHKaGiwDks8YVODyi4sVu4zgTNjFmbAbA+ZLlqRTgSunqcEyIPmMQQUuv7hYscsIzoRdnAm7MWC+ZEk6FbhymhosA5LPGFTg8ouLFbuM4EzYxZmwGwPmS5akU4Erp6nBMiD5jEEFLr+4WLHLCM6EXZwJuzFgvmRJOhW4cpoaLAOSzxhU4PKLixW7jOBM2MWZsBsD5kuWpFOBK6epwTIg+YxBBS6/uFixywjOhF2cCbsxYL5kSToVuHKaGiwDks8YVODyi4sVu4zgTNjFmbAbA+ZLlqRTgSunqcEyIPmMQQUuv7hYscsIzoRdnAm7MWC+ZEk6FbhymhosA5LPGFTg8ouLFbuM4EzYxZmwGwPmS5akU4Erp6nBMiD5jEEFLr+4WLHLCM6EXZwJuzFgvmRJOhW4cpoaLAOSzxhU4PKLixW7jOBM2MWZsBsD5kuWpFOBK6epwTIg+YxBBS6/uFixywjOhF2cCbsxYL5kSToVuHKaGiwDks8YVODyi4sVu4zgTNjFmbAbA+ZLlqRTgSunqcEyIPmMQQUuv7hYscsIzoRdnAm7MWC+ZEk6FbhymhosA5LPGFTg8ouLFbuM4EzYxZmwGwPmS5akU4Erp6nBMiD5jEEFLr+4WLHLCM6EXZwJuzFgvmRJOhW4cpoaLAOSzxhU4PKLixW7jOBM2MWZsBsD5kuWpFOBK6epwTIg+YxBBS6/uFixywjOhF2cCbsxYL5UTbopU6a4448/3p166qnulVdewd1VOeaYY9w666zjpk+f7i9vscUW7stf/jJc6yNU4MpparAMSD5jWFWBW7FihbvgggvckUce2else/XVV13v3r3djjvu6C+fd955Puvmzp0L12wfsJ0BF6pWEBcrdhnBmbCLM2E3BsyXdkl32GGHuQ8//LC4vHDhQnf99ddXXKM2K1eu9KdLly51Y8eOhb0qcGU1NVgGJJ8xdFTg+vbt6+65557ismVbv379/nuFDthrr72K85Ztl156qT/fo0ePYnug3lwzcKFqBXGxYpcRnAm7OBN2Y8B8qZ50EZxzzjnuuuuuczfffLObNm1asf3www8vzo8ePdqHq2mPXhcvXtxpR0wYKcnFmTbb/W+YL8nFmXbGjgpcLFbUnnrqKX/UzbLt9ddf99vtwW6gMtvw56nlT+6/qOUccdfClhJnxiDOhF2cCbs4r85Ys8CNHz/enw4YMMCfzpkzp3J3TYYMGVIcgbNvpiNwMpgaPJoj+YyhMwVu+fLlnc62cATuBz/4gc+2yy67zF/WEbiOxaMN7DKCM2EXZ8JuDJgvVZNu4MCBbsmSJW6XXXZxI0aMwN1VsdeHbLfddsXlzTffXK+Bk21MDZYByWcMqypwd9xxh/vFL37hTj/99E5n2+TJk31ZCy8lsdfA2eUXX3wRrtk+YDsDLlStIC5W7DKCM2EXZ8JuDJgvHSbdI4884s4880zc3BBU4MpparAMSD5jWFWBC4Q3JDSaenPNwIWqFcTFil1GcCbs4kzYjQHzpV3SDR061N17773ugAMO8Je/+MUvwjVWHxW4cpoaLAOSzxhWVeCOOOII/1So0axsqxdcqFpBXKzYZQRnwi7OhN0YMF/aJZ29M2v77bd3r732Gu5qGCpw5TQ1WAYknzGsqsAdeuih7uijj8bNDaPeXDNwoWoFcbFilxGcCbs4E3ZjwHzpOOkqePfdd3HTaqECV05Tg2VA8hlDRwWu0TlWjXpzzcCFqhXExYpdRnAm7OJM2I0B86Vd0h1yyCFu8ODB7sILL3Tnnnuu/0Bee8dWI1GBK6epwTIg+YyhowL3wgsv+Dcf2JsX7J2klm1XX301Xm21qDfXDFyoWkFcrNhlBGfCLs6E3RgwX6onXZNRgSunqcEyIPmMoaMCl4J6c83AhaoVxMWKXUZwJuziTNiNAfMlS9KpwJXT1GAZkHzGoAKXX1ys2GUEZ8IuzoTdGDBfsiSdClw5TQ2WAclnDCpw+cXFil1GcCbs4kzYjQHzpWrSXX755W6ttdaq+lcUGoEKXDlNDZYByWcMtQrcTjvt5Pbdd1/c3BDqzTUDF6pWEBcrdhnBmbCLM2E3BsyXVSad/VF7e9HvDTfcgLtWCxW4cpoaLAOSzxhqFbiAZZuVufCn/xpBvblm4ELVCuJixS4jOBN2cSbsxoD5UjXpnnzySdenTx93xhln+MvPPvssXGP1UIErp6nBMiD5jKFWgRs5cqTbdNNNi8v2R+obRb25ZuBC1QriYsUuIzgTdnEm7MaA+VI16f76178W5x9//PGKPY1BBa6cpgbLgOQzhloFLmRas7KtXnChagVxsWKXEZwJuzgTdmPAfKmadD179izOz58/v2JPY1CBK6epwTIg+YyhVoGbN2+eP21WttULLlStIC5W7DKCM2EXZ8JuDJgvVZPuyCOPdEuXLvXn7W+jNhoVuHKaGiwDks8YahW4kGnNyrZ6wYWqFcTFil1GcCbs4kzYjQHzpcOku+666/xr4OyNDI1GBa6cpgbLgOQzhloFzv6klv01hmZlW73gQtUK4mLFLiM4E3ZxJuzGgPnSYdLNnj3bTZo0ydtoVODKaWqwDEg+Y6hV4Ix77723adlWL7hQtYK4WLHLCM6EXZwJuzFgvlRNOnsHqmF/O/Chhx6CvauPClw5TQ2WAclnDLUK3MyZM92GG27YtGyrF1yoWkFcrNhlBGfCLs6E3RgwX6om3V577eVPhw0b5o499ljYu/qowJXT1GAZkHzGUKvATZgwwR111FFNy7Z6wYWqFcTFil1GcCbs4kzYjQHzZdVJ97808kMuAypw5TQ1WAYknzHUKnCBZmVbveBC1QriYsUuIzgTdnEm7MaA+VI16fr374+bGooKXDlNDZYByWcMtQrcM888g5saRr25ZuBC1QriYsUuIzgTdnEm7MaA+VI16c4///w2NhoVuHKaGiwDks8YahW4ZmdbveBC1QriYsUuIzgTdnEm7MaA+bLqpGsSKnDlNDVYBiSfMdQqcM2k3lwzcKFqBXGxYpcRnAm7OBN2Y8B8qZp0EydO9I4bN85tvfXWuHu1UYErp6nBMiD5jKFWgQv51qxsqxdcqFpBXKzYZQRnwi7OhN0YMF9WnXTuv392ppGowJXT1GAZkHzGUKvABZqVbfWCC1UriIsVu4zgTNjFmbAbA+ZL1aS76aab3M033+xuueUW99Zbb+Hu1UYFrpymBsuA5DOGWgXOss1sVrbVCy5UrSAuVuwygjNhF2fCbgyYL1WT7sYbbyzO33nnnRV7GoMKXDlNDZYByWcMtQpcyLRmZVu94ELVCuJixS4jOBN2cSbsxoD5UjXpevToUZxfsGDBf3c0CBW4cpoaLAOSzxhqFbiQac3KtnrBhaoVxMWKXUZwJuziTNiNAfOlatKdffbZbsqUKW758uWuX79+uHu1UYErp6nBMiD5jKFWgbNMa2a21QsuVK0gLlbsMoIzYRdnwm4MmC8dJt3cuXPd5MmTcXNDUIErp6nBMiD5jKFWgTOa8fSpUW+uGbhQtYK4WLHLCM6EXZwJuzFgvlRNuk022aQ4P2vWrIo9jUEFrpymBsuA5DOGWgUuZFqzsq1ecKFqBXGxYpcRnAm7OBN2Y8B8qZp0gwYNKs6PHj36vzsahApcOU0NlgHJZwy1CtwFF1zgT5uVbfWCC1UriIsVu4zgTNjFmbAbA+ZLh0m3xx57uD59+ripU6firg655JJL3KhRo/z53r17u0MOOQSu8REqcOU0NVgGJJ8x1Cpwd999t1tvvfXqyjYj3O6IESNcz5493d///ne4RvuA7Qy4ULWCuFixywjOhF2cCbsxYL6sMunefvvtNkfjVsU777zjHnjgAV/gli5d6rfNmTPHPfbYY3BNFbiymhosA5LPGGoVuEBns80YOHCgGzp0qM82+ws1RrXvU2+uGbhQtYK4WLHLCM6EXZwJuzFgvrRLoP33398dddRR/l1a3bp1w90dMnPmTH9qBe62224rtts7WgP2lIWFnmlvkli8eHGnHTFhpCQXZ9ps979hviQXZ9oZqxWrwIYbbuiPwNXDZptt5k+twFVmG77UJGQb/jy1/Mn9F7WcI+5a2FLizBjEmbCLM2EX59UZaxY4O2K2wQYbuKuuuqquAvfss896v/nNbxZH4F544QUdgZOFqcGjOZLPGFZV4E444QQ3ePBg949//AN3dUjIti984Qs+2+666y6/vdr3qTfXDDzS0Ari0QZ2GcGZsIszYTcGzJf2CVTBWWed5dZZZx3cvErCa+A23nhjN3z4cNj7ESpw5TQ1WAYknzFUK1aIPbisN9vsCJxhr4Gz19DZI2Kk3lwzcKFqBXGxYpcRnAm7OBN2Y8B8qZ10TUAFrpymBsuA5DOGzhS4ZlFvrhm4ULWCuFixywjOhF2cCbsxYL5kSToVuHKaGiwDks8YVODyi4sVu4zgTNjFmbAbA+ZLlqRTgSunqcEyIPmMQQUuv7hYscsIzoRdnAm7MWC+ZEk6FbhymhosA5LPGFTg8ouLFbuM4EzYxZmwGwPmS5akU4Erp6nBMiD5jEEFLr+4WLHLCM6EXZwJuzFgvmRJOhW4cpoaLAOSzxhU4PKLixW7jOBM2MWZsBsD5kuWpFOBK6epwTIg+YxBBS6/uFixywjOhF2cCbsxYL5kSToVuHKaGiwDks8YVODyi4sVu4zgTNjFmbAbA+ZLlqRTgSunqcEyIPmMQQUuv7hYscsIzoRdnAm7MWC+ZEk6FbhymhosA5LPGFTg8ouLFbuM4EzYxZmwGwPmS5akU4Erp6nBMiD5jEEFLr+4WLHLCM6EXZwJuzFgvmRJOhW4cpoaLAOSzxhU4PKLixW7jOBM2MWZsBsD5kuWpFOBK6epwTIg+YxBBS6/uFixywjOhF2cCbsxYL5kSToVuHKaGiwDks8YVODyi4sVu4zgTNjFmbAbA+ZLlqRTgSunqcEyIPmMQQUuv7hYscsIzoRdnAm7MWC+ZEk6FbhymhosA5LPGFTg8ouLFbuM4EzYxZmwGwPmS5akU4Erp6nBMiD5jEEFLr+4WLHLCM6EXZwJuzFgvmRJOhW4cpoaLAOSzxhU4PKLixW7jOBM2MWZsBsD5kuWpFOBK6epwTIg+YxBBS6/uFixywjOhF2cCbsxYL5kSToVuHKaGiwDks8YVODyi4sVu4zgTNjFmbAbA+ZLlqRTgSunqcEyIPmMQQUuv7hYscsIzoRdnAm7MWC+ZEk6FbhymhosA5LPGFTg8ouLFbuM4EzYxZmwGwPmS5akU4Erp6nBMiD5jEEFLr+4WLHLCM6EXZwJuzFgvmRJOhW4cpoaLAOSzxhU4PKLixW7jOBM2MWZsBsD5kuWpFOBK6epwTIg+YxBBS6/uFixywjOhF2cCbsxYL5kSToVuHKaGiwDks8YVODyi4sVu4zgTNjFmbAbA+ZLlqRTgSunqcEyIPmMQQUuv7hYscsIzoRdnAm7MWC+ZEk6FbhymhosA5LPGFTg8ouLFbuM4EzYxZmwGwPmS5akU4Erp6nBMiD5jEEFLr+4WLHLCM6EXZwJuzFgvmRJOhW4cpoaLAOSzxhU4PKLixW7jOBM2MWZsBsD5kuWpFOBK6epwTIg+YxBBS6/uFixywjOhF2cCbsxYL5kSToVuHKaGiwDks8YVODyi4sVu4zgTNjFmbAbA+ZLQ5PujTfecI888ohbunSpvzxnzhz32GOPwbVU4MpqarAMSD5jaFaBs9u1bBs3blxxGak31wxcqFpBXKzYZQRnwi7OhN0YMF/aJ9BqsN9++/nT2267rdh29tlnF+eXLVvmf4BFixa5JUuWuBUrVnTaAyYMl+TiTJvtgGv+JcnFmXbGasVqdbHb3XPPPdtk26BBg4rzldmGP08tfzjljJbzwHHvtJQ4MwZxJuziTNjFeXXGphW4U045xc2fP9+ff+ihh4rtY8aMKc6rwJVbnGmzxTIg+cSZdsZmFLi+ffv6U8s2yy5jm222KfarwLUVFyt2cWYM4kzYxZmwi/PqjE0rcFOnTnWLFy9277//vr88ZcoUN2TIELjWR+gp1HKaGnw6TvIZQ6MLXK9evXy2mYYVtxkzZlTNt3pzzcCnilpBfLqIXUZwJuziTNiNAfOlsUnXSVTgymlqsAxIPmNodIGrh3pzzcCFqhXExYpdRnAm7OJM2I0B8yVL0qnAldPUYBmQfMagApdfXKzYZQRnwi7OhN0YMF+yJJ0KXDlNDZYByWcMKnD5xcWKXUZwJuziTNiNAfMlS9KpwJXT1GAZkHzGoAKXX1ys2GUEZ8IuzoTdGDBfsiSdClw5TQ2WAclnDCpw+cXFil1GcCbs4kzYjQHzJUvSqcCV09RgGZB8xqACl19crNhlBGfCLs6E3RgwX7IknQpcOU0NlgHJZwwqcPnFxYpdRnAm7OJM2I0B8yVL0qnAldPUYBmQfMagApdfXKzYZQRnwi7OhN0YMF+yJJ0KXDlNDZYByWcMKnD5xcWKXUZwJuziTNiNAfMlS9KpwJXT1GAZkHzGoAKXX1ys2GUEZ8IuzoTdGDBfsiSdClw5TQ2WAclnDCpw+cXFil1GcCbs4kzYjQHzJUvSqcCV09RgGZB8xqACl19crNhlBGfCLs6E3RgwX7IknQpcOU0NlgHJZwwqcPnFxYpdRnAm7OJM2I0B8yVL0qnAldPUYBmQfMagApdfXKzYZQRnwi7OhN0YMF+yJJ0KXDlNDZYByWcMKnD5xcWKXUZwJuziTNiNAfMlS9KpwJXT1GAZkHzGoAKXX1ys2GUEZ8IuzoTdGDBfsiSdClw5TQ2WAclnDCpw+cXFil1GcCbs4kzYjQHzJUvSqcCV09RgGZB8xqACl19crNhlBGfCLs6E3RgwX7IknQpcOU0NlgHJZwwqcPnFxYpdRnAm7OJM2I0B8yVL0qnAldPUYBmQfMagApdfXKzYZQRnwi7OhN0YMF+yJJ0KXDlNDZYByWcMKnD5xcWKXUZwJuziTNiNAfMlS9KpwJXT1GAZkHzGoAKXX1ys2GUEZ8IuzoTdGDBfsiSdClw5TQ2WAclnDCpw+cXFil1GcCbs4kzYjQHzJUvSqcCV09RgGZB8xqACl19crNhlBGfCLs6E3RgwX7IknQpcOU0NlgHJZwwqcPnFxYpdRnAm7OJM2I0B8yVL0qnAldPUYBmQfMagApdfXKzYZQRnwi7OhN0YMF+yJJ0KXDlNDZYByWcMKnD5xcWKXUZwJuziTNiNAfMlS9KpwJXT1GAZkHzGoAKXX1ys2GUEZ8IuzoTdGDBfsiSdClw5TQ2WAclnDCpw+cXFil1GcCbs4kzYjQHzJUvSqcCV09RgGZB8xqACl19crNhlBGfCLs6E3RgwX7IknQpcOU0NlgHJZwwqcPnFxYpdRnAm7OJM2I0B8yVL0qnAldPUYBmQfMagApdfXKzYZQRnwi7OhN0YMF+alnTdu3d3s2fPdhtttBHuUoErqanBMiD5jKHZBe6OO+5wN954ozvxxBNxV925ZuBC1QriYsUuIzgTdnEm7MaA+dK0pJswYYI/PfbYY2GPClxZTQ2WAclnDM0ucGuttRZuKqg31wxcqFpBXKzYZQRnwi7OhN0YMF+alnR/+ctf/OlZZ51VbBs9erQPVymlbKbNpNrtK9uklM120aJFbXKnfRI1iJEjR/rTrbfeGvaIasQclRTlRr8zeRg8eLA/XbFiBewRhn4vRaPR71R1mlbgRH0sW7bMK0Rn0e+M6Iro91I0Gv1OVUcFTgghhBCCDBW4Lsjll1/un+8WolHstNNOuEkIIQQxaglNYtiwYW7x4sVuv/32w101sQInWhf73Vi4cKFbY401cFcbqpV4++iKefPmtdn3wQcfVFxDiPQsWLDA3XXXXe65555z2267rTv55JPdjBkz3B577IFXFaLTbLXVVu7FF190P//5z/3lSy65pGoulhX9TzQJ+6iBnj17ui233LLN9l133dVtsMEGbbYF1lxzTX9aeQQOT0866SR/+uijj/pTwcdBBx3kVq5c6Xr06FHMdd111/Wn559/fnG9akE1atQot3z5cr9v6NChxXb8PcHTcATOvtY44ogj3Jw5c9z06dPdSy+9pAcNYrXA31X7HFBj0KBBbbYL0VmeeOIJN378eNzc7netzOh/oknYIm3YgmkfqXLhhRe6uXPnul69evntY8aMKULOFtCgsaoCd+qpp7a5ruBj3333dS+//LI/361bN3+68847+9NXXnnFDR8+3J8PM3/77beLeR933HHu1Vdf9edjClzAvnbixInFOylV4MTqgEeTw+/dNtts02a7EJ3lzTffdBdffDFuVoGrQP8TTSI8hTpixAg3adIkN3bsWHfllVf6AnfKKaf4p9AGDBjgr2uXrdzZqbGqAmdHap5++mm/+ApOQrkP5+1o6qc+9Sl/+b777nNPPvmkP2+L4htvvFFc17AjcIHKArf77ru7qVOntvt9WVWBM3bZZRe3zz77uCuuuKLNfiHqwZ7Wt6dQn3/+ebfddtsVT6EOGTIErypEp9liiy382mhrp2Frn2WalTuhAidE6bEPh3zwwQdxsxBCiC6MCpwQJWaHHXZwBx+c/s+cCSGEWD1U4IQQQgghyFCBE0IIIYQgQwVOCCGESITeRSkahX6ThBBCiCaBH3KsAicahX6ThBBCiCaBhQ0vV/tw98oP9BaiI1TghBBCiCZR7UOOa324u32g99prr135ZUK0QwVOCCGEaBL4IcdW4Gp9uLt9oPduu+0GtyREW1TghBBCCCHIUIETQgghhCBDBU4IIYQQggwVOCGEEEIIMlTghBBCCCHIUIETQgghhCDj/wEtso5tvuQ9FQAAAABJRU5ErkJggg==>