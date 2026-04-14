# Logs per round 

**Streaming output truncated to the last 5000 lines.**  
\[surgery\] Resized ChannelGate mask: 403 channels at features.16  
\[surgery\] Terminal: kept=403/404 channels; lin1: 404×7×7=19796 → 403×7×7=19747  
\[surgery\] Resized ChannelGate mask: 318 channels at features.12  
  \> Chunk 10/14: PASSED. Acc: 0.9347 (Δ: \-0.0008)  
  \> Chunk 11/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 401 channels at features.16  
\[surgery\] Terminal: kept=401/403 channels; lin1: 403×7×7=19747 → 401×7×7=19649  
  \> Chunk 11/14: PASSED. Acc: 0.9343 (Δ: \-0.0005)  
  \> Chunk 12/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 399 channels at features.16  
\[surgery\] Terminal: kept=399/401 channels; lin1: 401×7×7=19649 → 399×7×7=19551  
  \> Chunk 12/14: PASSED. Acc: 0.9347 (Δ: \+0.0005)  
  \> Chunk 13/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 397 channels at features.16  
\[surgery\] Terminal: kept=397/399 channels; lin1: 399×7×7=19551 → 397×7×7=19453  
  \> Chunk 13/14: PASSED. Acc: 0.9345 (Δ: \-0.0002)  
  \> Chunk 14/14: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 395 channels at features.16  
\[surgery\] Terminal: kept=395/397 channels; lin1: 397×7×7=19453 → 395×7×7=19355  
  \> Chunk 14/14: PASSED. Acc: 0.9340 (Δ: \-0.0005)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 10 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             404 → 395               −9          2.23%     9         160     
features.12             337 → 318               −19         5.64%     19        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             117           117           
features.12             194           194           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 10...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 11 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 19.0% (7.53GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 713/713 candidates from whitelist layers.  
  \[Budget\] H\_global=513, pct=5.0%, pace=26, budget=26 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 178 (25.0% of 713). Stage 2 (Benefit): Picking 26 from this list.  
  \[Prune\] features.12 filter 282: score=0.157974, benefit=2178584.250000  
  \[Prune\] features.12 filter 53: score=0.202227, benefit=2178584.250000  
  \[Prune\] features.12 filter 103: score=0.205799, benefit=2178584.250000  
  \[Prune\] features.12 filter 55: score=0.207879, benefit=2178584.250000  
  \[Prune\] features.12 filter 89: score=0.228042, benefit=2178584.250000  
  \[Prune\] features.12 filter 198: score=0.229554, benefit=2178584.250000  
  \[Prune\] features.12 filter 150: score=0.230531, benefit=2178584.250000  
  \[Prune\] features.12 filter 236: score=0.237416, benefit=2178584.250000  
  \[Prune\] features.12 filter 144: score=0.242395, benefit=2178584.250000  
  \[Prune\] features.12 filter 102: score=0.243857, benefit=2178584.250000  
\[Global\] Round 11: Budget 26 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 316 channels at features.12  
  \> Chunk 1/13: PASSED. Acc: 0.9330 (Δ: \-0.0010)  
  \> Chunk 2/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 314 channels at features.12  
  \> Chunk 2/13: PASSED. Acc: 0.9333 (Δ: \+0.0002)  
  \> Chunk 3/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 312 channels at features.12  
  \> Chunk 3/13: PASSED. Acc: 0.9327 (Δ: \-0.0005)  
  \> Chunk 4/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 310 channels at features.12  
  \> Chunk 4/13: PASSED. Acc: 0.9330 (Δ: \+0.0003)  
  \> Chunk 5/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 308 channels at features.12  
  \> Chunk 5/13: PASSED. Acc: 0.9337 (Δ: \+0.0007)  
  \> Chunk 6/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 306 channels at features.12  
  \> Chunk 6/13: PASSED. Acc: 0.9333 (Δ: \-0.0005)  
  \> Chunk 7/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 304 channels at features.12  
  \> Chunk 7/13: PASSED. Acc: 0.9335 (Δ: \+0.0002)  
  \> Chunk 8/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 302 channels at features.12  
  \> Chunk 8/13: PASSED. Acc: 0.9333 (Δ: \-0.0002)  
  \> Chunk 9/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 300 channels at features.12  
  \> Chunk 9/13: PASSED. Acc: 0.9335 (Δ: \+0.0002)  
  \> Chunk 10/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 393 channels at features.16  
\[surgery\] Terminal: kept=393/395 channels; lin1: 395×7×7=19355 → 393×7×7=19257  
  \> Chunk 10/13: PASSED. Acc: 0.9343 (Δ: \+0.0008)  
  \> Chunk 11/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 391 channels at features.16  
\[surgery\] Terminal: kept=391/393 channels; lin1: 393×7×7=19257 → 391×7×7=19159  
  \> Chunk 11/13: PASSED. Acc: 0.9343 (Δ: \+0.0000)  
  \> Chunk 12/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 389 channels at features.16  
\[surgery\] Terminal: kept=389/391 channels; lin1: 391×7×7=19159 → 389×7×7=19061  
  \> Chunk 12/13: PASSED. Acc: 0.9343 (Δ: \+0.0000)  
  \> Chunk 13/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 387 channels at features.16  
\[surgery\] Terminal: kept=387/389 channels; lin1: 389×7×7=19061 → 387×7×7=18963  
  \> Chunk 13/13: PASSED. Acc: 0.9343 (Δ: \+0.0000)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 11 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             395 → 387               −8          2.03%     8         160     
features.12             318 → 300               −18         5.66%     18        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             125           125           
features.12             212           212           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 11...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 12 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 19.0% (7.53GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 687/687 candidates from whitelist layers.  
  \[Budget\] H\_global=487, pct=5.0%, pace=25, budget=25 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 171 (25.0% of 687). Stage 2 (Benefit): Picking 25 from this list.  
  \[Prune\] features.12 filter 98: score=0.207700, benefit=2174703.250000  
  \[Prune\] features.12 filter 54: score=0.207879, benefit=2174703.250000  
  \[Prune\] features.12 filter 141: score=0.230437, benefit=2174703.250000  
  \[Prune\] features.12 filter 188: score=0.230987, benefit=2174703.250000  
  \[Prune\] features.12 filter 223: score=0.239012, benefit=2174703.250000  
  \[Prune\] features.12 filter 136: score=0.242884, benefit=2174703.250000  
  \[Prune\] features.12 filter 97: score=0.244512, benefit=2174703.250000  
  \[Prune\] features.12 filter 209: score=0.246961, benefit=2174703.250000  
  \[Prune\] features.12 filter 84: score=0.251076, benefit=2174703.250000  
  \[Prune\] features.12 filter 267: score=0.251086, benefit=2174703.250000  
\[Global\] Round 12: Budget 25 filters in 13 chunks of \~2.  
  \> Chunk 1/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 298 channels at features.12  
  \> Chunk 1/13: PASSED. Acc: 0.9337 (Δ: \-0.0005)  
  \> Chunk 2/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 296 channels at features.12  
  \> Chunk 2/13: PASSED. Acc: 0.9340 (Δ: \+0.0003)  
  \> Chunk 3/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 294 channels at features.12  
  \> Chunk 3/13: PASSED. Acc: 0.9325 (Δ: \-0.0015)  
  \> Chunk 4/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 292 channels at features.12  
  \> Chunk 4/13: PASSED. Acc: 0.9315 (Δ: \-0.0010)  
  \> Chunk 5/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 290 channels at features.12  
  \> Chunk 5/13: PASSED. Acc: 0.9317 (Δ: \+0.0002)  
  \> Chunk 6/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 288 channels at features.12  
  \> Chunk 6/13: PASSED. Acc: 0.9327 (Δ: \+0.0010)  
  \> Chunk 7/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 286 channels at features.12  
  \> Chunk 7/13: PASSED. Acc: 0.9333 (Δ: \+0.0005)  
  \> Chunk 8/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 284 channels at features.12  
  \> Chunk 8/13: PASSED. Acc: 0.9307 (Δ: \-0.0025)  
  \> Chunk 9/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 282 channels at features.12  
  \> Chunk 9/13: PASSED. Acc: 0.9315 (Δ: \+0.0008)  
  \> Chunk 10/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 280 channels at features.12  
  \> Chunk 10/13: PASSED. Acc: 0.9330 (Δ: \+0.0015)  
  \> Chunk 11/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 278 channels at features.12  
  \> Chunk 11/13: PASSED. Acc: 0.9320 (Δ: \-0.0010)  
  \> Chunk 12/13: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 276 channels at features.12  
  \> Chunk 12/13: PASSED. Acc: 0.9323 (Δ: \+0.0002)  
  \> Chunk 13/13: Proposing 1 filters...  
\[surgery\] Resized ChannelGate mask: 275 channels at features.12  
  \> Chunk 13/13: PASSED. Acc: 0.9310 (Δ: \-0.0012)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 12 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             387 → 387               −0          0.00%     0         160     
features.12             300 → 275               −25         8.33%     25        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             125           125           
features.12             237           237           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Plateau\] Deferred commit: recompiling once for all plateaus hit this round...  
  \[Plateau\] Recompilation complete. Saved 12 redundant recompiles.  
  \[Recompile\] Deferred recompilation after round 12...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 13 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 19.0% (7.52GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 662/662 candidates from whitelist layers.  
  \[Budget\] H\_global=462, pct=5.0%, pace=24, budget=24 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 165 (25.0% of 662). Stage 2 (Benefit): Picking 24 from this list.  
  \[Prune\] features.12 filter 129: score=0.205976, benefit=2174703.250000  
  \[Prune\] features.12 filter 175: score=0.206984, benefit=2174703.250000  
  \[Prune\] features.12 filter 125: score=0.218531, benefit=2174703.250000  
  \[Prune\] features.12 filter 91: score=0.220723, benefit=2174703.250000  
  \[Prune\] features.12 filter 194: score=0.224246, benefit=2174703.250000  
  \[Prune\] features.12 filter 245: score=0.225623, benefit=2174703.250000  
  \[Prune\] features.12 filter 195: score=0.229128, benefit=2174703.250000  
  \[Prune\] features.12 filter 79: score=0.230137, benefit=2174703.250000  
  \[Prune\] features.12 filter 216: score=0.234650, benefit=2174703.250000  
  \[Prune\] features.12 filter 96: score=0.236562, benefit=2174703.250000  
\[Global\] Round 13: Budget 24 filters in 12 chunks of \~2.  
  \> Chunk 1/12: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 273 channels at features.12  
  \> Chunk 1/12: PASSED. Acc: 0.9315 (Δ: \+0.0005)  
  \> Chunk 2/12: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 271 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0110 \< threshold 0.0170 ✓  
       \- Per-class drop: 0.0359 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 2/12: PASSED. Acc: 0.9305 (Δ: \-0.0010)  
  \> Chunk 3/12: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 269 channels at features.12  
  \> Chunk 3/12: PASSED. Acc: 0.9295 (Δ: \-0.0010)  
  \> Chunk 4/12: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 267 channels at features.12  
  \> Chunk 4/12: PASSED. Acc: 0.9295 (Δ: \+0.0000)  
  \> Chunk 5/12: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 265 channels at features.12  
  \> Chunk 5/12: PASSED. Acc: 0.9300 (Δ: \+0.0005)  
  \> Chunk 6/12: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 263 channels at features.12  
  \> Chunk 6/12: PASSED. Acc: 0.9310 (Δ: \+0.0010)  
  \> Chunk 7/12: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 261 channels at features.12  
  \> Chunk 7/12: PASSED. Acc: 0.9313 (Δ: \+0.0002)  
  \> Chunk 8/12: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 259 channels at features.12  
  \> Chunk 8/12: PASSED. Acc: 0.9313 (Δ: \+0.0000)  
  \> Chunk 9/12: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 257 channels at features.12  
  \> Chunk 9/12: PASSED. Acc: 0.9297 (Δ: \-0.0015)  
  \> Chunk 10/12: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 255 channels at features.12  
  \> Chunk 10/12: PASSED. Acc: 0.9293 (Δ: \-0.0005)  
  \> Chunk 11/12: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 253 channels at features.12  
  \> Chunk 11/12: PASSED. Acc: 0.9287 (Δ: \-0.0005)  
  \> Chunk 12/12: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 386 channels at features.16  
\[surgery\] Terminal: kept=386/387 channels; lin1: 387×7×7=18963 → 386×7×7=18914  
\[surgery\] Resized ChannelGate mask: 252 channels at features.12  
  \> Chunk 12/12: PASSED. Acc: 0.9285 (Δ: \-0.0002)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 13 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             387 → 386               −1          0.26%     1         160     
features.12             275 → 252               −23         8.36%     23        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             126           126           
features.12             260           260           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 13...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 14 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 19.0% (7.52GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 638/638 candidates from whitelist layers.  
  \[Budget\] H\_global=438, pct=5.0%, pace=22, budget=22 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 159 (25.0% of 638). Stage 2 (Benefit): Picking 22 from this list.  
  \[Prune\] features.12 filter 225: score=0.180631, benefit=2174218.250000  
  \[Prune\] features.12 filter 178: score=0.184424, benefit=2174218.250000  
  \[Prune\] features.12 filter 179: score=0.189634, benefit=2174218.250000  
  \[Prune\] features.12 filter 198: score=0.194394, benefit=2174218.250000  
  \[Prune\] features.12 filter 155: score=0.222376, benefit=2174218.250000  
  \[Prune\] features.12 filter 84: score=0.227763, benefit=2174218.250000  
  \[Prune\] features.12 filter 86: score=0.232461, benefit=2174218.250000  
  \[Prune\] features.12 filter 66: score=0.234591, benefit=2174218.250000  
  \[Prune\] features.12 filter 194: score=0.238947, benefit=2174218.250000  
  \[Prune\] features.12 filter 218: score=0.243941, benefit=2174218.250000  
\[Global\] Round 14: Budget 22 filters in 11 chunks of \~2.  
  \> Chunk 1/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 250 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0130 \< threshold 0.0170 ✓  
       \- Per-class drop: 0.0439 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/11: PASSED. Acc: 0.9285 (Δ: \+0.0000)  
  \> Chunk 2/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 248 channels at features.12  
  \> Chunk 2/11: PASSED. Acc: 0.9287 (Δ: \+0.0002)  
  \> Chunk 3/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 246 channels at features.12  
  \> Chunk 3/11: PASSED. Acc: 0.9295 (Δ: \+0.0008)  
  \> Chunk 4/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 244 channels at features.12  
  \> Chunk 4/11: PASSED. Acc: 0.9283 (Δ: \-0.0012)  
  \> Chunk 5/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 242 channels at features.12  
  \> Chunk 5/11: PASSED. Acc: 0.9275 (Δ: \-0.0008)  
  \> Chunk 6/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 240 channels at features.12  
  \> Chunk 6/11: PASSED. Acc: 0.9270 (Δ: \-0.0005)  
  \> Chunk 7/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 238 channels at features.12  
  \> Chunk 7/11: PASSED. Acc: 0.9265 (Δ: \-0.0005)  
  \> Chunk 8/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 236 channels at features.12  
  \> Chunk 8/11: PASSED. Acc: 0.9257 (Δ: \-0.0008)  
  \> Chunk 9/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 234 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0205 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0747 (Max: 0.0600) ❌ EXCEEDED  
     Baseline: 0.9415, Current: 0.9210  
     Per-class: {0: 0.9603739976882935, 1: 0.8705815076828003}  
     Total rounds completed: 14  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 19.0% (7.51GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.7% (9.76GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 14 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             386 → 386               −0          0.00%     0         160     
features.12             252 → 236               −16         6.35%     16        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             126           126           
features.12             276           276           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 14...  
  \[Recompile\] Complete. Model ready for next round.  
\--- Round 14 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (2)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 15 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.7% (9.76GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 622/622 candidates from whitelist layers.  
  \[Budget\] H\_global=422, pct=5.0%, pace=22, budget=22 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 155 (25.0% of 622). Stage 2 (Benefit): Picking 22 from this list.  
  \[Prune\] features.12 filter 169: score=0.168967, benefit=2174218.250000  
  \[Prune\] features.12 filter 187: score=0.172485, benefit=2174218.250000  
  \[Prune\] features.12 filter 82: score=0.212735, benefit=2174218.250000  
  \[Prune\] features.12 filter 183: score=0.218913, benefit=2174218.250000  
  \[Prune\] features.12 filter 205: score=0.223284, benefit=2174218.250000  
  \[Prune\] features.12 filter 122: score=0.236179, benefit=2174218.250000  
  \[Prune\] features.12 filter 68: score=0.237752, benefit=2174218.250000  
  \[Prune\] features.12 filter 88: score=0.238689, benefit=2174218.250000  
  \[Prune\] features.12 filter 110: score=0.251489, benefit=2174218.250000  
  \[Prune\] features.12 filter 197: score=0.251942, benefit=2174218.250000  
\[Global\] Round 15: Budget 22 filters in 11 chunks of \~2.  
  \> Chunk 1/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 234 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0155 \< threshold 0.0170 ✓  
       \- Per-class drop: 0.0536 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/11: PASSED. Acc: 0.9260 (Δ: \+0.0003)  
  \> Chunk 2/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 232 channels at features.12  
  \> Chunk 2/11: PASSED. Acc: 0.9263 (Δ: \+0.0002)  
  \> Chunk 3/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 230 channels at features.12  
  \> Chunk 3/11: PASSED. Acc: 0.9260 (Δ: \-0.0002)  
  \> Chunk 4/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 228 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0162 (Max: 0.0200) ✓  
     Cumulative Class Drop: 0.0633 (Max: 0.0600) ❌ EXCEEDED  
     Baseline: 0.9415, Current: 0.9253  
     Per-class: {0: 0.9590383172035217, 1: 0.8819840550422668}  
     Total rounds completed: 15  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 19.0% (7.51GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.7% (9.76GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 15 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             386 → 386               −0          0.00%     2         160     
features.12             236 → 230               −6          2.54%     6         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             126           128           
features.12             282           282           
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
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.7% (9.76GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 616/616 candidates from whitelist layers.  
  \[Budget\] H\_global=416, pct=5.0%, pace=21, budget=21 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 154 (25.0% of 616). Stage 2 (Benefit): Picking 21 from this list.  
  \[Prune\] features.12 filter 180: score=0.221430, benefit=2174218.250000  
  \[Prune\] features.12 filter 200: score=0.224542, benefit=2174218.250000  
  \[Prune\] features.12 filter 121: score=0.237413, benefit=2174218.250000  
  \[Prune\] features.12 filter 87: score=0.241550, benefit=2174218.250000  
  \[Prune\] features.12 filter 68: score=0.245405, benefit=2174218.250000  
  \[Prune\] features.12 filter 192: score=0.254493, benefit=2174218.250000  
  \[Prune\] features.12 filter 109: score=0.260068, benefit=2174218.250000  
  \[Prune\] features.12 filter 110: score=0.261639, benefit=2174218.250000  
  \[Prune\] features.12 filter 61: score=0.281282, benefit=2174218.250000  
  \[Prune\] features.12 filter 71: score=0.287417, benefit=2174218.250000  
\[Global\] Round 16: Budget 21 filters in 11 chunks of \~2.  
  \> Chunk 1/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 228 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0160 \< threshold 0.0170 ✓  
       \- Per-class drop: 0.0564 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/11: PASSED. Acc: 0.9255 (Δ: \-0.0005)  
  \> Chunk 2/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 226 channels at features.12  
  \> Chunk 2/11: PASSED. Acc: 0.9253 (Δ: \-0.0002)  
  \> Chunk 3/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 224 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0187 (Max: 0.0200) ✓  
     Cumulative Class Drop: 0.0701 (Max: 0.0600) ❌ EXCEEDED  
     Baseline: 0.9415, Current: 0.9227  
     Per-class: {0: 0.9599287509918213, 1: 0.875142514705658}  
     Total rounds completed: 16  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 19.0% (7.51GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.7% (9.76GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 16 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             386 → 386               −0          0.00%     4         160     
features.12             230 → 226               −4          1.74%     4         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             126           132           
features.12             286           286           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 16...  
  \[Recompile\] Complete. Model ready for next round.  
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
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.7% (9.76GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 612/612 candidates from whitelist layers.  
  \[Budget\] H\_global=412, pct=5.0%, pace=21, budget=21 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 153 (25.0% of 612). Stage 2 (Benefit): Picking 21 from this list.  
  \[Prune\] features.12 filter 68: score=0.249982, benefit=2174218.250000  
  \[Prune\] features.12 filter 189: score=0.260254, benefit=2174218.250000  
  \[Prune\] features.12 filter 109: score=0.263020, benefit=2174218.250000  
  \[Prune\] features.12 filter 108: score=0.266723, benefit=2174218.250000  
  \[Prune\] features.12 filter 61: score=0.286393, benefit=2174218.250000  
  \[Prune\] features.12 filter 71: score=0.289135, benefit=2174218.250000  
  \[Prune\] features.12 filter 175: score=0.296625, benefit=2174218.250000  
  \[Prune\] features.12 filter 117: score=0.299281, benefit=2174218.250000  
  \[Prune\] features.12 filter 114: score=0.312153, benefit=2174218.250000  
  \[Prune\] features.12 filter 116: score=0.315127, benefit=2174218.250000  
\[Global\] Round 17: Budget 21 filters in 11 chunks of \~2.  
  \> Chunk 1/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 224 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0150 \< threshold 0.0170 ✓  
       \- Per-class drop: 0.0547 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/11: PASSED. Acc: 0.9265 (Δ: \+0.0012)  
  \> Chunk 2/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 222 channels at features.12  
  \> Chunk 2/11: PASSED. Acc: 0.9260 (Δ: \-0.0005)  
  \> Chunk 3/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 220 channels at features.12  
  \> Chunk 3/11: PASSED. Acc: 0.9263 (Δ: \+0.0002)  
  \> Chunk 4/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 218 channels at features.12  
  \> Chunk 4/11: PASSED. Acc: 0.9275 (Δ: \+0.0012)  
  \> Chunk 5/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 216 channels at features.12  
  \> Chunk 5/11: PASSED. Acc: 0.9267 (Δ: \-0.0008)  
  \> Chunk 6/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 215 channels at features.12  
  \> Chunk 6/11: PASSED. Acc: 0.9260 (Δ: \-0.0007)  
  \> Chunk 7/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 213 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0170 (Max: 0.0200) ✓  
     Cumulative Class Drop: 0.0661 (Max: 0.0600) ❌ EXCEEDED  
     Baseline: 0.9415, Current: 0.9245  
     Per-class: {0: 0.9599287509918213, 1: 0.879133403301239}  
     Total rounds completed: 17  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 19.0% (7.51GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.7% (9.75GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 17 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             386 → 386               −0          0.00%     2         160     
features.12             226 → 215               −11         4.87%     11        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             126           134           
features.12             297           297           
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
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.7% (9.76GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 601/601 candidates from whitelist layers.  
  \[Budget\] H\_global=401, pct=5.0%, pace=21, budget=21 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 150 (25.0% of 601). Stage 2 (Benefit): Picking 21 from this list.  
  \[Prune\] features.12 filter 105: score=0.274391, benefit=2174218.250000  
  \[Prune\] features.12 filter 69: score=0.290530, benefit=2174218.250000  
  \[Prune\] features.12 filter 166: score=0.302541, benefit=2174218.250000  
  \[Prune\] features.12 filter 112: score=0.303992, benefit=2174218.250000  
  \[Prune\] features.12 filter 109: score=0.314552, benefit=2174218.250000  
  \[Prune\] features.12 filter 111: score=0.320311, benefit=2174218.250000  
  \[Prune\] features.12 filter 11: score=0.324849, benefit=2174218.250000  
  \[Prune\] features.12 filter 207: score=0.329063, benefit=2174218.250000  
  \[Prune\] features.12 filter 155: score=0.332358, benefit=2174218.250000  
  \[Prune\] features.12 filter 203: score=0.333333, benefit=2174218.250000  
\[Global\] Round 18: Budget 21 filters in 11 chunks of \~2.  
  \> Chunk 1/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 213 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0155 \< threshold 0.0170 ✓  
       \- Per-class drop: 0.0604 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0155 (Max: 0.0200) ✓  
     Cumulative Class Drop: 0.0604 (Max: 0.0600) ❌ EXCEEDED  
     Baseline: 0.9415, Current: 0.9260  
     Per-class: {0: 0.9581478238105774, 1: 0.8848346471786499}  
     Total rounds completed: 18  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 19.0% (7.51GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.7% (9.75GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 18 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             386 → 386               −0          0.00%     6         160     
features.12             215 → 215               −0          0.00%     15        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             126           140           
features.12             297           312           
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
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.7% (9.76GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 601/601 candidates from whitelist layers.  
  \[Budget\] H\_global=401, pct=5.0%, pace=21, budget=21 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 150 (25.0% of 601). Stage 2 (Benefit): Picking 21 from this list.  
  \[Prune\] features.12 filter 105: score=0.268505, benefit=2174218.250000  
  \[Prune\] features.12 filter 69: score=0.289464, benefit=2174218.250000  
  \[Prune\] features.12 filter 166: score=0.301604, benefit=2174218.250000  
  \[Prune\] features.12 filter 112: score=0.303506, benefit=2174218.250000  
  \[Prune\] features.12 filter 109: score=0.315752, benefit=2174218.250000  
  \[Prune\] features.12 filter 11: score=0.317568, benefit=2174218.250000  
  \[Prune\] features.12 filter 111: score=0.322658, benefit=2174218.250000  
  \[Prune\] features.12 filter 207: score=0.329288, benefit=2174218.250000  
  \[Prune\] features.12 filter 155: score=0.331608, benefit=2174218.250000  
  \[Prune\] features.12 filter 73: score=0.331640, benefit=2174218.250000  
\[Global\] Round 19: Budget 21 filters in 11 chunks of \~2.  
  \> Chunk 1/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 213 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0150 \< threshold 0.0170 ✓  
       \- Per-class drop: 0.0593 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/11: PASSED. Acc: 0.9265 (Δ: \+0.0005)  
  \> Chunk 2/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 211 channels at features.12  
  \> Chunk 2/11: PASSED. Acc: 0.9267 (Δ: \+0.0002)  
  \> Chunk 3/11: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 209 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0155 (Max: 0.0200) ✓  
     Cumulative Class Drop: 0.0604 (Max: 0.0600) ❌ EXCEEDED  
     Baseline: 0.9415, Current: 0.9260  
     Per-class: {0: 0.9581478238105774, 1: 0.8848346471786499}  
     Total rounds completed: 19  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 19.0% (7.51GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.7% (9.75GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 19 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             386 → 386               −0          0.00%     7         160     
features.12             215 → 211               −4          1.86%     4         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             126           147           
features.12             301           316           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 19...  
  \[Recompile\] Complete. Model ready for next round.  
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
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.7% (9.76GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 597/597 candidates from whitelist layers.  
  \[Budget\] H\_global=397, pct=5.0%, pace=20, budget=20 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 149 (25.0% of 597). Stage 2 (Benefit): Picking 20 from this list.  
  \[Prune\] features.12 filter 163: score=0.302556, benefit=2174218.250000  
  \[Prune\] features.12 filter 110: score=0.304208, benefit=2174218.250000  
  \[Prune\] features.12 filter 107: score=0.317557, benefit=2174218.250000  
  \[Prune\] features.12 filter 11: score=0.317611, benefit=2174218.250000  
  \[Prune\] features.12 filter 109: score=0.321465, benefit=2174218.250000  
  \[Prune\] features.12 filter 203: score=0.330006, benefit=2174218.250000  
  \[Prune\] features.12 filter 199: score=0.333333, benefit=2174218.250000  
  \[Prune\] features.12 filter 96: score=0.333649, benefit=2174218.250000  
  \[Prune\] features.12 filter 152: score=0.333959, benefit=2174218.250000  
  \[Prune\] features.12 filter 72: score=0.335819, benefit=2174218.250000  
\[Global\] Round 20: Budget 20 filters in 10 chunks of \~2.  
  \> Chunk 1/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 209 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0160 \< threshold 0.0170 ✓  
       \- Per-class drop: 0.0627 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0160 (Max: 0.0200) ✓  
     Cumulative Class Drop: 0.0627 (Max: 0.0600) ❌ EXCEEDED  
     Baseline: 0.9415, Current: 0.9255  
     Per-class: {0: 0.9590383172035217, 1: 0.8825541734695435}  
     Total rounds completed: 20  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 19.0% (7.51GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.7% (9.75GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 20 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             386 → 386               −0          0.00%     7         160     
features.12             211 → 211               −0          0.00%     13        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             126           154           
features.12             301           329           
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
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.7% (9.76GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 597/597 candidates from whitelist layers.  
  \[Budget\] H\_global=397, pct=5.0%, pace=20, budget=20 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 149 (25.0% of 597). Stage 2 (Benefit): Picking 20 from this list.  
  \[Prune\] features.12 filter 110: score=0.303368, benefit=2174218.250000  
  \[Prune\] features.12 filter 163: score=0.303450, benefit=2174218.250000  
  \[Prune\] features.12 filter 107: score=0.317256, benefit=2174218.250000  
  \[Prune\] features.12 filter 11: score=0.318872, benefit=2174218.250000  
  \[Prune\] features.12 filter 109: score=0.319853, benefit=2174218.250000  
  \[Prune\] features.12 filter 203: score=0.328859, benefit=2174218.250000  
  \[Prune\] features.12 filter 152: score=0.332326, benefit=2174218.250000  
  \[Prune\] features.12 filter 199: score=0.333333, benefit=2174218.250000  
  \[Prune\] features.12 filter 96: score=0.335015, benefit=2174218.250000  
  \[Prune\] features.12 filter 22: score=0.337265, benefit=2174218.250000  
\[Global\] Round 21: Budget 20 filters in 10 chunks of \~2.  
  \> Chunk 1/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 209 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0157 \< threshold 0.0170 ✓  
       \- Per-class drop: 0.0610 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0157 (Max: 0.0200) ✓  
     Cumulative Class Drop: 0.0610 (Max: 0.0600) ❌ EXCEEDED  
     Baseline: 0.9415, Current: 0.9257  
     Per-class: {0: 0.9581478238105774, 1: 0.8842645287513733}  
     Total rounds completed: 21  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 19.0% (7.51GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.7% (9.75GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 21 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             386 → 386               −0          0.00%     9         160     
features.12             211 → 211               −0          0.00%     11        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             126           163           
features.12             301           340           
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
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.7% (9.76GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 597/597 candidates from whitelist layers.  
  \[Budget\] H\_global=397, pct=5.0%, pace=20, budget=20 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 149 (25.0% of 597). Stage 2 (Benefit): Picking 20 from this list.  
  \[Prune\] features.12 filter 163: score=0.302571, benefit=2174218.250000  
  \[Prune\] features.12 filter 110: score=0.304213, benefit=2174218.250000  
  \[Prune\] features.12 filter 11: score=0.314936, benefit=2174218.250000  
  \[Prune\] features.12 filter 107: score=0.317419, benefit=2174218.250000  
  \[Prune\] features.12 filter 109: score=0.321811, benefit=2174218.250000  
  \[Prune\] features.12 filter 203: score=0.329156, benefit=2174218.250000  
  \[Prune\] features.12 filter 152: score=0.331327, benefit=2174218.250000  
  \[Prune\] features.12 filter 96: score=0.331449, benefit=2174218.250000  
  \[Prune\] features.16 filter 314: score=0.117995, benefit=428034.656250  
  \[Prune\] features.16 filter 32: score=0.156623, benefit=428034.656250  
\[Global\] Round 22: Budget 20 filters in 10 chunks of \~2.  
  \> Chunk 1/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 209 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0150 \< threshold 0.0170 ✓  
       \- Per-class drop: 0.0587 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/10: PASSED. Acc: 0.9265 (Δ: \-0.0002)  
  \> Chunk 2/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 207 channels at features.12  
  \> Chunk 2/10: PASSED. Acc: 0.9263 (Δ: \-0.0002)  
  \> Chunk 3/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 205 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0147 (Max: 0.0200) ✓  
     Cumulative Class Drop: 0.0610 (Max: 0.0600) ❌ EXCEEDED  
     Baseline: 0.9415, Current: 0.9267  
     Per-class: {0: 0.9599287509918213, 1: 0.8842645287513733}  
     Total rounds completed: 22  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 19.0% (7.51GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.7% (9.75GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 22 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             386 → 386               −0          0.00%     12        160     
features.12             211 → 207               −4          1.90%     4         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             126           175           
features.12             305           344           
features.8              0             0             
features.4             0             0             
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
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.7% (9.76GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 593/593 candidates from whitelist layers.  
  \[Budget\] H\_global=393, pct=5.0%, pace=20, budget=20 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 148 (25.0% of 593). Stage 2 (Benefit): Picking 20 from this list.  
  \[Prune\] features.12 filter 107: score=0.305601, benefit=2174218.250000  
  \[Prune\] features.12 filter 199: score=0.320468, benefit=2174218.250000  
  \[Prune\] features.12 filter 95: score=0.320516, benefit=2174218.250000  
  \[Prune\] features.12 filter 149: score=0.321315, benefit=2174218.250000  
  \[Prune\] features.12 filter 21: score=0.325796, benefit=2174218.250000  
  \[Prune\] features.12 filter 117: score=0.327893, benefit=2174218.250000  
  \[Prune\] features.12 filter 71: score=0.330949, benefit=2174218.250000  
  \[Prune\] features.12 filter 57: score=0.332109, benefit=2174218.250000  
  \[Prune\] features.12 filter 195: score=0.333333, benefit=2174218.250000  
  \[Prune\] features.16 filter 314: score=0.117995, benefit=419920.250000  
\[Global\] Round 23: Budget 20 filters in 10 chunks of \~2.  
  \> Chunk 1/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 205 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0137 \< threshold 0.0170 ✓  
       \- Per-class drop: 0.0570 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/10: PASSED. Acc: 0.9277 (Δ: \+0.0015)  
  \> Chunk 2/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 203 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0152 (Max: 0.0200) ✓  
     Cumulative Class Drop: 0.0616 (Max: 0.0600) ❌ EXCEEDED  
     Baseline: 0.9415, Current: 0.9263  
     Per-class: {0: 0.9594835042953491, 1: 0.8836944103240967}  
     Total rounds completed: 23  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 19.0% (7.51GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.7% (9.76GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 23 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             386 → 386               −0          0.00%     11        160     
features.12             207 → 205               −2          0.97%     2         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             126           186           
features.12             307           346           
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
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.7% (9.76GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 591/591 candidates from whitelist layers.  
  \[Budget\] H\_global=391, pct=5.0%, pace=20, budget=20 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 147 (25.0% of 591). Stage 2 (Benefit): Picking 20 from this list.  
  \[Prune\] features.12 filter 148: score=0.321594, benefit=2174218.250000  
  \[Prune\] features.12 filter 95: score=0.324211, benefit=2174218.250000  
  \[Prune\] features.12 filter 21: score=0.329865, benefit=2174218.250000  
  \[Prune\] features.12 filter 116: score=0.329915, benefit=2174218.250000  
  \[Prune\] features.12 filter 194: score=0.333333, benefit=2174218.250000  
  \[Prune\] features.12 filter 71: score=0.333769, benefit=2174218.250000  
  \[Prune\] features.12 filter 57: score=0.334895, benefit=2174218.250000  
  \[Prune\] features.12 filter 19: score=0.336352, benefit=2174218.250000  
  \[Prune\] features.12 filter 164: score=0.346302, benefit=2174218.250000  
  \[Prune\] features.12 filter 162: score=0.347190, benefit=2174218.250000  
\[Global\] Round 24: Budget 20 filters in 10 chunks of \~2.  
  \> Chunk 1/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 203 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0137 \< threshold 0.0170 ✓  
       \- Per-class drop: 0.0553 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/10: PASSED. Acc: 0.9277 (Δ: \+0.0000)  
  \> Chunk 2/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 201 channels at features.12  
  \> Chunk 2/10: PASSED. Acc: 0.9273 (Δ: \-0.0005)  
  \> Chunk 3/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 199 channels at features.12  
  \> Chunk 3/10: PASSED. Acc: 0.9270 (Δ: \-0.0002)  
  \> Chunk 4/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 197 channels at features.12  
  \> Chunk 4/10: PASSED. Acc: 0.9267 (Δ: \-0.0003)  
  \> Chunk 5/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 195 channels at features.12  
  \> Chunk 5/10: PASSED. Acc: 0.9270 (Δ: \+0.0003)  
  \> Chunk 6/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 384 channels at features.16  
\[surgery\] Terminal: kept=384/386 channels; lin1: 386×7×7=18914 → 384×7×7=18816  
  \> Chunk 6/10: PASSED. Acc: 0.9267 (Δ: \-0.0003)  
  \> Chunk 7/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 382 channels at features.16  
\[surgery\] Terminal: kept=382/384 channels; lin1: 384×7×7=18816 → 382×7×7=18718  
  \> Chunk 7/10: PASSED. Acc: 0.9270 (Δ: \+0.0003)  
  \> Chunk 8/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 380 channels at features.16  
\[surgery\] Terminal: kept=380/382 channels; lin1: 382×7×7=18718 → 380×7×7=18620  
  \> Chunk 8/10: PASSED. Acc: 0.9273 (Δ: \+0.0002)  
  \> Chunk 9/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 378 channels at features.16  
\[surgery\] Terminal: kept=378/380 channels; lin1: 380×7×7=18620 → 378×7×7=18522  
  \> Chunk 9/10: PASSED. Acc: 0.9283 (Δ: \+0.0010)  
  \> Chunk 10/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 376 channels at features.16  
\[surgery\] Terminal: kept=376/378 channels; lin1: 378×7×7=18522 → 376×7×7=18424  
  \> Chunk 10/10: PASSED. Acc: 0.9287 (Δ: \+0.0005)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 24 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             386 → 376               −10         2.59%     10        160     
features.12             205 → 195               −10         4.88%     10        128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             136           196           
features.12             317           356           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Plateau\] Deferred commit: recompiling once for all plateaus hit this round...  
  \[Plateau\] Recompilation complete. Saved 9 redundant recompiles.  
  \[Recompile\] Deferred recompilation after round 24...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 25 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 19.0% (7.51GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 571/571 candidates from whitelist layers.  
  \[Budget\] H\_global=371, pct=5.0%, pace=19, budget=19 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 142 (25.0% of 571). Stage 2 (Benefit): Picking 19 from this list.  
  \[Prune\] features.16 filter 351: score=0.085077, benefit=395577.000000  
  \[Prune\] features.16 filter 348: score=0.097969, benefit=395577.000000  
  \[Prune\] features.16 filter 142: score=0.106547, benefit=395577.000000  
  \[Prune\] features.16 filter 140: score=0.125981, benefit=395577.000000  
  \[Prune\] features.16 filter 176: score=0.132316, benefit=395577.000000  
  \[Prune\] features.16 filter 369: score=0.138779, benefit=395577.000000  
  \[Prune\] features.16 filter 360: score=0.143234, benefit=395577.000000  
  \[Prune\] features.16 filter 88: score=0.144484, benefit=395577.000000  
  \[Prune\] features.16 filter 111: score=0.154657, benefit=395577.000000  
  \[Prune\] features.16 filter 224: score=0.157278, benefit=395577.000000  
\[Global\] Round 25: Budget 19 filters in 10 chunks of \~2.  
  \> Chunk 1/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 374 channels at features.16  
\[surgery\] Terminal: kept=374/376 channels; lin1: 376×7×7=18424 → 374×7×7=18326  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0130 \< threshold 0.0170 ✓  
       \- Per-class drop: 0.0410 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/10: PASSED. Acc: 0.9285 (Δ: \-0.0002)  
  \> Chunk 2/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 372 channels at features.16  
\[surgery\] Terminal: kept=372/374 channels; lin1: 374×7×7=18326 → 372×7×7=18228  
  \> Chunk 2/10: PASSED. Acc: 0.9295 (Δ: \+0.0010)  
  \> Chunk 3/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 370 channels at features.16  
\[surgery\] Terminal: kept=370/372 channels; lin1: 372×7×7=18228 → 370×7×7=18130  
  \> Chunk 3/10: PASSED. Acc: 0.9285 (Δ: \-0.0010)  
  \> Chunk 4/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 368 channels at features.16  
\[surgery\] Terminal: kept=368/370 channels; lin1: 370×7×7=18130 → 368×7×7=18032  
  \> Chunk 4/10: PASSED. Acc: 0.9275 (Δ: \-0.0010)  
  \> Chunk 5/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 366 channels at features.16  
\[surgery\] Terminal: kept=366/368 channels; lin1: 368×7×7=18032 → 366×7×7=17934  
  \> Chunk 5/10: PASSED. Acc: 0.9295 (Δ: \+0.0020)  
  \> Chunk 6/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 364 channels at features.16  
\[surgery\] Terminal: kept=364/366 channels; lin1: 366×7×7=17934 → 364×7×7=17836  
  \> Chunk 6/10: PASSED. Acc: 0.9297 (Δ: \+0.0002)  
  \> Chunk 7/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 362 channels at features.16  
\[surgery\] Terminal: kept=362/364 channels; lin1: 364×7×7=17836 → 362×7×7=17738  
  \> Chunk 7/10: PASSED. Acc: 0.9285 (Δ: \-0.0012)  
  \> Chunk 8/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 361 channels at features.16  
\[surgery\] Terminal: kept=361/362 channels; lin1: 362×7×7=17738 → 361×7×7=17689  
  \> Chunk 8/10: PASSED. Acc: 0.9283 (Δ: \-0.0002)  
  \> Chunk 9/10: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 359 channels at features.16  
\[surgery\] Terminal: kept=359/361 channels; lin1: 361×7×7=17689 → 359×7×7=17591  
  \> Chunk 9/10: PASSED. Acc: 0.9285 (Δ: \+0.0002)  
  \> Chunk 10/10: Proposing 1 filters...  
\[surgery\] Resized ChannelGate mask: 358 channels at features.16  
\[surgery\] Terminal: kept=358/359 channels; lin1: 359×7×7=17591 → 358×7×7=17542  
  \> Chunk 10/10: PASSED. Acc: 0.9290 (Δ: \+0.0005)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 25 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             376 → 358               −18         4.79%     18        160     
features.12             195 → 195               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             154           214           
features.12             317           356           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 25...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 26 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.9% (7.49GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 553/553 candidates from whitelist layers.  
  \[Budget\] H\_global=353, pct=5.0%, pace=18, budget=18 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 138 (25.0% of 553). Stage 2 (Benefit): Picking 18 from this list.  
  \[Prune\] features.16 filter 344: score=0.117561, benefit=395577.031250  
  \[Prune\] features.16 filter 170: score=0.123134, benefit=395577.031250  
  \[Prune\] features.16 filter 352: score=0.123563, benefit=395577.031250  
  \[Prune\] features.16 filter 205: score=0.135159, benefit=395577.031250  
  \[Prune\] features.16 filter 348: score=0.136717, benefit=395577.031250  
  \[Prune\] features.16 filter 155: score=0.137531, benefit=395577.031250  
  \[Prune\] features.16 filter 282: score=0.137619, benefit=395577.031250  
  \[Prune\] features.16 filter 182: score=0.139006, benefit=395577.031250  
  \[Prune\] features.16 filter 337: score=0.139934, benefit=395577.031250  
  \[Prune\] features.16 filter 321: score=0.140325, benefit=395577.031250  
\[Global\] Round 26: Budget 18 filters in 9 chunks of \~2.  
  \> Chunk 1/9: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 356 channels at features.16  
\[surgery\] Terminal: kept=356/358 channels; lin1: 358×7×7=17542 → 356×7×7=17444  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0130 \< threshold 0.0170 ✓  
       \- Per-class drop: 0.0445 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/9: PASSED. Acc: 0.9285 (Δ: \-0.0005)  
  \> Chunk 2/9: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 354 channels at features.16  
\[surgery\] Terminal: kept=354/356 channels; lin1: 356×7×7=17444 → 354×7×7=17346  
  \> Chunk 2/9: PASSED. Acc: 0.9303 (Δ: \+0.0018)  
  \> Chunk 3/9: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 352 channels at features.16  
\[surgery\] Terminal: kept=352/354 channels; lin1: 354×7×7=17346 → 352×7×7=17248  
  \> Chunk 3/9: PASSED. Acc: 0.9290 (Δ: \-0.0012)  
  \> Chunk 4/9: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 350 channels at features.16  
\[surgery\] Terminal: kept=350/352 channels; lin1: 352×7×7=17248 → 350×7×7=17150  
  \> Chunk 4/9: PASSED. Acc: 0.9283 (Δ: \-0.0008)  
  \> Chunk 5/9: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 348 channels at features.16  
\[surgery\] Terminal: kept=348/350 channels; lin1: 350×7×7=17150 → 348×7×7=17052  
  \> Chunk 5/9: PASSED. Acc: 0.9295 (Δ: \+0.0012)  
  \> Chunk 6/9: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 346 channels at features.16  
\[surgery\] Terminal: kept=346/348 channels; lin1: 348×7×7=17052 → 346×7×7=16954  
  \> Chunk 6/9: PASSED. Acc: 0.9293 (Δ: \-0.0002)  
  \> Chunk 7/9: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 344 channels at features.16  
\[surgery\] Terminal: kept=344/346 channels; lin1: 346×7×7=16954 → 344×7×7=16856  
  \> Chunk 7/9: PASSED. Acc: 0.9295 (Δ: \+0.0002)  
  \> Chunk 8/9: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 342 channels at features.16  
\[surgery\] Terminal: kept=342/344 channels; lin1: 344×7×7=16856 → 342×7×7=16758  
  \> Chunk 8/9: PASSED. Acc: 0.9293 (Δ: \-0.0002)  
  \> Chunk 9/9: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 340 channels at features.16  
\[surgery\] Terminal: kept=340/342 channels; lin1: 342×7×7=16758 → 340×7×7=16660  
  \> Chunk 9/9: PASSED. Acc: 0.9297 (Δ: \+0.0005)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 26 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             358 → 340               −18         5.03%     18        160     
features.12             195 → 195               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             172           232           
features.12             317           356           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Plateau\] Deferred commit: recompiling once for all plateaus hit this round...  
  \[Plateau\] Recompilation complete. Saved 8 redundant recompiles.  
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
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.9% (7.48GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 535/535 candidates from whitelist layers.  
  \[Budget\] H\_global=335, pct=5.0%, pace=17, budget=17 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 133 (25.0% of 535). Stage 2 (Benefit): Picking 17 from this list.  
  \[Prune\] features.16 filter 335: score=0.097989, benefit=395577.000000  
  \[Prune\] features.16 filter 201: score=0.105040, benefit=395577.000000  
  \[Prune\] features.16 filter 272: score=0.105538, benefit=395577.000000  
  \[Prune\] features.16 filter 324: score=0.106887, benefit=395577.000000  
  \[Prune\] features.16 filter 179: score=0.108425, benefit=395577.000000  
  \[Prune\] features.16 filter 309: score=0.109956, benefit=395577.000000  
  \[Prune\] features.16 filter 289: score=0.109976, benefit=395577.000000  
  \[Prune\] features.16 filter 224: score=0.110528, benefit=395577.000000  
  \[Prune\] features.16 filter 321: score=0.113068, benefit=395577.000000  
  \[Prune\] features.16 filter 226: score=0.113516, benefit=395577.000000  
\[Global\] Round 27: Budget 17 filters in 9 chunks of \~2.  
  \> Chunk 1/9: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 338 channels at features.16  
\[surgery\] Terminal: kept=338/340 channels; lin1: 340×7×7=16660 → 338×7×7=16562  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0117 \< threshold 0.0170 ✓  
       \- Per-class drop: 0.0416 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/9: PASSED. Acc: 0.9297 (Δ: \+0.0000)  
  \> Chunk 2/9: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 336 channels at features.16  
\[surgery\] Terminal: kept=336/338 channels; lin1: 338×7×7=16562 → 336×7×7=16464  
  \> Chunk 2/9: PASSED. Acc: 0.9295 (Δ: \-0.0002)  
  \> Chunk 3/9: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 334 channels at features.16  
\[surgery\] Terminal: kept=334/336 channels; lin1: 336×7×7=16464 → 334×7×7=16366  
  \> Chunk 3/9: PASSED. Acc: 0.9283 (Δ: \-0.0012)  
  \> Chunk 4/9: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 332 channels at features.16  
\[surgery\] Terminal: kept=332/334 channels; lin1: 334×7×7=16366 → 332×7×7=16268  
  \> Chunk 4/9: PASSED. Acc: 0.9283 (Δ: \+0.0000)  
  \> Chunk 5/9: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 330 channels at features.16  
\[surgery\] Terminal: kept=330/332 channels; lin1: 332×7×7=16268 → 330×7×7=16170  
  \> Chunk 5/9: PASSED. Acc: 0.9290 (Δ: \+0.0008)  
  \> Chunk 6/9: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 328 channels at features.16  
\[surgery\] Terminal: kept=328/330 channels; lin1: 330×7×7=16170 → 328×7×7=16072  
  \> Chunk 6/9: PASSED. Acc: 0.9285 (Δ: \-0.0005)  
  \> Chunk 7/9: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 326 channels at features.16  
\[surgery\] Terminal: kept=326/328 channels; lin1: 328×7×7=16072 → 326×7×7=15974  
  \> Chunk 7/9: PASSED. Acc: 0.9290 (Δ: \+0.0005)  
  \> Chunk 8/9: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 324 channels at features.16  
\[surgery\] Terminal: kept=324/326 channels; lin1: 326×7×7=15974 → 324×7×7=15876  
  \> Chunk 8/9: PASSED. Acc: 0.9283 (Δ: \-0.0008)  
  \> Chunk 9/9: Proposing 1 filters...  
\[surgery\] Resized ChannelGate mask: 323 channels at features.16  
\[surgery\] Terminal: kept=323/324 channels; lin1: 324×7×7=15876 → 323×7×7=15827  
  \> Chunk 9/9: PASSED. Acc: 0.9287 (Δ: \+0.0005)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 27 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             340 → 323               −17         5.00%     17        160     
features.12             195 → 195               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             189           249           
features.12             317           356           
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
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.9% (7.47GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 518/518 candidates from whitelist layers.  
  \[Budget\] H\_global=318, pct=5.0%, pace=16, budget=16 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 129 (25.0% of 518). Stage 2 (Benefit): Picking 16 from this list.  
  \[Prune\] features.16 filter 311: score=0.090354, benefit=395577.031250  
  \[Prune\] features.16 filter 262: score=0.090733, benefit=395577.031250  
  \[Prune\] features.16 filter 217: score=0.094985, benefit=395577.031250  
  \[Prune\] features.16 filter 297: score=0.095459, benefit=395577.031250  
  \[Prune\] features.16 filter 278: score=0.095680, benefit=395577.031250  
  \[Prune\] features.16 filter 308: score=0.098151, benefit=395577.031250  
  \[Prune\] features.16 filter 196: score=0.100169, benefit=395577.031250  
  \[Prune\] features.16 filter 226: score=0.101338, benefit=395577.031250  
  \[Prune\] features.16 filter 310: score=0.108909, benefit=395577.031250  
  \[Prune\] features.16 filter 252: score=0.109441, benefit=395577.031250  
\[Global\] Round 28: Budget 16 filters in 8 chunks of \~2.  
  \> Chunk 1/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 321 channels at features.16  
\[surgery\] Terminal: kept=321/323 channels; lin1: 323×7×7=15827 → 321×7×7=15729  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0130 \< threshold 0.0170 ✓  
       \- Per-class drop: 0.0388 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/8: PASSED. Acc: 0.9285 (Δ: \-0.0002)  
  \> Chunk 2/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 319 channels at features.16  
\[surgery\] Terminal: kept=319/321 channels; lin1: 321×7×7=15729 → 319×7×7=15631  
  \> Chunk 2/8: PASSED. Acc: 0.9280 (Δ: \-0.0005)  
  \> Chunk 3/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 317 channels at features.16  
\[surgery\] Terminal: kept=317/319 channels; lin1: 319×7×7=15631 → 317×7×7=15533  
  \> Chunk 3/8: PASSED. Acc: 0.9287 (Δ: \+0.0007)  
  \> Chunk 4/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 315 channels at features.16  
\[surgery\] Terminal: kept=315/317 channels; lin1: 317×7×7=15533 → 315×7×7=15435  
  \> Chunk 4/8: PASSED. Acc: 0.9285 (Δ: \-0.0002)  
  \> Chunk 5/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 313 channels at features.16  
\[surgery\] Terminal: kept=313/315 channels; lin1: 315×7×7=15435 → 313×7×7=15337  
  \> Chunk 5/8: PASSED. Acc: 0.9287 (Δ: \+0.0002)  
  \> Chunk 6/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 311 channels at features.16  
\[surgery\] Terminal: kept=311/313 channels; lin1: 313×7×7=15337 → 311×7×7=15239  
  \> Chunk 6/8: PASSED. Acc: 0.9293 (Δ: \+0.0005)  
  \> Chunk 7/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 309 channels at features.16  
\[surgery\] Terminal: kept=309/311 channels; lin1: 311×7×7=15239 → 309×7×7=15141  
  \> Chunk 7/8: PASSED. Acc: 0.9285 (Δ: \-0.0008)  
  \> Chunk 8/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 307 channels at features.16  
\[surgery\] Terminal: kept=307/309 channels; lin1: 309×7×7=15141 → 307×7×7=15043  
  \> Chunk 8/8: PASSED. Acc: 0.9303 (Δ: \+0.0018)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 28 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             323 → 307               −16         4.95%     16        160     
features.12             195 → 195               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             205           265           
features.12             317           356           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 28...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 29 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.8% (7.45GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 502/502 candidates from whitelist layers.  
  \[Budget\] H\_global=302, pct=5.0%, pace=16, budget=16 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 125 (25.0% of 502). Stage 2 (Benefit): Picking 16 from this list.  
  \[Prune\] features.16 filter 286: score=0.086915, benefit=395577.000000  
  \[Prune\] features.16 filter 269: score=0.087431, benefit=395577.000000  
  \[Prune\] features.16 filter 295: score=0.089302, benefit=395577.000000  
  \[Prune\] features.16 filter 221: score=0.095067, benefit=395577.000000  
  \[Prune\] features.16 filter 297: score=0.100844, benefit=395577.000000  
  \[Prune\] features.16 filter 284: score=0.101194, benefit=395577.000000  
  \[Prune\] features.16 filter 246: score=0.101374, benefit=395577.000000  
  \[Prune\] features.16 filter 200: score=0.106673, benefit=395577.000000  
  \[Prune\] features.16 filter 247: score=0.107545, benefit=395577.000000  
  \[Prune\] features.16 filter 264: score=0.107753, benefit=395577.000000  
\[Global\] Round 29: Budget 16 filters in 8 chunks of \~2.  
  \> Chunk 1/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 305 channels at features.16  
\[surgery\] Terminal: kept=305/307 channels; lin1: 307×7×7=15043 → 305×7×7=14945  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0115 \< threshold 0.0170 ✓  
       \- Per-class drop: 0.0342 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/8: PASSED. Acc: 0.9300 (Δ: \-0.0002)  
  \> Chunk 2/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 303 channels at features.16  
\[surgery\] Terminal: kept=303/305 channels; lin1: 305×7×7=14945 → 303×7×7=14847  
  \> Chunk 2/8: PASSED. Acc: 0.9303 (Δ: \+0.0002)  
  \> Chunk 3/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 301 channels at features.16  
\[surgery\] Terminal: kept=301/303 channels; lin1: 303×7×7=14847 → 301×7×7=14749  
  \> Chunk 3/8: PASSED. Acc: 0.9295 (Δ: \-0.0008)  
  \> Chunk 4/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 299 channels at features.16  
\[surgery\] Terminal: kept=299/301 channels; lin1: 301×7×7=14749 → 299×7×7=14651  
  \> Chunk 4/8: PASSED. Acc: 0.9300 (Δ: \+0.0005)  
  \> Chunk 5/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 297 channels at features.16  
\[surgery\] Terminal: kept=297/299 channels; lin1: 299×7×7=14651 → 297×7×7=14553  
  \> Chunk 5/8: PASSED. Acc: 0.9303 (Δ: \+0.0002)  
  \> Chunk 6/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 295 channels at features.16  
\[surgery\] Terminal: kept=295/297 channels; lin1: 297×7×7=14553 → 295×7×7=14455  
  \> Chunk 6/8: PASSED. Acc: 0.9305 (Δ: \+0.0002)  
  \> Chunk 7/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 293 channels at features.16  
\[surgery\] Terminal: kept=293/295 channels; lin1: 295×7×7=14455 → 293×7×7=14357  
  \> Chunk 7/8: PASSED. Acc: 0.9303 (Δ: \-0.0002)  
  \> Chunk 8/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 291 channels at features.16  
\[surgery\] Terminal: kept=291/293 channels; lin1: 293×7×7=14357 → 291×7×7=14259  
  \> Chunk 8/8: PASSED. Acc: 0.9295 (Δ: \-0.0008)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 29 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             307 → 291               −16         5.21%     16        160     
features.12             195 → 195               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             221           281           
features.12             317           356           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 29...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 30 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.8% (7.44GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 486/486 candidates from whitelist layers.  
  \[Budget\] H\_global=286, pct=5.0%, pace=15, budget=15 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 121 (25.0% of 486). Stage 2 (Benefit): Picking 15 from this list.  
  \[Prune\] features.16 filter 281: score=0.084915, benefit=395577.031250  
  \[Prune\] features.16 filter 272: score=0.095633, benefit=395577.031250  
  \[Prune\] features.16 filter 239: score=0.097753, benefit=395577.031250  
  \[Prune\] features.16 filter 255: score=0.105982, benefit=395577.031250  
  \[Prune\] features.16 filter 118: score=0.107114, benefit=395577.031250  
  \[Prune\] features.16 filter 30: score=0.107392, benefit=395577.031250  
  \[Prune\] features.16 filter 248: score=0.112108, benefit=395577.031250  
  \[Prune\] features.16 filter 75: score=0.112236, benefit=395577.031250  
  \[Prune\] features.16 filter 1: score=0.113567, benefit=395577.031250  
  \[Prune\] features.16 filter 260: score=0.113889, benefit=395577.031250  
\[Global\] Round 30: Budget 15 filters in 8 chunks of \~2.  
  \> Chunk 1/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 289 channels at features.16  
\[surgery\] Terminal: kept=289/291 channels; lin1: 291×7×7=14259 → 289×7×7=14161  
  \> Chunk 1/8: PASSED. Acc: 0.9293 (Δ: \-0.0002)  
  \> Chunk 2/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 287 channels at features.16  
\[surgery\] Terminal: kept=287/289 channels; lin1: 289×7×7=14161 → 287×7×7=14063  
  \> Chunk 2/8: PASSED. Acc: 0.9303 (Δ: \+0.0010)  
  \> Chunk 3/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 285 channels at features.16  
\[surgery\] Terminal: kept=285/287 channels; lin1: 287×7×7=14063 → 285×7×7=13965  
  \> Chunk 3/8: PASSED. Acc: 0.9303 (Δ: \+0.0000)  
  \> Chunk 4/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 283 channels at features.16  
\[surgery\] Terminal: kept=283/285 channels; lin1: 285×7×7=13965 → 283×7×7=13867  
  \> Chunk 4/8: PASSED. Acc: 0.9310 (Δ: \+0.0008)  
  \> Chunk 5/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 281 channels at features.16  
\[surgery\] Terminal: kept=281/283 channels; lin1: 283×7×7=13867 → 281×7×7=13769  
  \> Chunk 5/8: PASSED. Acc: 0.9315 (Δ: \+0.0005)  
  \> Chunk 6/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 279 channels at features.16  
\[surgery\] Terminal: kept=279/281 channels; lin1: 281×7×7=13769 → 279×7×7=13671  
  \> Chunk 6/8: PASSED. Acc: 0.9305 (Δ: \-0.0010)  
  \> Chunk 7/8: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 277 channels at features.16  
\[surgery\] Terminal: kept=277/279 channels; lin1: 279×7×7=13671 → 277×7×7=13573  
  \> Chunk 7/8: PASSED. Acc: 0.9307 (Δ: \+0.0002)  
  \> Chunk 8/8: Proposing 1 filters...  
\[surgery\] Resized ChannelGate mask: 276 channels at features.16  
\[surgery\] Terminal: kept=276/277 channels; lin1: 277×7×7=13573 → 276×7×7=13524  
  \> Chunk 8/8: PASSED. Acc: 0.9310 (Δ: \+0.0003)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 30 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             291 → 276               −15         5.15%     15        160     
features.12             195 → 195               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             236           296           
features.12             317           356           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 30...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 31 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.8% (7.43GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 471/471 candidates from whitelist layers.  
  \[Budget\] H\_global=271, pct=5.0%, pace=14, budget=14 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 117 (25.0% of 471). Stage 2 (Benefit): Picking 14 from this list.  
  \[Prune\] features.16 filter 227: score=0.106563, benefit=395577.000000  
  \[Prune\] features.16 filter 238: score=0.106617, benefit=395577.000000  
  \[Prune\] features.16 filter 73: score=0.108780, benefit=395577.000000  
  \[Prune\] features.16 filter 100: score=0.110334, benefit=395577.000000  
  \[Prune\] features.16 filter 154: score=0.110545, benefit=395577.000000  
  \[Prune\] features.16 filter 213: score=0.111637, benefit=395577.000000  
  \[Prune\] features.16 filter 148: score=0.112760, benefit=395577.000000  
  \[Prune\] features.16 filter 214: score=0.112802, benefit=395577.000000  
  \[Prune\] features.16 filter 23: score=0.112914, benefit=395577.000000  
  \[Prune\] features.16 filter 248: score=0.113813, benefit=395577.000000  
\[Global\] Round 31: Budget 14 filters in 7 chunks of \~2.  
  \> Chunk 1/7: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 274 channels at features.16  
\[surgery\] Terminal: kept=274/276 channels; lin1: 276×7×7=13524 → 274×7×7=13426  
  \> Chunk 1/7: PASSED. Acc: 0.9310 (Δ: \+0.0000)  
  \> Chunk 2/7: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 272 channels at features.16  
\[surgery\] Terminal: kept=272/274 channels; lin1: 274×7×7=13426 → 272×7×7=13328  
  \> Chunk 2/7: PASSED. Acc: 0.9320 (Δ: \+0.0010)  
  \> Chunk 3/7: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 270 channels at features.16  
\[surgery\] Terminal: kept=270/272 channels; lin1: 272×7×7=13328 → 270×7×7=13230  
  \> Chunk 3/7: PASSED. Acc: 0.9320 (Δ: \+0.0000)  
  \> Chunk 4/7: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 268 channels at features.16  
\[surgery\] Terminal: kept=268/270 channels; lin1: 270×7×7=13230 → 268×7×7=13132  
  \> Chunk 4/7: PASSED. Acc: 0.9323 (Δ: \+0.0002)  
  \> Chunk 5/7: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 266 channels at features.16  
\[surgery\] Terminal: kept=266/268 channels; lin1: 268×7×7=13132 → 266×7×7=13034  
  \> Chunk 5/7: PASSED. Acc: 0.9325 (Δ: \+0.0002)  
  \> Chunk 6/7: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 264 channels at features.16  
\[surgery\] Terminal: kept=264/266 channels; lin1: 266×7×7=13034 → 264×7×7=12936  
  \> Chunk 6/7: PASSED. Acc: 0.9320 (Δ: \-0.0005)  
  \> Chunk 7/7: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 262 channels at features.16  
\[surgery\] Terminal: kept=262/264 channels; lin1: 264×7×7=12936 → 262×7×7=12838  
  \> Chunk 7/7: PASSED. Acc: 0.9323 (Δ: \+0.0002)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 31 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             276 → 262               −14         5.07%     14        160     
features.12             195 → 195               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             250           310           
features.12             317           356           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 31...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 32 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.8% (7.42GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 457/457 candidates from whitelist layers.  
  \[Budget\] H\_global=257, pct=5.0%, pace=13, budget=13 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 114 (25.0% of 457). Stage 2 (Benefit): Picking 13 from this list.  
  \[Prune\] features.16 filter 148: score=0.105896, benefit=395577.031250  
  \[Prune\] features.16 filter 206: score=0.106180, benefit=395577.031250  
  \[Prune\] features.16 filter 143: score=0.108323, benefit=395577.031250  
  \[Prune\] features.16 filter 207: score=0.109120, benefit=395577.031250  
  \[Prune\] features.16 filter 235: score=0.113752, benefit=395577.031250  
  \[Prune\] features.16 filter 225: score=0.114101, benefit=395577.031250  
  \[Prune\] features.16 filter 45: score=0.114548, benefit=395577.031250  
  \[Prune\] features.16 filter 128: score=0.115542, benefit=395577.031250  
  \[Prune\] features.16 filter 223: score=0.115662, benefit=395577.031250  
  \[Prune\] features.16 filter 46: score=0.116238, benefit=395577.031250  
\[Global\] Round 32: Budget 13 filters in 7 chunks of \~2.  
  \> Chunk 1/7: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 260 channels at features.16  
\[surgery\] Terminal: kept=260/262 channels; lin1: 262×7×7=12838 → 260×7×7=12740  
  \> Chunk 1/7: PASSED. Acc: 0.9323 (Δ: \+0.0000)  
  \> Chunk 2/7: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 258 channels at features.16  
\[surgery\] Terminal: kept=258/260 channels; lin1: 260×7×7=12740 → 258×7×7=12642  
  \> Chunk 2/7: PASSED. Acc: 0.9325 (Δ: \+0.0002)  
  \> Chunk 3/7: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 256 channels at features.16  
\[surgery\] Terminal: kept=256/258 channels; lin1: 258×7×7=12642 → 256×7×7=12544  
  \> Chunk 3/7: PASSED. Acc: 0.9327 (Δ: \+0.0002)  
  \> Chunk 4/7: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 254 channels at features.16  
\[surgery\] Terminal: kept=254/256 channels; lin1: 256×7×7=12544 → 254×7×7=12446  
  \> Chunk 4/7: PASSED. Acc: 0.9327 (Δ: \+0.0000)  
  \> Chunk 5/7: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 252 channels at features.16  
\[surgery\] Terminal: kept=252/254 channels; lin1: 254×7×7=12446 → 252×7×7=12348  
  \> Chunk 5/7: PASSED. Acc: 0.9330 (Δ: \+0.0003)  
  \> Chunk 6/7: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 250 channels at features.16  
\[surgery\] Terminal: kept=250/252 channels; lin1: 252×7×7=12348 → 250×7×7=12250  
  \> Chunk 6/7: PASSED. Acc: 0.9335 (Δ: \+0.0005)  
  \> Chunk 7/7: Proposing 1 filters...  
\[surgery\] Resized ChannelGate mask: 249 channels at features.16  
\[surgery\] Terminal: kept=249/250 channels; lin1: 250×7×7=12250 → 249×7×7=12201  
  \> Chunk 7/7: PASSED. Acc: 0.9333 (Δ: \-0.0002)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 32 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             262 → 249               −13         4.96%     13        160     
features.12             195 → 195               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             263           323           
features.12             317           356           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Plateau\] Deferred commit: recompiling once for all plateaus hit this round...  
  \[Plateau\] Recompilation complete. Saved 6 redundant recompiles.  
  \[Recompile\] Deferred recompilation after round 32...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 33 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.7% (7.41GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 444/444 candidates from whitelist layers.  
  \[Budget\] H\_global=244, pct=5.0%, pace=13, budget=13 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 111 (25.0% of 444). Stage 2 (Benefit): Picking 13 from this list.  
  \[Prune\] features.16 filter 198: score=0.087220, benefit=395577.000000  
  \[Prune\] features.16 filter 43: score=0.094523, benefit=395577.000000  
  \[Prune\] features.16 filter 99: score=0.096103, benefit=395577.000000  
  \[Prune\] features.16 filter 215: score=0.096669, benefit=395577.000000  
  \[Prune\] features.16 filter 231: score=0.096876, benefit=395577.000000  
  \[Prune\] features.16 filter 45: score=0.096967, benefit=395577.000000  
  \[Prune\] features.16 filter 143: score=0.097089, benefit=395577.000000  
  \[Prune\] features.16 filter 213: score=0.097584, benefit=395577.000000  
  \[Prune\] features.16 filter 167: score=0.097992, benefit=395577.000000  
  \[Prune\] features.16 filter 201: score=0.098720, benefit=395577.000000  
\[Global\] Round 33: Budget 13 filters in 7 chunks of \~2.  
  \> Chunk 1/7: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 247 channels at features.16  
\[surgery\] Terminal: kept=247/249 channels; lin1: 249×7×7=12201 → 247×7×7=12103  
  \> Chunk 1/7: PASSED. Acc: 0.9330 (Δ: \-0.0002)  
  \> Chunk 2/7: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 245 channels at features.16  
\[surgery\] Terminal: kept=245/247 channels; lin1: 247×7×7=12103 → 245×7×7=12005  
  \> Chunk 2/7: PASSED. Acc: 0.9333 (Δ: \+0.0002)  
  \> Chunk 3/7: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 243 channels at features.16  
\[surgery\] Terminal: kept=243/245 channels; lin1: 245×7×7=12005 → 243×7×7=11907  
  \> Chunk 3/7: PASSED. Acc: 0.9307 (Δ: \-0.0025)  
  \> Chunk 4/7: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 241 channels at features.16  
\[surgery\] Terminal: kept=241/243 channels; lin1: 243×7×7=11907 → 241×7×7=11809  
  \> Chunk 4/7: PASSED. Acc: 0.9295 (Δ: \-0.0012)  
  \> Chunk 5/7: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 239 channels at features.16  
\[surgery\] Terminal: kept=239/241 channels; lin1: 241×7×7=11809 → 239×7×7=11711  
  \> Chunk 5/7: PASSED. Acc: 0.9307 (Δ: \+0.0012)  
  \> Chunk 6/7: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 237 channels at features.16  
\[surgery\] Terminal: kept=237/239 channels; lin1: 239×7×7=11711 → 237×7×7=11613  
  \> Chunk 6/7: PASSED. Acc: 0.9307 (Δ: \+0.0000)  
  \> Chunk 7/7: Proposing 1 filters...  
\[surgery\] Resized ChannelGate mask: 236 channels at features.16  
\[surgery\] Terminal: kept=236/237 channels; lin1: 237×7×7=11613 → 236×7×7=11564  
  \> Chunk 7/7: PASSED. Acc: 0.9307 (Δ: \+0.0000)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 33 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             249 → 236               −13         5.22%     13        160     
features.12             195 → 195               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             276           336           
features.12             317           356           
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
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.7% (7.40GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 431/431 candidates from whitelist layers.  
  \[Budget\] H\_global=231, pct=5.0%, pace=12, budget=12 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 107 (25.0% of 431). Stage 2 (Benefit): Picking 12 from this list.  
  \[Prune\] features.16 filter 138: score=0.091363, benefit=395577.000000  
  \[Prune\] features.16 filter 220: score=0.091995, benefit=395577.000000  
  \[Prune\] features.16 filter 95: score=0.092174, benefit=395577.000000  
  \[Prune\] features.16 filter 43: score=0.092489, benefit=395577.000000  
  \[Prune\] features.16 filter 161: score=0.092981, benefit=395577.000000  
  \[Prune\] features.16 filter 206: score=0.093207, benefit=395577.000000  
  \[Prune\] features.16 filter 204: score=0.095204, benefit=395577.000000  
  \[Prune\] features.16 filter 193: score=0.095943, benefit=395577.000000  
  \[Prune\] features.16 filter 71: score=0.098021, benefit=395577.000000  
  \[Prune\] features.16 filter 60: score=0.098978, benefit=395577.000000  
\[Global\] Round 34: Budget 12 filters in 6 chunks of \~2.  
  \> Chunk 1/6: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 234 channels at features.16  
\[surgery\] Terminal: kept=234/236 channels; lin1: 236×7×7=11564 → 234×7×7=11466  
  \> Chunk 1/6: PASSED. Acc: 0.9315 (Δ: \+0.0008)  
  \> Chunk 2/6: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 232 channels at features.16  
\[surgery\] Terminal: kept=232/234 channels; lin1: 234×7×7=11466 → 232×7×7=11368  
  \> Chunk 2/6: PASSED. Acc: 0.9325 (Δ: \+0.0010)  
  \> Chunk 3/6: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 230 channels at features.16  
\[surgery\] Terminal: kept=230/232 channels; lin1: 232×7×7=11368 → 230×7×7=11270  
  \> Chunk 3/6: PASSED. Acc: 0.9325 (Δ: \+0.0000)  
  \> Chunk 4/6: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 228 channels at features.16  
\[surgery\] Terminal: kept=228/230 channels; lin1: 230×7×7=11270 → 228×7×7=11172  
  \> Chunk 4/6: PASSED. Acc: 0.9323 (Δ: \-0.0002)  
  \> Chunk 5/6: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 226 channels at features.16  
\[surgery\] Terminal: kept=226/228 channels; lin1: 228×7×7=11172 → 226×7×7=11074  
  \> Chunk 5/6: PASSED. Acc: 0.9323 (Δ: \+0.0000)  
  \> Chunk 6/6: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 224 channels at features.16  
\[surgery\] Terminal: kept=224/226 channels; lin1: 226×7×7=11074 → 224×7×7=10976  
  \> Chunk 6/6: PASSED. Acc: 0.9320 (Δ: \-0.0002)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 34 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             236 → 224               −12         5.08%     12        160     
features.12             195 → 195               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             288           348           
features.12             317           356           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Plateau\] Deferred commit: recompiling once for all plateaus hit this round...  
✅ plateau commit: recompiled eval graph \+ warm-up  
  \[Plateau\] Recompilation complete. Saved 5 redundant recompiles.  
  \[Recompile\] Deferred recompilation after round 34...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 35 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.7% (7.39GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 419/419 candidates from whitelist layers.  
  \[Budget\] H\_global=219, pct=5.0%, pace=11, budget=11 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 104 (25.0% of 419). Stage 2 (Benefit): Picking 11 from this list.  
  \[Prune\] features.16 filter 156: score=0.087991, benefit=395577.000000  
  \[Prune\] features.16 filter 199: score=0.090025, benefit=395577.000000  
  \[Prune\] features.16 filter 197: score=0.092603, benefit=395577.000000  
  \[Prune\] features.16 filter 187: score=0.092907, benefit=395577.000000  
  \[Prune\] features.16 filter 59: score=0.094583, benefit=395577.000000  
  \[Prune\] features.16 filter 69: score=0.095397, benefit=395577.000000  
  \[Prune\] features.16 filter 29: score=0.098271, benefit=395577.000000  
  \[Prune\] features.16 filter 179: score=0.098425, benefit=395577.000000  
  \[Prune\] features.16 filter 17: score=0.098589, benefit=395577.000000  
  \[Prune\] features.16 filter 202: score=0.098618, benefit=395577.000000  
\[Global\] Round 35: Budget 11 filters in 6 chunks of \~2.  
  \> Chunk 1/6: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 222 channels at features.16  
\[surgery\] Terminal: kept=222/224 channels; lin1: 224×7×7=10976 → 222×7×7=10878  
  \> Chunk 1/6: PASSED. Acc: 0.9323 (Δ: \+0.0002)  
  \> Chunk 2/6: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 220 channels at features.16  
\[surgery\] Terminal: kept=220/222 channels; lin1: 222×7×7=10878 → 220×7×7=10780  
  \> Chunk 2/6: PASSED. Acc: 0.9317 (Δ: \-0.0005)  
  \> Chunk 3/6: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 218 channels at features.16  
\[surgery\] Terminal: kept=218/220 channels; lin1: 220×7×7=10780 → 218×7×7=10682  
  \> Chunk 3/6: PASSED. Acc: 0.9320 (Δ: \+0.0003)  
  \> Chunk 4/6: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 216 channels at features.16  
\[surgery\] Terminal: kept=216/218 channels; lin1: 218×7×7=10682 → 216×7×7=10584  
  \> Chunk 4/6: PASSED. Acc: 0.9317 (Δ: \-0.0003)  
  \> Chunk 5/6: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 214 channels at features.16  
\[surgery\] Terminal: kept=214/216 channels; lin1: 216×7×7=10584 → 214×7×7=10486  
  \> Chunk 5/6: PASSED. Acc: 0.9297 (Δ: \-0.0020)  
  \> Chunk 6/6: Proposing 1 filters...  
\[surgery\] Resized ChannelGate mask: 213 channels at features.16  
\[surgery\] Terminal: kept=213/214 channels; lin1: 214×7×7=10486 → 213×7×7=10437  
  \> Chunk 6/6: PASSED. Acc: 0.9313 (Δ: \+0.0015)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 35 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             224 → 213               −11         4.91%     11        160     
features.12             195 → 195               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             299           359           
features.12             317           356           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 35...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 36 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.7% (7.38GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 408/408 candidates from whitelist layers.  
  \[Budget\] H\_global=208, pct=5.0%, pace=11, budget=11 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 102 (25.0% of 408). Stage 2 (Benefit): Picking 11 from this list.  
  \[Prune\] features.16 filter 180: score=0.090196, benefit=395577.000000  
  \[Prune\] features.16 filter 189: score=0.090273, benefit=395577.000000  
  \[Prune\] features.16 filter 173: score=0.094510, benefit=395577.000000  
  \[Prune\] features.16 filter 75: score=0.094853, benefit=395577.000000  
  \[Prune\] features.16 filter 159: score=0.094944, benefit=395577.000000  
  \[Prune\] features.16 filter 51: score=0.096546, benefit=395577.000000  
  \[Prune\] features.16 filter 48: score=0.097565, benefit=395577.000000  
  \[Prune\] features.16 filter 192: score=0.098246, benefit=395577.000000  
  \[Prune\] features.16 filter 185: score=0.098699, benefit=395577.000000  
  \[Prune\] features.16 filter 150: score=0.099327, benefit=395577.000000  
\[Global\] Round 36: Budget 11 filters in 6 chunks of \~2.  
  \> Chunk 1/6: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 211 channels at features.16  
\[surgery\] Terminal: kept=211/213 channels; lin1: 213×7×7=10437 → 211×7×7=10339  
  \> Chunk 1/6: PASSED. Acc: 0.9310 (Δ: \-0.0002)  
  \> Chunk 2/6: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 209 channels at features.16  
\[surgery\] Terminal: kept=209/211 channels; lin1: 211×7×7=10339 → 209×7×7=10241  
  \> Chunk 2/6: PASSED. Acc: 0.9310 (Δ: \+0.0000)  
  \> Chunk 3/6: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 207 channels at features.16  
\[surgery\] Terminal: kept=207/209 channels; lin1: 209×7×7=10241 → 207×7×7=10143  
  \> Chunk 3/6: PASSED. Acc: 0.9305 (Δ: \-0.0005)  
  \> Chunk 4/6: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 205 channels at features.16  
\[surgery\] Terminal: kept=205/207 channels; lin1: 207×7×7=10143 → 205×7×7=10045  
  \> Chunk 4/6: PASSED. Acc: 0.9320 (Δ: \+0.0015)  
  \> Chunk 5/6: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 203 channels at features.16  
\[surgery\] Terminal: kept=203/205 channels; lin1: 205×7×7=10045 → 203×7×7=9947  
  \> Chunk 5/6: PASSED. Acc: 0.9310 (Δ: \-0.0010)  
  \> Chunk 6/6: Proposing 1 filters...  
\[surgery\] Resized ChannelGate mask: 202 channels at features.16  
\[surgery\] Terminal: kept=202/203 channels; lin1: 203×7×7=9947 → 202×7×7=9898  
  \> Chunk 6/6: PASSED. Acc: 0.9303 (Δ: \-0.0008)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 36 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             213 → 202               −11         5.16%     11        160     
features.12             195 → 195               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             310           370           
features.12             317           356           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 36...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 37 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.6% (7.37GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 397/397 candidates from whitelist layers.  
  \[Budget\] H\_global=197, pct=5.0%, pace=10, budget=10 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 99 (25.0% of 397). Stage 2 (Benefit): Picking 10 from this list.  
  \[Prune\] features.16 filter 154: score=0.091434, benefit=395577.000000  
  \[Prune\] features.16 filter 65: score=0.096045, benefit=395577.000000  
  \[Prune\] features.16 filter 146: score=0.096138, benefit=395577.000000  
  \[Prune\] features.16 filter 177: score=0.097561, benefit=395577.000000  
  \[Prune\] features.16 filter 2: score=0.100582, benefit=395577.000000  
  \[Prune\] features.16 filter 52: score=0.101857, benefit=395577.000000  
  \[Prune\] features.16 filter 36: score=0.103247, benefit=395577.000000  
  \[Prune\] features.16 filter 189: score=0.103752, benefit=395577.000000  
  \[Prune\] features.16 filter 55: score=0.105443, benefit=395577.000000  
  \[Prune\] features.16 filter 171: score=0.107706, benefit=395577.000000  
\[Global\] Round 37: Budget 10 filters in 5 chunks of \~2.  
  \> Chunk 1/5: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 200 channels at features.16  
\[surgery\] Terminal: kept=200/202 channels; lin1: 202×7×7=9898 → 200×7×7=9800  
  \> Chunk 1/5: PASSED. Acc: 0.9313 (Δ: \+0.0010)  
  \> Chunk 2/5: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 198 channels at features.16  
\[surgery\] Terminal: kept=198/200 channels; lin1: 200×7×7=9800 → 198×7×7=9702  
  \> Chunk 2/5: PASSED. Acc: 0.9313 (Δ: \+0.0000)  
  \> Chunk 3/5: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 196 channels at features.16  
\[surgery\] Terminal: kept=196/198 channels; lin1: 198×7×7=9702 → 196×7×7=9604  
  \> Chunk 3/5: PASSED. Acc: 0.9313 (Δ: \+0.0000)  
  \> Chunk 4/5: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 194 channels at features.16  
\[surgery\] Terminal: kept=194/196 channels; lin1: 196×7×7=9604 → 194×7×7=9506  
  \> Chunk 4/5: PASSED. Acc: 0.9315 (Δ: \+0.0002)  
  \> Chunk 5/5: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 192 channels at features.16  
\[surgery\] Terminal: kept=192/194 channels; lin1: 194×7×7=9506 → 192×7×7=9408  
  \> Chunk 5/5: PASSED. Acc: 0.9305 (Δ: \-0.0010)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 37 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             202 → 192               −10         4.95%     10        160     
features.12             195 → 195               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             320           380           
features.12             317           356           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Plateau\] Deferred commit: recompiling once for all plateaus hit this round...  
✅ plateau commit: recompiled eval graph \+ warm-up  
  \[Plateau\] Recompilation complete. Saved 4 redundant recompiles.  
  \[Recompile\] Deferred recompilation after round 37...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 38 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.6% (7.37GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 387/387 candidates from whitelist layers.  
  \[Budget\] H\_global=187, pct=5.0%, pace=10, budget=10 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 96 (25.0% of 387). Stage 2 (Benefit): Picking 10 from this list.  
  \[Prune\] features.16 filter 141: score=0.093277, benefit=395577.000000  
  \[Prune\] features.16 filter 35: score=0.100332, benefit=395577.000000  
  \[Prune\] features.16 filter 180: score=0.101374, benefit=395577.000000  
  \[Prune\] features.16 filter 52: score=0.102498, benefit=395577.000000  
  \[Prune\] features.16 filter 164: score=0.104621, benefit=395577.000000  
  \[Prune\] features.16 filter 134: score=0.107669, benefit=395577.000000  
  \[Prune\] features.16 filter 176: score=0.107896, benefit=395577.000000  
  \[Prune\] features.16 filter 9: score=0.108966, benefit=395577.000000  
  \[Prune\] features.16 filter 7: score=0.111795, benefit=395577.000000  
  \[Prune\] features.16 filter 153: score=0.115204, benefit=395577.000000  
\[Global\] Round 38: Budget 10 filters in 5 chunks of \~2.  
  \> Chunk 1/5: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 190 channels at features.16  
\[surgery\] Terminal: kept=190/192 channels; lin1: 192×7×7=9408 → 190×7×7=9310  
  \> Chunk 1/5: PASSED. Acc: 0.9303 (Δ: \-0.0002)  
  \> Chunk 2/5: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 188 channels at features.16  
\[surgery\] Terminal: kept=188/190 channels; lin1: 190×7×7=9310 → 188×7×7=9212  
  \> Chunk 2/5: PASSED. Acc: 0.9310 (Δ: \+0.0008)  
  \> Chunk 3/5: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 186 channels at features.16  
\[surgery\] Terminal: kept=186/188 channels; lin1: 188×7×7=9212 → 186×7×7=9114  
  \> Chunk 3/5: PASSED. Acc: 0.9313 (Δ: \+0.0002)  
  \> Chunk 4/5: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 184 channels at features.16  
\[surgery\] Terminal: kept=184/186 channels; lin1: 186×7×7=9114 → 184×7×7=9016  
  \> Chunk 4/5: PASSED. Acc: 0.9315 (Δ: \+0.0002)  
  \> Chunk 5/5: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 182 channels at features.16  
\[surgery\] Terminal: kept=182/184 channels; lin1: 184×7×7=9016 → 182×7×7=8918  
  \> Chunk 5/5: PASSED. Acc: 0.9310 (Δ: \-0.0005)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 38 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             192 → 182               −10         5.21%     10        160     
features.12             195 → 195               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             330           390           
features.12             317           356           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 38...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 39 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.6% (7.36GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 377/377 candidates from whitelist layers.  
  \[Budget\] H\_global=177, pct=5.0%, pace=9, budget=9 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 94 (25.0% of 377). Stage 2 (Benefit): Picking 9 from this list.  
  \[Prune\] features.16 filter 172: score=0.099240, benefit=395577.000000  
  \[Prune\] features.16 filter 49: score=0.099858, benefit=395577.000000  
  \[Prune\] features.16 filter 157: score=0.101860, benefit=395577.000000  
  \[Prune\] features.16 filter 130: score=0.104472, benefit=395577.000000  
  \[Prune\] features.16 filter 168: score=0.107541, benefit=395577.000000  
  \[Prune\] features.16 filter 155: score=0.113135, benefit=395577.000000  
  \[Prune\] features.16 filter 147: score=0.114416, benefit=395577.000000  
  \[Prune\] features.16 filter 40: score=0.114539, benefit=395577.000000  
  \[Prune\] features.16 filter 105: score=0.115121, benefit=395577.000000  
\[Global\] Round 39: Budget 9 filters in 5 chunks of \~2.  
  \> Chunk 1/5: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 180 channels at features.16  
\[surgery\] Terminal: kept=180/182 channels; lin1: 182×7×7=8918 → 180×7×7=8820  
  \> Chunk 1/5: PASSED. Acc: 0.9305 (Δ: \-0.0005)  
  \> Chunk 2/5: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 178 channels at features.16  
\[surgery\] Terminal: kept=178/180 channels; lin1: 180×7×7=8820 → 178×7×7=8722  
  \> Chunk 2/5: PASSED. Acc: 0.9303 (Δ: \-0.0002)  
  \> Chunk 3/5: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 176 channels at features.16  
\[surgery\] Terminal: kept=176/178 channels; lin1: 178×7×7=8722 → 176×7×7=8624  
  \> Chunk 3/5: PASSED. Acc: 0.9297 (Δ: \-0.0005)  
  \> Chunk 4/5: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 174 channels at features.16  
\[surgery\] Terminal: kept=174/176 channels; lin1: 176×7×7=8624 → 174×7×7=8526  
  \> Chunk 4/5: PASSED. Acc: 0.9305 (Δ: \+0.0008)  
  \> Chunk 5/5: Proposing 1 filters...  
\[surgery\] Resized ChannelGate mask: 173 channels at features.16  
\[surgery\] Terminal: kept=173/174 channels; lin1: 174×7×7=8526 → 173×7×7=8477  
  \> Chunk 5/5: PASSED. Acc: 0.9300 (Δ: \-0.0005)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 39 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             182 → 173               −9          4.95%     9         160     
features.12             195 → 195               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             339           399           
features.12             317           356           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 39...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 40 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.6% (7.35GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 368/368 candidates from whitelist layers.  
  \[Budget\] H\_global=168, pct=5.0%, pace=9, budget=9 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 92 (25.0% of 368). Stage 2 (Benefit): Picking 9 from this list.  
  \[Prune\] features.12 filter 91: score=0.331394, benefit=2070892.000000  
  \[Prune\] features.12 filter 185: score=0.333333, benefit=2070892.000000  
  \[Prune\] features.16 filter 127: score=0.101603, benefit=395577.000000  
  \[Prune\] features.16 filter 161: score=0.107219, benefit=395577.000000  
  \[Prune\] features.16 filter 150: score=0.110420, benefit=395577.000000  
  \[Prune\] features.16 filter 138: score=0.112718, benefit=395577.000000  
  \[Prune\] features.16 filter 103: score=0.113533, benefit=395577.000000  
  \[Prune\] features.16 filter 143: score=0.113705, benefit=395577.000000  
  \[Prune\] features.16 filter 55: score=0.115651, benefit=395577.000000  
\[Global\] Round 40: Budget 9 filters in 5 chunks of \~2.  
  \> Chunk 1/5: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 193 channels at features.12  
  \> Chunk 1/5: PASSED. Acc: 0.9315 (Δ: \+0.0015)  
  \> Chunk 2/5: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 171 channels at features.16  
\[surgery\] Terminal: kept=171/173 channels; lin1: 173×7×7=8477 → 171×7×7=8379  
  \> Chunk 2/5: PASSED. Acc: 0.9317 (Δ: \+0.0002)  
  \> Chunk 3/5: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 169 channels at features.16  
\[surgery\] Terminal: kept=169/171 channels; lin1: 171×7×7=8379 → 169×7×7=8281  
  \> Chunk 3/5: PASSED. Acc: 0.9307 (Δ: \-0.0010)  
  \> Chunk 4/5: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 167 channels at features.16  
\[surgery\] Terminal: kept=167/169 channels; lin1: 169×7×7=8281 → 167×7×7=8183  
  \> Chunk 4/5: PASSED. Acc: 0.9300 (Δ: \-0.0007)  
  \> Chunk 5/5: Proposing 1 filters...  
\[surgery\] Resized ChannelGate mask: 166 channels at features.16  
\[surgery\] Terminal: kept=166/167 channels; lin1: 167×7×7=8183 → 166×7×7=8134  
  \> Chunk 5/5: PASSED. Acc: 0.9295 (Δ: \-0.0005)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 40 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             173 → 166               −7          4.05%     7         160     
features.12             195 → 193               −2          1.03%     2         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             346           406           
features.12             319           358           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 40...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 41 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.6% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 359/359 candidates from whitelist layers.  
  \[Budget\] H\_global=159, pct=5.0%, pace=8, budget=8 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 89 (25.0% of 359). Stage 2 (Benefit): Picking 8 from this list.  
  \[Prune\] features.12 filter 179: score=0.272602, benefit=2067496.375000  
  \[Prune\] features.12 filter 68: score=0.280841, benefit=2067496.375000  
  \[Prune\] features.12 filter 110: score=0.280996, benefit=2067496.375000  
  \[Prune\] features.12 filter 55: score=0.286961, benefit=2067496.375000  
  \[Prune\] features.12 filter 25: score=0.291389, benefit=2067496.375000  
  \[Prune\] features.12 filter 154: score=0.292446, benefit=2067496.375000  
  \[Prune\] features.12 filter 156: score=0.298449, benefit=2067496.375000  
  \[Prune\] features.12 filter 51: score=0.300960, benefit=2067496.375000  
\[Global\] Round 41: Budget 8 filters in 4 chunks of \~2.  
  \> Chunk 1/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 191 channels at features.12  
  \> Chunk 1/4: PASSED. Acc: 0.9310 (Δ: \+0.0015)  
  \> Chunk 2/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 189 channels at features.12  
  \> Chunk 2/4: PASSED. Acc: 0.9313 (Δ: \+0.0002)  
  \> Chunk 3/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 187 channels at features.12  
  \> Chunk 3/4: PASSED. Acc: 0.9320 (Δ: \+0.0008)  
  \> Chunk 4/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 185 channels at features.12  
  \> Chunk 4/4: PASSED. Acc: 0.9315 (Δ: \-0.0005)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 41 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             166 → 166               −0          0.00%     0         160     
features.12             193 → 185               −8          4.15%     8         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             346           406           
features.12             327           366           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 41...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 42 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.6% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 351/351 candidates from whitelist layers.  
  \[Budget\] H\_global=151, pct=5.0%, pace=8, budget=8 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 87 (25.0% of 351). Stage 2 (Benefit): Picking 8 from this list.  
  \[Prune\] features.12 filter 106: score=0.261749, benefit=2067496.250000  
  \[Prune\] features.12 filter 149: score=0.269080, benefit=2067496.250000  
  \[Prune\] features.12 filter 50: score=0.275052, benefit=2067496.250000  
  \[Prune\] features.12 filter 151: score=0.277473, benefit=2067496.250000  
  \[Prune\] features.12 filter 166: score=0.291672, benefit=2067496.250000  
  \[Prune\] features.12 filter 158: score=0.292186, benefit=2067496.250000  
  \[Prune\] features.12 filter 135: score=0.292852, benefit=2067496.250000  
  \[Prune\] features.12 filter 7: score=0.294430, benefit=2067496.250000  
\[Global\] Round 42: Budget 8 filters in 4 chunks of \~2.  
  \> Chunk 1/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 183 channels at features.12  
  \> Chunk 1/4: PASSED. Acc: 0.9325 (Δ: \+0.0010)  
  \> Chunk 2/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 181 channels at features.12  
  \> Chunk 2/4: PASSED. Acc: 0.9323 (Δ: \-0.0002)  
  \> Chunk 3/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 179 channels at features.12  
  \> Chunk 3/4: PASSED. Acc: 0.9325 (Δ: \+0.0002)  
  \> Chunk 4/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 177 channels at features.12  
  \> Chunk 4/4: PASSED. Acc: 0.9337 (Δ: \+0.0012)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 42 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             166 → 166               −0          0.00%     0         160     
features.12             185 → 177               −8          4.32%     8         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             346           406           
features.12             335           374           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 42...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 43 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.6% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 343/343 candidates from whitelist layers.  
  \[Budget\] H\_global=143, pct=5.0%, pace=8, budget=8 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 85 (25.0% of 343). Stage 2 (Benefit): Picking 8 from this list.  
  \[Prune\] features.12 filter 146: score=0.243815, benefit=2067496.250000  
  \[Prune\] features.12 filter 159: score=0.245143, benefit=2067496.250000  
  \[Prune\] features.12 filter 132: score=0.255898, benefit=2067496.250000  
  \[Prune\] features.12 filter 152: score=0.256452, benefit=2067496.250000  
  \[Prune\] features.12 filter 2: score=0.256645, benefit=2067496.250000  
  \[Prune\] features.12 filter 89: score=0.262195, benefit=2067496.250000  
  \[Prune\] features.12 filter 169: score=0.264510, benefit=2067496.250000  
  \[Prune\] features.12 filter 137: score=0.266992, benefit=2067496.250000  
\[Global\] Round 43: Budget 8 filters in 4 chunks of \~2.  
  \> Chunk 1/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 175 channels at features.12  
  \> Chunk 1/4: PASSED. Acc: 0.9340 (Δ: \+0.0003)  
  \> Chunk 2/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 173 channels at features.12  
  \> Chunk 2/4: PASSED. Acc: 0.9325 (Δ: \-0.0015)  
  \> Chunk 3/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 171 channels at features.12  
  \> Chunk 3/4: PASSED. Acc: 0.9310 (Δ: \-0.0015)  
  \> Chunk 4/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 169 channels at features.12  
  \> Chunk 4/4: PASSED. Acc: 0.9300 (Δ: \-0.0010)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 43 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             166 → 166               −0          0.00%     0         160     
features.12             177 → 169               −8          4.52%     8         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             346           406           
features.12             343           382           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 43...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 44 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.6% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 335/335 candidates from whitelist layers.  
  \[Budget\] H\_global=135, pct=5.0%, pace=7, budget=7 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 83 (25.0% of 335). Stage 2 (Benefit): Picking 7 from this list.  
  \[Prune\] features.12 filter 147: score=0.224231, benefit=2067496.250000  
  \[Prune\] features.12 filter 162: score=0.227344, benefit=2067496.250000  
  \[Prune\] features.12 filter 134: score=0.227522, benefit=2067496.250000  
  \[Prune\] features.12 filter 145: score=0.239001, benefit=2067496.250000  
  \[Prune\] features.12 filter 43: score=0.239292, benefit=2067496.250000  
  \[Prune\] features.12 filter 118: score=0.250031, benefit=2067496.250000  
  \[Prune\] features.12 filter 65: score=0.251131, benefit=2067496.250000  
\[Global\] Round 44: Budget 7 filters in 4 chunks of \~2.  
  \> Chunk 1/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 167 channels at features.12  
  \> Chunk 1/4: PASSED. Acc: 0.9303 (Δ: \+0.0002)  
  \> Chunk 2/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 165 channels at features.12  
  \> Chunk 2/4: PASSED. Acc: 0.9305 (Δ: \+0.0002)  
  \> Chunk 3/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 163 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0132 \< threshold 0.0170 ✓  
       \- Per-class drop: 0.0330 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 3/4: PASSED. Acc: 0.9283 (Δ: \-0.0022)  
  \> Chunk 4/4: Proposing 1 filters...  
\[surgery\] Resized ChannelGate mask: 162 channels at features.12  
  \> Chunk 4/4: PASSED. Acc: 0.9273 (Δ: \-0.0010)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 44 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             166 → 166               −0          0.00%     0         160     
features.12             169 → 162               −7          4.14%     7         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             346           406           
features.12             350           389           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 44...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 45 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.6% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 328/328 candidates from whitelist layers.  
  \[Budget\] H\_global=128, pct=5.0%, pace=7, budget=7 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 82 (25.0% of 328). Stage 2 (Benefit): Picking 7 from this list.  
  \[Prune\] features.12 filter 116: score=0.233627, benefit=2067496.250000  
  \[Prune\] features.12 filter 64: score=0.233899, benefit=2067496.250000  
  \[Prune\] features.12 filter 138: score=0.236337, benefit=2067496.250000  
  \[Prune\] features.12 filter 133: score=0.240308, benefit=2067496.250000  
  \[Prune\] features.12 filter 1: score=0.241338, benefit=2067496.250000  
  \[Prune\] features.12 filter 143: score=0.243969, benefit=2067496.250000  
  \[Prune\] features.12 filter 22: score=0.253405, benefit=2067496.250000  
\[Global\] Round 45: Budget 7 filters in 4 chunks of \~2.  
  \> Chunk 1/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 160 channels at features.12  
  \> Chunk 1/4: PASSED. Acc: 0.9293 (Δ: \+0.0020)  
  \> Chunk 2/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 158 channels at features.12  
  \> Chunk 2/4: PASSED. Acc: 0.9293 (Δ: \+0.0000)  
  \> Chunk 3/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 156 channels at features.12  
  \> Chunk 3/4: PASSED. Acc: 0.9295 (Δ: \+0.0002)  
  \> Chunk 4/4: Proposing 1 filters...  
\[surgery\] Resized ChannelGate mask: 155 channels at features.12  
  \> Chunk 4/4: PASSED. Acc: 0.9295 (Δ: \+0.0000)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 45 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             166 → 166               −0          0.00%     0         160     
features.12             162 → 155               −7          4.32%     7         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             346           406           
features.12             357           396           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Plateau\] Deferred commit: recompiling once for all plateaus hit this round...  
  \[Plateau\] Recompilation complete. Saved 3 redundant recompiles.  
  \[Recompile\] Deferred recompilation after round 45...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 46 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.6% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 321/321 candidates from whitelist layers.  
  \[Budget\] H\_global=121, pct=5.0%, pace=7, budget=7 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 80 (25.0% of 321). Stage 2 (Benefit): Picking 7 from this list.  
  \[Prune\] features.12 filter 133: score=0.178869, benefit=2067496.250000  
  \[Prune\] features.12 filter 129: score=0.182658, benefit=2067496.250000  
  \[Prune\] features.12 filter 137: score=0.189377, benefit=2067496.250000  
  \[Prune\] features.12 filter 21: score=0.198042, benefit=2067496.250000  
  \[Prune\] features.12 filter 120: score=0.217478, benefit=2067496.250000  
  \[Prune\] features.12 filter 154: score=0.219515, benefit=2067496.250000  
  \[Prune\] features.12 filter 28: score=0.221145, benefit=2067496.250000  
\[Global\] Round 46: Budget 7 filters in 4 chunks of \~2.  
  \> Chunk 1/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 153 channels at features.12  
  \> Chunk 1/4: PASSED. Acc: 0.9290 (Δ: \-0.0005)  
  \> Chunk 2/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 151 channels at features.12  
  \> Chunk 2/4: PASSED. Acc: 0.9297 (Δ: \+0.0007)  
  \> Chunk 3/4: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 150 channels at features.12  
  \> Chunk 3/4: PASSED. Acc: 0.9283 (Δ: \-0.0015)  
  \> Chunk 4/4: Proposing 1 filters...  
\[surgery\] Resized ChannelGate mask: 149 channels at features.12  
  \> Chunk 4/4: PASSED. Acc: 0.9280 (Δ: \-0.0002)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 46 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             166 → 166               −0          0.00%     0         160     
features.12             155 → 149               −6          3.87%     6         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             346           406           
features.12             363           402           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 46...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 47 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.6% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 315/315 candidates from whitelist layers.  
  \[Budget\] H\_global=115, pct=5.0%, pace=6, budget=6 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 78 (25.0% of 315). Stage 2 (Benefit): Picking 6 from this list.  
  \[Prune\] features.12 filter 132: score=0.194631, benefit=2067496.250000  
  \[Prune\] features.12 filter 118: score=0.220582, benefit=2067496.250000  
  \[Prune\] features.12 filter 27: score=0.224722, benefit=2067496.250000  
  \[Prune\] features.12 filter 148: score=0.225511, benefit=2067496.250000  
  \[Prune\] features.12 filter 18: score=0.227289, benefit=2067496.250000  
  \[Prune\] features.12 filter 2: score=0.235863, benefit=2067496.250000  
\[Global\] Round 47: Budget 6 filters in 3 chunks of \~2.  
  \> Chunk 1/3: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 147 channels at features.12  
  \> Chunk 1/3: PASSED. Acc: 0.9277 (Δ: \-0.0003)  
  \> Chunk 2/3: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 146 channels at features.12  
  \> Chunk 2/3: PASSED. Acc: 0.9280 (Δ: \+0.0003)  
  \> Chunk 3/3: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 144 channels at features.12  
  \> Chunk 3/3: PASSED. Acc: 0.9267 (Δ: \-0.0013)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 47 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             166 → 166               −0          0.00%     0         160     
features.12             149 → 144               −5          3.36%     5         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             346           406           
features.12             368           407           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 47...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 48 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.6% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 310/310 candidates from whitelist layers.  
  \[Budget\] H\_global=110, pct=5.0%, pace=6, budget=6 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 77 (25.0% of 310). Stage 2 (Benefit): Picking 6 from this list.  
  \[Prune\] features.12 filter 143: score=0.225511, benefit=2067496.250000  
  \[Prune\] features.12 filter 124: score=0.238695, benefit=2067496.250000  
  \[Prune\] features.12 filter 16: score=0.242651, benefit=2067496.250000  
  \[Prune\] features.12 filter 116: score=0.248063, benefit=2067496.250000  
  \[Prune\] features.12 filter 58: score=0.248501, benefit=2067496.250000  
  \[Prune\] features.12 filter 88: score=0.253010, benefit=2067496.250000  
\[Global\] Round 48: Budget 6 filters in 3 chunks of \~2.  
  \> Chunk 1/3: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 142 channels at features.12  
  \> Chunk 1/3: PASSED. Acc: 0.9260 (Δ: \-0.0007)  
  \> Chunk 2/3: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 140 channels at features.12  
  \> Chunk 2/3: PASSED. Acc: 0.9260 (Δ: \+0.0000)  
  \> Chunk 3/3: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 138 channels at features.12  
  \> Chunk 3/3: PASSED. Acc: 0.9253 (Δ: \-0.0008)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 48 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             166 → 166               −0          0.00%     0         160     
features.12             144 → 138               −6          4.17%     6         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             346           406           
features.12             374           413           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 48...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 49 / 75  
──────────────────────────────────────────────────────────────────────  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.6% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 304/304 candidates from whitelist layers.  
  \[Budget\] H\_global=104, pct=5.0%, pace=6, budget=6 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 76 (25.0% of 304). Stage 2 (Benefit): Picking 6 from this list.  
  \[Prune\] features.12 filter 57: score=0.247739, benefit=2067496.250000  
  \[Prune\] features.12 filter 86: score=0.252338, benefit=2067496.250000  
  \[Prune\] features.12 filter 5: score=0.258773, benefit=2067496.250000  
  \[Prune\] features.12 filter 38: score=0.258918, benefit=2067496.250000  
  \[Prune\] features.12 filter 43: score=0.270757, benefit=2067496.250000  
  \[Prune\] features.12 filter 72: score=0.275382, benefit=2067496.250000  
\[Global\] Round 49: Budget 6 filters in 3 chunks of \~2.  
  \> Chunk 1/3: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 136 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0180 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0237 \< threshold 0.0320 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/3: PASSED. Acc: 0.9235 (Δ: \-0.0018)  
  \> Chunk 2/3: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 134 channels at features.12  
  \> Chunk 2/3: PASSED. Acc: 0.9227 (Δ: \-0.0008)  
  \> Chunk 3/3: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 132 channels at features.12  
  \> Chunk 3/3: PASSED. Acc: 0.9227 (Δ: \+0.0000)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 49 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             166 → 166               −0          0.00%     0         160     
features.12             138 → 132               −6          4.35%     6         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             346           406           
features.12             380           419           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 49...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 50 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.12', 'features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.6% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 298/298 candidates from whitelist layers.  
  \[Budget\] H\_global=98, pct=5.0%, pace=5, budget=5 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 74 (25.0% of 298). Stage 2 (Benefit): Picking 5 from this list.  
  \[Prune\] features.12 filter 41: score=0.260023, benefit=2067496.250000  
  \[Prune\] features.12 filter 68: score=0.264327, benefit=2067496.250000  
  \[Prune\] features.12 filter 90: score=0.266003, benefit=2067496.250000  
  \[Prune\] features.12 filter 112: score=0.267919, benefit=2067496.250000  
  \[Skip\] features.12 filter 85: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 130: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 28: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 97: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 77: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 79: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 104: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 94: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 128: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 53: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 16: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 81: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 57: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 115: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 108: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 113: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 27: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 26: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 71: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 45: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 20: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 4: would violate floor (current=128, floor=128)  
  \[Prune\] features.16 filter 162: score=0.120093, benefit=267775.218750  
\[Global\] Round 50: Budget 5 filters in 3 chunks of \~2.  
  \> Chunk 1/3: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 130 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0190 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0384 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/3: PASSED. Acc: 0.9225 (Δ: \-0.0002)  
  \> Chunk 2/3: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 128 channels at features.12  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0212 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0442 (Max: 0.0600) ✓  
     Baseline: 0.9415, Current: 0.9203  
     Per-class: {0: 0.8944790959358215, 1: 0.9532496929168701}  
     Total rounds completed: 50  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.6% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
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
features.16             166 → 166               −0          0.00%     1         160     
features.12             132 → 130               −2          1.52%     2         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             346           407           
features.12             382           421           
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
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 296/296 candidates from whitelist layers.  
  \[Budget\] H\_global=96, pct=5.0%, pace=5, budget=5 (min=1, max=32)  
  \[Select\] eligible=5, active=2, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 74 (25.0% of 296). Stage 2 (Benefit): Picking 5 from this list.  
  \[Prune\] features.12 filter 88: score=0.260081, benefit=2067496.250000  
  \[Prune\] features.12 filter 110: score=0.269534, benefit=2067496.250000  
  \[Skip\] features.12 filter 83: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 28: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 128: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 95: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 75: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 77: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 102: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 92: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 126: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 16: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 52: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 79: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 106: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 113: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 56: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 26: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 111: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 27: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 69: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 60: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 44: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 20: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 13: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 4: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 74: would violate floor (current=128, floor=128)  
  \[Skip\] features.12 filter 94: would violate floor (current=128, floor=128)  
  \[Prune\] features.16 filter 125: score=0.110728, benefit=263718.000000  
  \[Prune\] features.16 filter 162: score=0.121300, benefit=263718.000000  
  \[Prune\] features.16 filter 47: score=0.131996, benefit=263718.000000  
\[Global\] Round 51: Budget 5 filters in 3 chunks of \~2.  
  \> Chunk 1/3: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 128 channels at features.12  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0187 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0277 \< threshold 0.0320 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/3: PASSED. Acc: 0.9227 (Δ: \+0.0002)  
  \> Chunk 2/3: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 164 channels at features.16  
\[surgery\] Terminal: kept=164/166 channels; lin1: 166×7×7=8134 → 164×7×7=8036  
  \> Chunk 2/3: PASSED. Acc: 0.9227 (Δ: \+0.0000)  
  \> Chunk 3/3: Proposing 1 filters...  
\[surgery\] Resized ChannelGate mask: 163 channels at features.16  
\[surgery\] Terminal: kept=163/164 channels; lin1: 164×7×7=8036 → 163×7×7=7987  
  \> Chunk 3/3: PASSED. Acc: 0.9223 (Δ: \-0.0005)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 51 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             166 → 163               −3          1.81%     3         160     
features.12             130 → 128               −2          1.54%     2         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             349           410           
features.12             384           423           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Plateau\] Deferred commit: recompiling once for all plateaus hit this round...  
✅ plateau commit: recompiled eval graph \+ warm-up  
  \[Plateau\] Recompilation complete. Saved 2 redundant recompiles.  
  \[Recompile\] Deferred recompilation after round 51...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 52 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Phase-4\] Active this round. Whitelist=\['features.16'\] | micro-chunk size=2  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 1 layers at floor: \['features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.6% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
\[Phase-4\] Shortlisted 163/163 candidates from whitelist layers.  
  \[Budget\] H\_global=91, pct=5.0%, pace=5, budget=5 (min=1, max=32)  
  \[Select\] eligible=4, active=1, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 40 (25.0% of 163). Stage 2 (Benefit): Picking 5 from this list.  
  \[Prune\] features.16 filter 150: score=0.096605, benefit=259660.828125  
  \[Prune\] features.16 filter 93: score=0.111985, benefit=259660.828125  
  \[Prune\] features.16 filter 49: score=0.122350, benefit=259660.828125  
  \[Skip\] features.16 filter 85: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 17: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 74: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 22: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 109: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 142: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 84: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 94: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 139: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 87: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 99: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 72: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 79: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 28: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 16: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 137: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 68: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 105: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 37: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 112: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 129: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 14: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 81: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 54: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 90: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 153: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 101: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 75: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 135: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 92: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 64: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 30: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 134: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 61: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 66: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 67: would violate floor (current=160, floor=160)  
  \[Skip\] features.16 filter 110: would violate floor (current=160, floor=160)  
\[Global\] Round 52: Budget 3 filters in 2 chunks of \~2.  
  \> Chunk 1/2: Proposing 2 filters...  
\[surgery\] Resized ChannelGate mask: 161 channels at features.16  
\[surgery\] Terminal: kept=161/163 channels; lin1: 163×7×7=7987 → 161×7×7=7889  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0192 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0290 \< threshold 0.0320 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/2: PASSED. Acc: 0.9223 (Δ: \+0.0000)  
  \> Chunk 2/2: Proposing 1 filters...  
\[surgery\] Resized ChannelGate mask: 160 channels at features.16  
\[surgery\] Terminal: kept=160/161 channels; lin1: 161×7×7=7889 → 160×7×7=7840  
  \> Chunk 2/2: PASSED. Acc: 0.9223 (Δ: \+0.0000)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 52 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             163 → 160               −3          1.84%     3         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 128               −0          0.00%     0         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              0             0             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Plateau\] Deferred commit: recompiling once for all plateaus hit this round...  
✅ plateau commit: recompiled eval graph \+ warm-up  
  \[Plateau\] Recompilation complete. Saved 1 redundant recompiles.  
  \[Recompile\] Deferred recompilation after round 52...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 53 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=88, pct=5.0%, pace=5, budget=5 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 112 (25.0% of 448). Stage 2 (Benefit): Picking 5 from this list.  
  \[Prune\] features.4 filter 60: score=0.038737, benefit=8580096.000000  
  \[Prune\] features.4 filter 5: score=0.048094, benefit=8580096.000000  
  \[Prune\] features.4 filter 47: score=0.088739, benefit=8580096.000000  
  \[Prune\] features.4 filter 84: score=0.092087, benefit=8580096.000000  
  \[Prune\] features.4 filter 23: score=0.109454, benefit=8580096.000000  
\[Global\] Round 53: Budget 5 filters in 2 chunks of \~4.  
  \> Chunk 1/2: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 124 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0175 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0223 \< threshold 0.0320 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/2: PASSED. Acc: 0.9240 (Δ: \+0.0018)  
  \[Soft-Lock\] features.4 locked for 1 rounds (pruned this chunk)  
  \> Chunk 2/2: No healthy filters. Skipping.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 53 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              128 → 124               −4          3.12%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              4             4             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 53...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 54 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.6% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=84, pct=5.0%, pace=5, budget=5 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 111 (25.0% of 444). Stage 2 (Benefit): Picking 5 from this list.  
  \[Prune\] features.4 filter 22: score=0.077137, benefit=8580096.000000  
  \[Prune\] features.4 filter 8: score=0.083884, benefit=8580096.000000  
  \[Prune\] features.4 filter 80: score=0.084576, benefit=8580096.000000  
  \[Prune\] features.4 filter 36: score=0.087514, benefit=8580096.000000  
  \[Prune\] features.4 filter 0: score=0.089557, benefit=8580096.000000  
\[Global\] Round 54: Budget 5 filters in 2 chunks of \~4.  
  \> Chunk 1/2: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 120 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0187 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0222 \< threshold 0.0320 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/2: PASSED. Acc: 0.9227 (Δ: \-0.0013)  
  \[Soft-Lock\] features.4 locked for 1 rounds (pruned this chunk)  
  \> Chunk 2/2: No healthy filters. Skipping.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 54 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              124 → 120               −4          3.23%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              8             8             
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 54...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 55 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.6% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=80, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 110 (25.0% of 440). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 0: score=0.060357, benefit=8580096.000000  
  \[Prune\] features.4 filter 99: score=0.073191, benefit=8580096.000000  
  \[Prune\] features.4 filter 81: score=0.084571, benefit=8580096.000000  
  \[Prune\] features.4 filter 35: score=0.087815, benefit=8580096.000000  
\[Global\] Round 55: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 116 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0217 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0370 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0217 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0370 (Max: 0.0600) ✓  
     Baseline: 0.9415, Current: 0.9197  
     Per-class: {0: 0.9287622570991516, 1: 0.9082098007202148}  
     Total rounds completed: 55  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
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
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              120 → 120               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              8             12            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 55 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (4)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 56 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=80, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 110 (25.0% of 440). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 0: score=0.060357, benefit=8580096.000000  
  \[Prune\] features.4 filter 99: score=0.078411, benefit=8580096.000000  
  \[Prune\] features.4 filter 81: score=0.096004, benefit=8580096.000000  
  \[Prune\] features.4 filter 35: score=0.099855, benefit=8580096.000000  
\[Global\] Round 56: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 116 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0217 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0359 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0217 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0359 (Max: 0.0600) ✓  
     Baseline: 0.9415, Current: 0.9197  
     Per-class: {0: 0.9278717637062073, 1: 0.9093500375747681}  
     Total rounds completed: 56  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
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
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              120 → 120               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              8             16            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 56 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (4)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 57 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=80, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 110 (25.0% of 440). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 0: score=0.060357, benefit=8580096.000000  
  \[Prune\] features.4 filter 99: score=0.084499, benefit=8580096.000000  
  \[Prune\] features.4 filter 81: score=0.085790, benefit=8580096.000000  
  \[Prune\] features.4 filter 35: score=0.098373, benefit=8580096.000000  
\[Global\] Round 57: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 116 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0207 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0325 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0207 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0325 (Max: 0.0600) ✓  
     Baseline: 0.9415, Current: 0.9207  
     Per-class: {0: 0.9269812703132629, 1: 0.9127708077430725}  
     Total rounds completed: 57  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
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
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              120 → 120               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              8             20            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 57 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (4)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 58 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=80, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 110 (25.0% of 440). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 0: score=0.060357, benefit=8580096.000000  
  \[Prune\] features.4 filter 81: score=0.079409, benefit=8580096.000000  
  \[Prune\] features.4 filter 99: score=0.083913, benefit=8580096.000000  
  \[Prune\] features.4 filter 35: score=0.095493, benefit=8580096.000000  
\[Global\] Round 58: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 116 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0215 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0319 \< threshold 0.0320 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0215 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0319 (Max: 0.0600) ✓  
     Baseline: 0.9415, Current: 0.9200  
     Per-class: {0: 0.925200343132019, 1: 0.9133409261703491}  
     Total rounds completed: 58  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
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
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              120 → 120               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              8             24            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 58 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (4)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 59 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=80, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 110 (25.0% of 440). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 0: score=0.060357, benefit=8580096.000000  
  \[Prune\] features.4 filter 81: score=0.077214, benefit=8580096.000000  
  \[Prune\] features.4 filter 99: score=0.082759, benefit=8580096.000000  
  \[Prune\] features.4 filter 35: score=0.095596, benefit=8580096.000000  
\[Global\] Round 59: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 116 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0205 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0296 \< threshold 0.0320 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0205 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0296 (Max: 0.0600) ✓  
     Baseline: 0.9415, Current: 0.9210  
     Per-class: {0: 0.925200343132019, 1: 0.9156214594841003}  
     Total rounds completed: 59  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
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
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              120 → 120               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              8             28            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 59 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (4)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 60 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=80, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 110 (25.0% of 440). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 0: score=0.060357, benefit=8580096.000000  
  \[Prune\] features.4 filter 81: score=0.075693, benefit=8580096.000000  
  \[Prune\] features.4 filter 99: score=0.085337, benefit=8580096.000000  
  \[Prune\] features.4 filter 35: score=0.105562, benefit=8580096.000000  
\[Global\] Round 60: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 116 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0200 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0268 \< threshold 0.0320 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  \> Chunk 1/1: PASSED. Acc: 0.9215 (Δ: \-0.0012)  
  \[Soft-Lock\] features.4 locked for 1 rounds (pruned this chunk)

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 60 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              120 → 116               −4          3.33%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              12            32            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \[Recompile\] Deferred recompilation after round 60...  
  \[Recompile\] Complete. Model ready for next round.  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 61 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 18.6% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=76, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 109 (25.0% of 436). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 109: score=0.068127, benefit=8580096.000000  
  \[Prune\] features.4 filter 92: score=0.069895, benefit=8580096.000000  
  \[Prune\] features.4 filter 101: score=0.087780, benefit=8580096.000000  
  \[Prune\] features.4 filter 21: score=0.091563, benefit=8580096.000000  
\[Global\] Round 61: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 112 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0230 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0370 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0230 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0370 (Max: 0.0600) ✓  
     Baseline: 0.9415, Current: 0.9185  
     Per-class: {0: 0.9265360832214355, 1: 0.9082098007202148}  
     Total rounds completed: 61  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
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
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              116 → 116               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              12            36            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 61 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (4)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 62 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=76, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 109 (25.0% of 436). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 109: score=0.075115, benefit=8580096.000000  
  \[Prune\] features.4 filter 92: score=0.075990, benefit=8580096.000000  
  \[Prune\] features.4 filter 101: score=0.087780, benefit=8580096.000000  
  \[Prune\] features.4 filter 21: score=0.090998, benefit=8580096.000000  
\[Global\] Round 62: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 112 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0220 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0319 \< threshold 0.0320 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0220 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0319 (Max: 0.0600) ✓  
     Baseline: 0.9415, Current: 0.9195  
     Per-class: {0: 0.9243099093437195, 1: 0.9133409261703491}  
     Total rounds completed: 62  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.6% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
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
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              116 → 116               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              12            40            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 62 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (4)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 63 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=76, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 109 (25.0% of 436). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 92: score=0.077835, benefit=8580096.000000  
  \[Prune\] features.4 filter 109: score=0.084903, benefit=8580096.000000  
  \[Prune\] features.4 filter 101: score=0.087780, benefit=8580096.000000  
  \[Prune\] features.4 filter 21: score=0.094829, benefit=8580096.000000  
\[Global\] Round 63: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 112 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0222 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0308 \< threshold 0.0320 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0222 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0308 (Max: 0.0600) ✓  
     Baseline: 0.9415, Current: 0.9193  
     Per-class: {0: 0.922974169254303, 1: 0.9144811630249023}  
     Total rounds completed: 63  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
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
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              116 → 116               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              12            44            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 63 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (4)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 64 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=76, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 109 (25.0% of 436). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 92: score=0.077368, benefit=8580096.000000  
  \[Prune\] features.4 filter 109: score=0.084848, benefit=8580096.000000  
  \[Prune\] features.4 filter 101: score=0.087780, benefit=8580096.000000  
  \[Prune\] features.4 filter 21: score=0.098534, benefit=8580096.000000  
\[Global\] Round 64: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 112 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0222 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0268 \< threshold 0.0320 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0222 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0268 (Max: 0.0600) ✓  
     Baseline: 0.9415, Current: 0.9193  
     Per-class: {0: 0.9198575019836426, 1: 0.9184720516204834}  
     Total rounds completed: 64  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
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
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              116 → 116               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              12            48            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 64 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (4)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 65 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=76, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 109 (25.0% of 436). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 92: score=0.070402, benefit=8580096.000000  
  \[Prune\] features.4 filter 109: score=0.080382, benefit=8580096.000000  
  \[Prune\] features.4 filter 101: score=0.087780, benefit=8580096.000000  
  \[Prune\] features.4 filter 21: score=0.106549, benefit=8580096.000000  
\[Global\] Round 65: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 112 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0227 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0251 \< threshold 0.0320 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0227 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0251 (Max: 0.0600) ✓  
     Baseline: 0.9415, Current: 0.9187  
     Per-class: {0: 0.9176313281059265, 1: 0.920182466506958}  
     Total rounds completed: 65  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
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
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              116 → 116               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              12            52            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 65 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (4)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 66 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=76, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 109 (25.0% of 436). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 92: score=0.078987, benefit=8580096.000000  
  \[Prune\] features.4 filter 109: score=0.084983, benefit=8580096.000000  
  \[Prune\] features.4 filter 101: score=0.087780, benefit=8580096.000000  
  \[Prune\] features.4 filter 21: score=0.107282, benefit=8580096.000000  
\[Global\] Round 66: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 112 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0230 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0232 \< threshold 0.0320 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0230 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0232 (Max: 0.0600) ✓  
     Baseline: 0.9415, Current: 0.9185  
     Per-class: {0: 0.9154051542282104, 1: 0.9224629402160645}  
     Total rounds completed: 66  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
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
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              116 → 116               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              12            56            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 66 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (4)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 67 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=76, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 109 (25.0% of 436). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 92: score=0.074964, benefit=8580096.000000  
  \[Prune\] features.4 filter 109: score=0.081294, benefit=8580096.000000  
  \[Prune\] features.4 filter 101: score=0.087780, benefit=8580096.000000  
  \[Prune\] features.4 filter 21: score=0.105379, benefit=8580096.000000  
\[Global\] Round 67: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 112 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0235 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0259 \< threshold 0.0320 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0235 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0259 (Max: 0.0600) ✓  
     Baseline: 0.9415, Current: 0.9180  
     Per-class: {0: 0.9127337336540222, 1: 0.9247434139251709}  
     Total rounds completed: 67  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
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
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              116 → 116               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              12            60            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 67 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (4)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 68 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=76, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 109 (25.0% of 436). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 92: score=0.081685, benefit=8580096.000000  
  \[Prune\] features.4 filter 109: score=0.083616, benefit=8580096.000000  
  \[Prune\] features.4 filter 101: score=0.087780, benefit=8580096.000000  
  \[Prune\] features.4 filter 21: score=0.107974, benefit=8580096.000000  
\[Global\] Round 68: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 112 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0235 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0272 \< threshold 0.0320 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0235 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0272 (Max: 0.0600) ✓  
     Baseline: 0.9415, Current: 0.9180  
     Per-class: {0: 0.9113980531692505, 1: 0.9264538288116455}  
     Total rounds completed: 68  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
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
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              116 → 116               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              12            64            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 68 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (4)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 69 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=76, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 109 (25.0% of 436). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 101: score=0.087780, benefit=8580096.000000  
  \[Prune\] features.4 filter 92: score=0.089479, benefit=8580096.000000  
  \[Prune\] features.4 filter 109: score=0.092025, benefit=8580096.000000  
  \[Prune\] features.4 filter 21: score=0.103684, benefit=8580096.000000  
\[Global\] Round 69: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 112 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0245 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0295 \< threshold 0.0320 ✓  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0245 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0295 (Max: 0.0600) ✓  
     Baseline: 0.9415, Current: 0.9170  
     Per-class: {0: 0.9091718792915344, 1: 0.9270239472389221}  
     Total rounds completed: 69  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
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
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              116 → 116               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              12            68            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 69 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (4)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 70 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=76, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 109 (25.0% of 436). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 92: score=0.066366, benefit=8580096.000000  
  \[Prune\] features.4 filter 109: score=0.084148, benefit=8580096.000000  
  \[Prune\] features.4 filter 101: score=0.087780, benefit=8580096.000000  
  \[Prune\] features.4 filter 78: score=0.106225, benefit=8580096.000000  
\[Global\] Round 70: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 112 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0225 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0321 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0225 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0321 (Max: 0.0600) ✓  
     Baseline: 0.9415, Current: 0.9190  
     Per-class: {0: 0.9065004587173462, 1: 0.9350057244300842}  
     Total rounds completed: 70  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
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
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              116 → 116               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              12            72            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 70 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (4)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 71 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=76, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 109 (25.0% of 436). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 92: score=0.060528, benefit=8580096.000000  
  \[Prune\] features.4 filter 109: score=0.085488, benefit=8580096.000000  
  \[Prune\] features.4 filter 101: score=0.087780, benefit=8580096.000000  
  \[Prune\] features.4 filter 30: score=0.100348, benefit=8580096.000000  
\[Global\] Round 71: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 112 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0210 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0419 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0210 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0419 (Max: 0.0600) ✓  
     Baseline: 0.9415, Current: 0.9205  
     Per-class: {0: 0.8967052698135376, 1: 0.9509692192077637}  
     Total rounds completed: 71  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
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
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              116 → 116               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              12            76            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 71 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (4)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 72 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=76, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 109 (25.0% of 436). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 92: score=0.060095, benefit=8580096.000000  
  \[Prune\] features.4 filter 109: score=0.075612, benefit=8580096.000000  
  \[Prune\] features.4 filter 101: score=0.087780, benefit=8580096.000000  
  \[Prune\] features.4 filter 30: score=0.099050, benefit=8580096.000000  
\[Global\] Round 72: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 112 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0215 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0433 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0215 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0433 (Max: 0.0600) ✓  
     Baseline: 0.9415, Current: 0.9200  
     Per-class: {0: 0.8953695297241211, 1: 0.9515393376350403}  
     Total rounds completed: 72  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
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
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              116 → 116               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              12            80            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 72 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (4)...

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 73 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=76, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 109 (25.0% of 436). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 92: score=0.067930, benefit=8580096.000000  
  \[Prune\] features.4 filter 101: score=0.087780, benefit=8580096.000000  
  \[Prune\] features.4 filter 109: score=0.089304, benefit=8580096.000000  
  \[Prune\] features.4 filter 30: score=0.105456, benefit=8580096.000000  
\[Global\] Round 73: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 112 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0220 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0451 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0020 (Max: 0.0100) ✓  
     Step Class Drop: 0.0303 (Max: 0.0300) ❌ EXCEEDED  
     Accuracy: 0.9215 → 0.9195 (Δ=0.0020)  
     Per-class: {0: 0.8935886025428772, 1: 0.9526795744895935}  
     Filters pruned this chunk: 4  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
     Chunk size halved to 2\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 73 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              116 → 116               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              12            84            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 74 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=76, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 109 (25.0% of 436). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 92: score=0.064589, benefit=8580096.000000  
  \[Prune\] features.4 filter 109: score=0.079144, benefit=8580096.000000  
  \[Prune\] features.4 filter 101: score=0.087780, benefit=8580096.000000  
  \[Prune\] features.4 filter 30: score=0.103449, benefit=8580096.000000  
\[Global\] Round 74: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 112 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0227 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0468 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[ROLLBACK CHUNK\] Step gate failed.  
     Step Drop: 0.0028 (Max: 0.0100) ✓  
     Step Class Drop: 0.0321 (Max: 0.0300) ❌ EXCEEDED  
     Accuracy: 0.9215 → 0.9187 (Δ=0.0028)  
     Per-class: {0: 0.8918076753616333, 1: 0.9532496929168701}  
     Filters pruned this chunk: 4  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
     Chunk size halved to 2\. Skipping rest of round.

══════════════════════════════════════════════════════════════════════  
GLOBAL — ROUND 74 CHECKPOINT  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Removed     %         Picked    Floor   
──────────────────────────────────────────────────────────────────────────────────────  
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              116 → 116               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              12            88            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
  \> Floors locked; skipping floor decay.

──────────────────────────────────────────────────────────────────────  
GLOBAL ROUND 75 / 75  
──────────────────────────────────────────────────────────────────────  
  \[Soft-Lock\] features.4 cooldown expired, now unlocked  
  \[Soft-Lock\] features.0 cooldown expired, now unlocked  
  \[Soft-Lock\] features.8 cooldown expired, now unlocked  
\[Global\] Scoring all filters...  
  \[Floor-hit\] Skipping 2 layers at floor: \['features.16', 'features.12'\]  
ℹ️ \[GPU\] Memory usage in Taylor Scoring: 24.2% (9.58GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  \[Budget\] H\_global=76, pct=5.0%, pace=4, budget=4 (min=1, max=32)  
  \[Select\] eligible=3, active=3, unlock\_cycle=False  
\[Global\] Stage 1 (Score): Shortlist size 109 (25.0% of 436). Stage 2 (Benefit): Picking 4 from this list.  
  \[Prune\] features.4 filter 92: score=0.067697, benefit=8580096.000000  
  \[Prune\] features.4 filter 109: score=0.082103, benefit=8580096.000000  
  \[Prune\] features.4 filter 101: score=0.087780, benefit=8580096.000000  
  \[Prune\] features.4 filter 21: score=0.101003, benefit=8580096.000000  
\[Global\] Round 75: Budget 4 filters in 1 chunks of \~4.  
  \> Chunk 1/1: Proposing 4 filters...  
\[surgery\] Resized ChannelGate mask: 112 channels at features.4  
🔒 \[Soft-Lock\] B1–B3 layers locked with 1-round cooldown.  
     Trigger reason:  
       \- Overall drop: 0.0230 \>= threshold 0.0170 ❌  
       \- Per-class drop: 0.0366 \>= threshold 0.0320 ❌  
     Locked layers: {'features.4', 'features.0', 'features.8'}  
     Cooldown will expire after 1 rounds.  
  🛑 \[STOP PRUNING\] Cumulative gate failed.  
     Cumulative Drop: 0.0230 (Max: 0.0200) ❌ EXCEEDED  
     Cumulative Class Drop: 0.0366 (Max: 0.0600) ✓  
     Baseline: 0.9415, Current: 0.9185  
     Per-class: {0: 0.9020481109619141, 1: 0.9395667314529419}  
     Total rounds completed: 75  
\[Rollback\] Restoring model structure from snapshot...  
     \[Stabilize\] Refreshing active set post-rollback using restored model...  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 18.5% (7.34GB / 39.56GB)  
    Note: Low memory usage is normal for small models. This does NOT indicate slow performance.  
  Redistributing 246 unused samples...  
\[Cache\] Stratified active set created: 4000 samples (4000 unique)  
  Drawn per class: {0: 2246, 1: 1754}  
  Unique per class: {0: 2246, 1: 1754}  
\[Cache\] Building 4000-sample stratified active set (hard\_pct=0.25)...  
  Target per class: 2000, Floor: 400  
ℹ️ \[GPU\] Memory usage in Cache Building: 24.2% (9.58GB / 39.56GB)  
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
features.16             160 → 160               −0          0.00%     0         160     
features.12             128 → 128               −0          0.00%     0         128     
features.8              256 → 256               −0          0.00%     0         192     
features.4              116 → 116               −0          0.00%     4         112     
features.0              64 → 64                 −0          0.00%     0         56      
──────────────────────────────────────────────────────────────────────  
Cumulative (removed vs picked intent)  
Layer(conv)             Removed       Picked        
──────────────────────────────────────────────────  
features.16             352           413           
features.12             384           423           
features.8              0             0             
features.4              12            92            
features.0              0             0             
──────────────────────────────────────────────────────────────────────  
\--- Round 75 halted due to gate violation. \---  
    Continuing to next round with reduced chunk size (4)...

# Post Pruning

══════════════════════════════════════════════════════════════════════  
PHASE A.5: Alignment Sweep  
══════════════════════════════════════════════════════════════════════  
\[Alignment\] Target plateaus: {'features.8': 192, 'features.4': 112, 'features.0': 56}  
\[Alignment\] features.8: 256 → 192 (gap: 64\)  
\[Alignment\] features.4: 116 → 112 (gap: 4\)  
\[Alignment\] features.0: 64 → 56 (gap: 8\)

\[Alignment\] Processing features.8...  
\[Alignment\] Round 1: 256 → 248  
\[surgery\] Resized ChannelGate mask: 248 channels at features.8  
  ⚠️  Cumulative guard violated  
      Acc drop: 0.0230 (max: 0.0200)  
      Layer: features.8, Target: 248 channels  
  🔄 Restoring model structure from snapshot...  
\[Rollback\] Restoring model structure from snapshot...  
  🔄 Loading weights from snapshot...  
  🔄 Synchronizing channel tracker...  
  🔄 Synchronizing ChannelGate masks...  
  🔄 Invalidating caches for rolled-back layer and dependents...  
  ✓ Successfully rolled back to snapshot  
\[Alignment\] Guards violated for features.8, stopping alignment

\[Alignment\] Processing features.4...  
\[Alignment\] Round 1: 116 → 112  
\[surgery\] Resized ChannelGate mask: 112 channels at features.4  
  ⚠️  Cumulative guard violated  
      Acc drop: 0.0227 (max: 0.0200)  
      Layer: features.4, Target: 112 channels  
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
  ⚠️  Cumulative guard violated  
      Acc drop: 0.0257 (max: 0.0200)  
      Class guard: Class 0: 6.27% rel drop (5.89 pts) \> 6.00% max (N=2246)  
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
  ⚠ features.8: 256 → 256 (target: 192, pruned: 0\)  
  ⚠ features.4: 116 → 116 (target: 112, pruned: 0\)  
  ⚠ features.0: 64 → 64 (target: 56, pruned: 0\)

══════════════════════════════════════════════════════════════════════  
PHASE B: Linear1 Dimension Alignment (Pruning Disabled)  
══════════════════════════════════════════════════════════════════════  
\[Linear1\] Dimensions already aligned: 7840 features  
          (Conv output: 160 channels × 49 spatial)  
\[Linear1\] Independent input pruning DISABLED (would break dimension constraints)  
          To reduce Linear1 size, increase pruning of features.16 in Phase A

══════════════════════════════════════════════════════════════════════  
PHASE C: Final Compile & Evaluation  
══════════════════════════════════════════════════════════════════════  
\[Phase C\] Using in-memory committed model (already validated)  
\[Phase C\] Skipping reload \- model topology matches snapshot  
\[hb\] after BN recal | \+8219.2s elapsed  
✅ recompiled FINAL eval graph (no ChannelGate x5) \+ warm-up complete

\[Eval Top1\]: 100%|██████████| 19867/19867 \[01:06\<00:00, 296.66it/s\]

\[hb\] after post eval | \+136.2s elapsed

══════════════════════════════════════════════════════════════════════  
PRUNING COMPLETE — SUMMARY (Global/Hybrid)  
══════════════════════════════════════════════════════════════════════  
Layer(conv)             OutCh Before → After    Δ           %         
────────────────────────────────────────────────────────────────────  
features.16             512 → 160               −352        68.75%    
features.12             512 → 128               −384        75.00%    
features.8              256 → 256               −0          0.00%     
features.4              128 → 116               −12         9.38%     
features.0              64 → 64                 −0          0.00%     
──────────────────────────────────────────────────────────────────────  
Total channels (all pruned layers) 1,472 → 724  (−748)  
──────────────────────────────────────────────────────────────────────  
Round-by-round deltas (removed / layer):  
  R1: features.16=11 features.12=21  
  R2: features.16=24 features.12=8  
  R3: features.16=23 features.12=9  
  R4: features.16=8 features.12=24  
  R5: features.16=11 features.12=21  
  R6: features.16=11 features.12=21  
  R7: features.16=4 features.12=27  
  R8: features.16=4 features.12=27  
  R9: features.16=12 features.12=17  
  R10: features.16=9 features.12=19  
  R11: features.16=8 features.12=18  
  R12: features.12=25  
  R13: features.16=1 features.12=23  
  R14: features.12=16  
  R15: features.12=6  
  R16: features.12=4  
  R17: features.12=11  
  R18: —  
  R19: features.12=4  
  R20: —  
  R21: —  
  R22: features.12=4  
  R23: features.12=2  
  R24: features.16=10 features.12=10  
  R25: features.16=18  
  R26: features.16=18  
  R27: features.16=17  
  R28: features.16=16  
  R29: features.16=16  
  R30: features.16=15  
  R31: features.16=14  
  R32: features.16=13  
  R33: features.16=13  
  R34: features.16=12  
  R35: features.16=11  
  R36: features.16=11  
  R37: features.16=10  
  R38: features.16=10  
  R39: features.16=9  
  R40: features.16=7 features.12=2  
  R41: features.12=8  
  R42: features.12=8  
  R43: features.12=8  
  R44: features.12=7  
  R45: features.12=7  
  R46: features.12=6  
  R47: features.12=5  
  R48: features.12=6  
  R49: features.12=6  
  R50: features.12=2  
  R51: features.16=3 features.12=2  
  R52: features.16=3  
  R53: features.4=4  
  R54: features.4=4  
  R55: —  
  R56: —  
  R57: —  
  R58: —  
  R59: —  
  R60: features.4=4  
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
  R73: —  
  R74: —  
  R75: —  
──────────────────────────────────────────────────────────────────────  
Model-wide totals (params, FLOPs\*)  
Metric              Before → After                  Δ                 
────────────────────────────────────────────────────────────────────  
Params total        29,606,914 → 8,848,446          \-20,758,468       
Conv params (Σ)     3,913,728 → 817,212             \-3,096,516        
Linear1 params      25,691,136 → 8,029,184          \-17,661,952       
Conv FLOPs\* (Σ)     3,323,658,240.0 → 2,030,321,664.0  \-1,293,336,576.0  
Linear1 FLOPs\*      25,690,112.0 → 8,028,160.0      \-17,661,952.0   

\======================================================================  
DETAILED TIMING BREAKDOWN  
\======================================================================

📊 PHASE-LEVEL SUMMARY  
\----------------------------------------------------------------------  
  Baseline \+ Cache              :    99.82s  (  1.2%)  
  Phase A (Pruning)             :  8189.02s  ( 97.0%)  
  Phase A.5 (Alignment)         :     9.38s  (  0.1%)  
  Phase B (Linear1)             :     0.00s  (  0.0%)  
  Phase C (Strip+Compile)       :    69.19s  (  0.8%)  
  Phase C (BN+Eval)             :    67.36s  (  0.8%)  
  Total Measured                :  8434.77s  ( 99.9%)  
  Unmeasured Residual           :     7.06s  (  0.1%)  
  TOTAL RUNTIME                 :  8441.82s  (100.0%)

📊 PER-ROUND BREAKDOWN  
\----------------------------------------------------------------------  
Round         Total      Score     Select    Surgery     Recomp  
\----------------------------------------------------------------------  
R1           370.0s     334.0s       0.0s      36.0s       0.0s  
R2           177.9s     142.5s       0.0s      35.3s       0.0s  
R3           176.6s     141.4s       0.0s      35.2s       0.0s  
R4           176.2s     140.9s       0.0s      35.2s       0.0s  
R5           176.4s     141.7s       0.0s      34.7s       0.0s  
R6           176.0s     141.5s       0.0s      34.5s       0.0s  
R7           176.6s     142.1s       0.0s      34.5s       0.0s  
R8           243.6s     140.9s       0.0s      33.9s       0.0s  
R9           173.2s     141.9s       0.0s      31.3s       0.0s  
R10          170.6s     141.8s       0.0s      28.8s       0.0s  
R11          168.0s     141.7s       0.0s      26.3s       0.0s  
R12          168.5s     142.0s       0.0s      26.5s       0.0s  
R13          166.2s     141.8s       0.0s      24.4s       0.0s  
R14          161.8s     142.0s       0.0s      19.8s       0.0s  
R15          151.2s     142.3s       0.0s       8.9s       0.0s  
R16          150.4s     143.5s       0.0s       6.9s       0.0s  
R17          159.0s     144.0s       0.0s      15.0s       0.0s  
R18          147.4s     144.3s       0.0s       3.1s       0.0s  
R19           23.1s      16.2s       0.0s       6.9s       0.0s  
R20          147.1s     144.1s       0.0s       3.1s       0.0s  
R21           19.3s      16.2s       0.0s       3.1s       0.0s  
R22           24.4s      17.3s       0.0s       7.1s       0.0s  
R23          149.1s     144.1s       0.0s       5.0s       0.0s  
R24          163.2s     144.7s       0.0s      18.5s       0.0s  
R25          163.2s     144.0s       0.0s      19.2s       0.0s  
R26           96.9s      79.9s       0.0s      17.0s       0.0s  
R27           95.3s      78.4s       0.0s      16.9s       0.0s  
R28           93.4s      78.4s       0.0s      15.0s       0.0s  
R29           93.4s      78.4s       0.0s      15.0s       0.0s  
R30           93.4s      78.5s       0.0s      14.9s       0.0s  
R31           91.5s      78.4s       0.0s      13.1s       0.0s  
R32           91.3s      78.4s       0.0s      12.9s       0.0s  
R33           91.1s      78.2s       0.0s      12.9s       0.0s  
R34          159.5s      78.4s       0.0s      11.0s       0.0s  
R35           89.5s      78.5s       0.0s      11.0s       0.0s  
R36           89.6s      78.6s       0.0s      11.0s       0.0s  
R37          165.5s      78.8s       0.0s       9.2s       0.0s  
R38           87.7s      78.6s       0.0s       9.2s       0.0s  
R39           87.6s      78.5s       0.0s       9.1s       0.0s  
R40           87.6s      78.5s       0.0s       9.0s       0.0s  
R41          148.4s     141.0s       0.0s       7.3s       0.0s  
R42          148.1s     140.8s       0.0s       7.3s       0.0s  
R43          148.5s     141.2s       0.0s       7.3s       0.0s  
R44          148.3s     141.0s       0.0s       7.3s       0.0s  
R45          148.7s     141.4s       0.0s       7.3s       0.0s  
R46          149.2s     141.9s       0.0s       7.3s       0.0s  
R47          147.4s     142.0s       0.0s       5.4s       0.0s  
R48          147.8s     142.4s       0.0s       5.4s       0.0s  
R49          147.8s     142.5s       0.0s       5.4s       0.0s  
R50          149.3s     143.7s       0.0s       5.6s       0.0s  
R51          168.5s      92.6s       0.0s       4.6s       0.0s  
R52          185.4s     118.4s       0.0s       3.4s       0.0s  
R53           61.4s      59.0s       0.0s       2.4s       0.0s  
R54          148.7s     146.4s       0.0s       2.3s       0.0s  
R55          151.0s     146.8s       0.0s       4.2s       0.0s  
R56           19.1s      16.2s       0.0s       2.9s       0.0s  
R57           17.7s      14.8s       0.0s       2.9s       0.0s  
R58           19.2s      16.3s       0.0s       2.9s       0.0s  
R59           17.7s      14.8s       0.0s       2.9s       0.0s  
R60           15.9s      14.8s       0.0s       1.1s       0.0s  
R61          150.8s     146.7s       0.0s       4.2s       0.0s  
R62           19.1s      16.2s       0.0s       2.9s       0.0s  
R63           17.6s      14.7s       0.0s       2.9s       0.0s  
R64           17.8s      14.9s       0.0s       2.9s       0.0s  
R65           19.2s      16.3s       0.0s       2.9s       0.0s  
R66           19.0s      16.1s       0.0s       2.9s       0.0s  
R67           17.7s      14.8s       0.0s       2.9s       0.0s  
R68           17.8s      14.9s       0.0s       2.9s       0.0s  
R69           19.1s      16.2s       0.0s       2.9s       0.0s  
R70           19.0s      16.1s       0.0s       2.9s       0.0s  
R71           17.7s      14.8s       0.0s       2.9s       0.0s  
R72           17.8s      14.9s       0.0s       2.9s       0.0s  
R73           19.1s      16.2s       0.0s       2.9s       0.0s  
R74           19.0s      16.0s       0.0s       2.9s       0.0s  
R75           17.7s      14.8s       0.0s       2.9s       0.0s

📊 PHASE C BREAKDOWN  
\----------------------------------------------------------------------  
  Strip ChannelGates :     0.00s  
  torch.compile()    :    69.19s  
  BN Recalibration   :     0.38s  
  Final Evaluation   :    66.98s  
  Phase C Total      :   136.55s

📊 ALIGNMENT SWEEP  
\----------------------------------------------------------------------  
  Total Alignment Time:     9.38s  
\======================================================================

TIMING (Raw)  
  alignment\_total\_s: 9.38  
  baseline\_eval\_s: 85.56  
  bn\_recalibrate\_s: 0.38  
  eval\_cache\_s: 14.26  
  global\_score\_s\_R1: 333.98  
  global\_score\_s\_R10: 141.77  
  global\_score\_s\_R11: 141.70  
  global\_score\_s\_R12: 141.98  
  global\_score\_s\_R13: 141.84  
  global\_score\_s\_R14: 141.99  
  global\_score\_s\_R15: 142.35  
  global\_score\_s\_R16: 143.47  
  global\_score\_s\_R17: 143.98  
  global\_score\_s\_R18: 144.29  
  global\_score\_s\_R19: 16.21  
  global\_score\_s\_R2: 142.53  
  global\_score\_s\_R20: 144.08  
  global\_score\_s\_R21: 16.23  
  global\_score\_s\_R22: 17.30  
  global\_score\_s\_R23: 144.10  
  global\_score\_s\_R24: 144.71  
  global\_score\_s\_R25: 143.98  
  global\_score\_s\_R26: 79.88  
  global\_score\_s\_R27: 78.42  
  global\_score\_s\_R28: 78.37  
  global\_score\_s\_R29: 78.43  
  global\_score\_s\_R3: 141.43  
  global\_score\_s\_R30: 78.48  
  global\_score\_s\_R31: 78.43  
  global\_score\_s\_R32: 78.40  
  global\_score\_s\_R33: 78.19  
  global\_score\_s\_R34: 78.37  
  global\_score\_s\_R35: 78.48  
  global\_score\_s\_R36: 78.56  
  global\_score\_s\_R37: 78.82  
  global\_score\_s\_R38: 78.56  
  global\_score\_s\_R39: 78.48  
  global\_score\_s\_R4: 140.95  
  global\_score\_s\_R40: 78.55  
  global\_score\_s\_R41: 141.04  
  global\_score\_s\_R42: 140.77  
  global\_score\_s\_R43: 141.19  
  global\_score\_s\_R44: 141.05  
  global\_score\_s\_R45: 141.40  
  global\_score\_s\_R46: 141.90  
  global\_score\_s\_R47: 142.04  
  global\_score\_s\_R48: 142.41  
  global\_score\_s\_R49: 142.46  
  global\_score\_s\_R5: 141.68  
  global\_score\_s\_R50: 143.67  
  global\_score\_s\_R51: 92.61  
  global\_score\_s\_R52: 118.40  
  global\_score\_s\_R53: 58.98  
  global\_score\_s\_R54: 146.40  
  global\_score\_s\_R55: 146.80  
  global\_score\_s\_R56: 16.19  
  global\_score\_s\_R57: 14.80  
  global\_score\_s\_R58: 16.26  
  global\_score\_s\_R59: 14.79  
  global\_score\_s\_R6: 141.49  
  global\_score\_s\_R60: 14.78  
  global\_score\_s\_R61: 146.68  
  global\_score\_s\_R62: 16.23  
  global\_score\_s\_R63: 14.74  
  global\_score\_s\_R64: 14.86  
  global\_score\_s\_R65: 16.27  
  global\_score\_s\_R66: 16.06  
  global\_score\_s\_R67: 14.81  
  global\_score\_s\_R68: 14.89  
  global\_score\_s\_R69: 16.23  
  global\_score\_s\_R7: 142.12  
  global\_score\_s\_R70: 16.09  
  global\_score\_s\_R71: 14.79  
  global\_score\_s\_R72: 14.86  
  global\_score\_s\_R73: 16.24  
  global\_score\_s\_R74: 16.05  
  global\_score\_s\_R75: 14.78  
  global\_score\_s\_R8: 140.89  
  global\_score\_s\_R9: 141.94  
  phaseA\_total\_s: 8189.02  
  phaseB\_total\_s: 0.00  
  phaseC\_compile\_s: 69.19  
  phaseC\_strip\_gates\_s: 0.00  
  post\_eval\_s: 66.98  
  recompile\_s\_R1: 0.00  
  recompile\_s\_R10: 0.00  
  recompile\_s\_R11: 0.00  
  recompile\_s\_R12: 0.00  
  recompile\_s\_R13: 0.00  
  recompile\_s\_R14: 0.00  
  recompile\_s\_R15: 0.00  
  recompile\_s\_R16: 0.00  
  recompile\_s\_R17: 0.00  
  recompile\_s\_R19: 0.00  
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
  recompile\_s\_R30: 0.00  
  recompile\_s\_R31: 0.00  
  recompile\_s\_R32: 0.00  
  recompile\_s\_R33: 0.00  
  recompile\_s\_R34: 0.00  
  recompile\_s\_R35: 0.00  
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
  recompile\_s\_R46: 0.00  
  recompile\_s\_R47: 0.00  
  recompile\_s\_R48: 0.00  
  recompile\_s\_R49: 0.00  
  recompile\_s\_R5: 0.00  
  recompile\_s\_R50: 0.00  
  recompile\_s\_R51: 0.00  
  recompile\_s\_R52: 0.00  
  recompile\_s\_R53: 0.00  
  recompile\_s\_R54: 0.00  
  recompile\_s\_R6: 0.00  
  recompile\_s\_R60: 0.00  
  recompile\_s\_R7: 0.00  
  recompile\_s\_R8: 0.00  
  recompile\_s\_R9: 0.00  
  round\_total\_s\_R1: 369.96  
  round\_total\_s\_R10: 170.62  
  round\_total\_s\_R11: 168.05  
  round\_total\_s\_R12: 168.48  
  round\_total\_s\_R13: 166.24  
  round\_total\_s\_R14: 161.77  
  round\_total\_s\_R15: 151.24  
  round\_total\_s\_R16: 150.42  
  round\_total\_s\_R17: 158.96  
  round\_total\_s\_R18: 147.36  
  round\_total\_s\_R19: 23.10  
  round\_total\_s\_R2: 177.85  
  round\_total\_s\_R20: 147.15  
  round\_total\_s\_R21: 19.30  
  round\_total\_s\_R22: 24.42  
  round\_total\_s\_R23: 149.12  
  round\_total\_s\_R24: 163.18  
  round\_total\_s\_R25: 163.20  
  round\_total\_s\_R26: 96.86  
  round\_total\_s\_R27: 95.34  
  round\_total\_s\_R28: 93.39  
  round\_total\_s\_R29: 93.41  
  round\_total\_s\_R3: 176.65  
  round\_total\_s\_R30: 93.43  
  round\_total\_s\_R31: 91.50  
  round\_total\_s\_R32: 91.34  
  round\_total\_s\_R33: 91.06  
  round\_total\_s\_R34: 159.51  
  round\_total\_s\_R35: 89.49  
  round\_total\_s\_R36: 89.57  
  round\_total\_s\_R37: 165.47  
  round\_total\_s\_R38: 87.73  
  round\_total\_s\_R39: 87.62  
  round\_total\_s\_R4: 176.19  
  round\_total\_s\_R40: 87.59  
  round\_total\_s\_R41: 148.35  
  round\_total\_s\_R42: 148.08  
  round\_total\_s\_R43: 148.49  
  round\_total\_s\_R44: 148.33  
  round\_total\_s\_R45: 148.68  
  round\_total\_s\_R46: 149.16  
  round\_total\_s\_R47: 147.41  
  round\_total\_s\_R48: 147.79  
  round\_total\_s\_R49: 147.82  
  round\_total\_s\_R5: 176.41  
  round\_total\_s\_R50: 149.29  
  round\_total\_s\_R51: 168.53  
  round\_total\_s\_R52: 185.37  
  round\_total\_s\_R53: 61.35  
  round\_total\_s\_R54: 148.72  
  round\_total\_s\_R55: 150.98  
  round\_total\_s\_R56: 19.10  
  round\_total\_s\_R57: 17.71  
  round\_total\_s\_R58: 19.17  
  round\_total\_s\_R59: 17.70  
  round\_total\_s\_R6: 176.02  
  round\_total\_s\_R60: 15.85  
  round\_total\_s\_R61: 150.83  
  round\_total\_s\_R62: 19.13  
  round\_total\_s\_R63: 17.64  
  round\_total\_s\_R64: 17.76  
  round\_total\_s\_R65: 19.16  
  round\_total\_s\_R66: 18.97  
  round\_total\_s\_R67: 17.71  
  round\_total\_s\_R68: 17.78  
  round\_total\_s\_R69: 19.12  
  round\_total\_s\_R7: 176.58  
  round\_total\_s\_R70: 19.00  
  round\_total\_s\_R71: 17.68  
  round\_total\_s\_R72: 17.75  
  round\_total\_s\_R73: 19.13  
  round\_total\_s\_R74: 18.95  
  round\_total\_s\_R75: 17.66  
  round\_total\_s\_R8: 243.61  
  round\_total\_s\_R9: 173.24  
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
  selection\_s\_R20: 0.00  
  selection\_s\_R21: 0.01  
  selection\_s\_R22: 0.01  
  selection\_s\_R23: 0.01  
  selection\_s\_R24: 0.00  
  selection\_s\_R25: 0.00  
  selection\_s\_R26: 0.00  
  selection\_s\_R27: 0.00  
  selection\_s\_R28: 0.00  
  selection\_s\_R29: 0.00  
  selection\_s\_R3: 0.01  
  selection\_s\_R30: 0.00  
  selection\_s\_R31: 0.00  
  selection\_s\_R32: 0.00  
  selection\_s\_R33: 0.00  
  selection\_s\_R34: 0.00  
  selection\_s\_R35: 0.00  
  selection\_s\_R36: 0.00  
  selection\_s\_R37: 0.00  
  selection\_s\_R38: 0.00  
  selection\_s\_R39: 0.00  
  selection\_s\_R4: 0.01  
  selection\_s\_R40: 0.00  
  selection\_s\_R41: 0.00  
  selection\_s\_R42: 0.00  
  selection\_s\_R43: 0.00  
  selection\_s\_R44: 0.00  
  selection\_s\_R45: 0.00  
  selection\_s\_R46: 0.00  
  selection\_s\_R47: 0.00  
  selection\_s\_R48: 0.00  
  selection\_s\_R49: 0.00  
  selection\_s\_R5: 0.01  
  selection\_s\_R50: 0.00  
  selection\_s\_R51: 0.00  
  selection\_s\_R52: 0.00  
  selection\_s\_R53: 0.00  
  selection\_s\_R54: 0.00  
  selection\_s\_R55: 0.00  
  selection\_s\_R56: 0.00  
  selection\_s\_R57: 0.00  
  selection\_s\_R58: 0.00  
  selection\_s\_R59: 0.00  
  selection\_s\_R6: 0.01  
  selection\_s\_R60: 0.00  
  selection\_s\_R61: 0.00  
  selection\_s\_R62: 0.00  
  selection\_s\_R63: 0.00  
  selection\_s\_R64: 0.00  
  selection\_s\_R65: 0.00  
  selection\_s\_R66: 0.00  
  selection\_s\_R67: 0.00  
  selection\_s\_R68: 0.00  
  selection\_s\_R69: 0.00  
  selection\_s\_R7: 0.01  
  selection\_s\_R70: 0.00  
  selection\_s\_R71: 0.00  
  selection\_s\_R72: 0.00  
  selection\_s\_R73: 0.00  
  selection\_s\_R74: 0.00  
  selection\_s\_R75: 0.00  
  selection\_s\_R8: 0.01  
  selection\_s\_R9: 0.01  
  surgery\_guard\_s\_R1: 35.96  
  surgery\_guard\_s\_R10: 28.84  
  surgery\_guard\_s\_R11: 26.34  
  surgery\_guard\_s\_R12: 26.49  
  surgery\_guard\_s\_R13: 24.39  
  surgery\_guard\_s\_R14: 19.77  
  surgery\_guard\_s\_R15: 8.89  
  surgery\_guard\_s\_R16: 6.94  
  surgery\_guard\_s\_R17: 14.97  
  surgery\_guard\_s\_R18: 3.07  
  surgery\_guard\_s\_R19: 6.88  
  surgery\_guard\_s\_R2: 35.31  
  surgery\_guard\_s\_R20: 3.07  
  surgery\_guard\_s\_R21: 3.06  
  surgery\_guard\_s\_R22: 7.11  
  surgery\_guard\_s\_R23: 5.01  
  surgery\_guard\_s\_R24: 18.46  
  surgery\_guard\_s\_R25: 19.21  
  surgery\_guard\_s\_R26: 16.98  
  surgery\_guard\_s\_R27: 16.91  
  surgery\_guard\_s\_R28: 15.01  
  surgery\_guard\_s\_R29: 14.97  
  surgery\_guard\_s\_R3: 35.21  
  surgery\_guard\_s\_R30: 14.94  
  surgery\_guard\_s\_R31: 13.06  
  surgery\_guard\_s\_R32: 12.93  
  surgery\_guard\_s\_R33: 12.87  
  surgery\_guard\_s\_R34: 11.02  
  surgery\_guard\_s\_R35: 11.00  
  surgery\_guard\_s\_R36: 11.01  
  surgery\_guard\_s\_R37: 9.20  
  surgery\_guard\_s\_R38: 9.16  
  surgery\_guard\_s\_R39: 9.13  
  surgery\_guard\_s\_R4: 35.23  
  surgery\_guard\_s\_R40: 9.04  
  surgery\_guard\_s\_R41: 7.31  
  surgery\_guard\_s\_R42: 7.30  
  surgery\_guard\_s\_R43: 7.30  
  surgery\_guard\_s\_R44: 7.28  
  surgery\_guard\_s\_R45: 7.27  
  surgery\_guard\_s\_R46: 7.26  
  surgery\_guard\_s\_R47: 5.36  
  surgery\_guard\_s\_R48: 5.37  
  surgery\_guard\_s\_R49: 5.36  
  surgery\_guard\_s\_R5: 34.72  
  surgery\_guard\_s\_R50: 5.62  
  surgery\_guard\_s\_R51: 4.56  
  surgery\_guard\_s\_R52: 3.36  
  surgery\_guard\_s\_R53: 2.37  
  surgery\_guard\_s\_R54: 2.31  
  surgery\_guard\_s\_R55: 4.18  
  surgery\_guard\_s\_R56: 2.91  
  surgery\_guard\_s\_R57: 2.91  
  surgery\_guard\_s\_R58: 2.91  
  surgery\_guard\_s\_R59: 2.90  
  surgery\_guard\_s\_R6: 34.52  
  surgery\_guard\_s\_R60: 1.07  
  surgery\_guard\_s\_R61: 4.15  
  surgery\_guard\_s\_R62: 2.90  
  surgery\_guard\_s\_R63: 2.90  
  surgery\_guard\_s\_R64: 2.89  
  surgery\_guard\_s\_R65: 2.89  
  surgery\_guard\_s\_R66: 2.90  
  surgery\_guard\_s\_R67: 2.89  
  surgery\_guard\_s\_R68: 2.89  
  surgery\_guard\_s\_R69: 2.89  
  surgery\_guard\_s\_R7: 34.45  
  surgery\_guard\_s\_R70: 2.90  
  surgery\_guard\_s\_R71: 2.89  
  surgery\_guard\_s\_R72: 2.89  
  surgery\_guard\_s\_R73: 2.89  
  surgery\_guard\_s\_R74: 2.90  
  surgery\_guard\_s\_R75: 2.88  
  surgery\_guard\_s\_R8: 33.92  
  surgery\_guard\_s\_R9: 31.30  
  total\_s: 8441.82

PERF SUMMARY  
Latency per sample             4.307 ms → 3.371 ms (1.28×)  
Optimization overhead (s)      8289.29  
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
  Baseline:      94.15%  
  Post-Pruning:  92.15%  
  Drop:          2.00% (2.1% relative)  
  Status:        ✅ PASS

📊 PER-CLASS ACCURACY  
\--------------------------------------------------------------------------------  
  Class Baseline Post-Pruning Abs Drop Rel Drop Status  
Class 0   93.86%       92.39%    1.48%     1.6%      ✅  
Class 1   94.53%       91.85%    2.68%     2.8%      ✅

📈 SUMMARY STATISTICS  
\--------------------------------------------------------------------------------  
  Max per-class drop:  2.68%  
  Avg per-class drop:  2.08%  
  Classes affected:    2/2

🗜️ MODEL COMPRESSION  
\--------------------------------------------------------------------------------  
  Parameters:      29,606,914 → 8,848,446  
  Reduction:       70.1%  
  Latency:         4.307ms → 3.371ms  
  Speedup:         1.28×

![][image1]  
\================================================================================  
✅ Comparison complete\!  
\================================================================================

[image1]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAloAAADUCAYAAABEfo1rAAAvOUlEQVR4Xu2dCbSVVf3+cyBQdKHgVKKohC7FxOGvLcDUfi1zyCHLKU1MLVMRhyh1mSOlZpJaGeWQYw5JikNqmeJIJmoqTgvEEQXLAacUENj/vtv1Hs997rng3ueeL/u5PJ+1Puuc877nHuV+73mefd4zfSYIIYQQQoiW8BncIIQQQgghOgcttIQQQgghWoQWWkIIIYQQLUILLdGGu+66K57uv//+bbYv7nzmM7qrCLGo0P2vOfT7W7Tot0/MZz/72fCTn/wknHDCCeH666/H3VksbKG11lpr4aZFwkknnRQGDBgQfvGLX7iEyIcffoibhBAL4JJLLgmjRo0KF154YVh77bVxd4d88MEH8T79hz/8Iay33nph2rRpnXIfv/3224vJL/v3nHbaaeFnP/tZp/zbFobya9HS+gkLF6oAWW655WrbBg4cGJ588smwwQYbhPPOOy8sscQScbvdsbfeeut4ftCgQeGCCy4I/fr1i5cXtND65z//GU/t9gwLLvu53/3ud/Hy448/Hvr06RPOP//8eLn+NqowWX/99cOpp54aHn300XDYYYeFs88+u7bvlFNOCUOGDAm/+tWv2vzMjBkzYmBXTJkyJRx44IG1yxXdunULv/71r2s/Z6f2/2oL0uOPPz7uq34H9v+9wgorhC9+8Yvx32Ecd9xx8b/Tq1ev2s9vvPHG4YwzzqjdphXGRRddFDbffPPadX7729/W9tvtrrrqqvH3bb97IRZXbKH10EMPxfPV/cPuf3b/r/LKcmjEiBHhhhtuqP1co4VHte0b3/hGOOuss2qXZ8+eHRcrdpsvvvhivK9bfvzoRz+q//FIdd/fcccd46n9/2244Ybhe9/7XrxsOXDyySeHI444Il6uMtKw+/ULL7wQ8+TnP/95eP3118MPf/jD+EDPssz47ne/G3bYYYew6667xsvV/+PEiRPD5ZdfXrutKm/qee2118Lyyy8f87B60Gw/X2XWPvvsE/bbb7/476z2WVbZ/9cTTzwRxo4dGx98Ws7997//rV3nN7/5Te28se6668aFr+Xw/Pnz421bVh111FG16/30pz8N66yzTnjjjTfiNtE87f+iBQX2KK+efffdN7zyyiu1wLI72OTJk+MdyULBrL+T1jNnzpy46DAWtNBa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>