# Build telemetry report

- Build wall-clock span: 14952s (2026-12-14 17:16:03 to 21:25:15 UTC)
- Agents (transcripts): 1 main, 18 sub-agent (1 non-build session(s) excluded, see below)
- Sum of agent wall-clock: 58976s (vs span: parallelism indicator)
- Tokens: input 2,166 | output 1,186,432 | cache read 147,659,033 | cache write 5m 3,716,070 / 1h 361,768
- Orchestrator (main) tokens in/out: 512 / 213,114
- Sub-agent tokens in/out: 1,654 / 973,318
- Tool calls: 1043 | est. cost USD: 45.83 (0 if pricing.json is unfilled)
- Hook events logged: {'PostToolUse': 994, 'Stop': 46, 'SubagentStop': 58, 'PreToolUse': 1033, 'SessionStart': 1, 'SubagentStart': 20}

## Coordinator vs workers

| role | model(s) | agents | output tokens | all tokens (in+out+cache r/w) | USD | share of USD |
|---|---|---|---|---|---|---|
| coordinator | claude-opus-5-5 | 1 | 213,114 | 49,393,428 | 16.92 | 36.9 % |
| workers | claude-sonnet-5-5 | 18 | 973,318 | 103,532,041 | 28.91 | 63.1 % |

- Policy check (workers must be claude-sonnet-5-5): no violation
- Coordinator model check (claude-opus-5-5): ok

## Parallelism

- Span 14952s; sum of sub-agent wall 44024s; sub-agents active (union) 13749s;
  max concurrent sub-agents 7; mean concurrency while any active 3.20; sum/span = 2.94.

## Per agent

| agent | task | model | turns | wall s | in | out | cache r | cache w 5m | cache w 1h | USD | tools | first prompt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| main:434d053a | (coordinator) | claude-opus-5-5 | 211 | 14951.9 | 512 | 213,114 | 48,818,034 | 0 | 361,768 | 16.9221 | 188 {'Bash': 142, 'Read': 4, 'Write': 5, 'Agent': 18, 'ToolSearch': 1, 'SendMessage': 14, 'Edit': 4} |  |
| agent:a10c87f0090d48def | T01-ufe-mesh | claude-sonnet-5-5 | 11 | 265.1 | 22 | 26,520 | 470,987 | 61,456 | 0 | 0.4660 | 12 {'Read': 1, 'Bash': 10, 'SubagentHandback': 1} | You are task T01-ufe-mesh. Your complete specification is in the file /home/ai-u |
| agent:a553a4199b220a2a5 | T02-ufe-fem | claude-sonnet-5-5 | 16 | 303.4 | 32 | 46,877 | 924,208 | 86,740 | 0 | 0.7781 | 16 {'Read': 1, 'Bash': 14, 'SubagentHandback': 1} | You are task T02-ufe-fem. Your complete specification is in the file /home/ai-us |
| agent:a41e89f6ef03ac6f9 | T03-uqkit-core | claude-sonnet-5-5 | 7 | 164.4 | 14 | 28,079 | 243,239 | 60,920 | 0 | 0.4574 | 7 {'Read': 1, 'Bash': 5, 'SubagentHandback': 1} | You are task T03-uqkit-core. Your complete specification is in the file /home/ai |
| agent:aefdd7a9cdfab40df | T04-uqkit-surrogates | claude-sonnet-5-5 | 9 | 220.1 | 18 | 33,126 | 402,881 | 68,635 | 0 | 0.5432 | 10 {'Read': 1, 'Bash': 8, 'SubagentHandback': 1} | You are task T04-uqkit-surrogates. Your complete specification is in the file /h |
| agent:a3ad8ab9339a3a615 | T05-uqkit-sa-calib | claude-sonnet-5-5 | 9 | 154.1 | 18 | 23,998 | 336,124 | 56,606 | 0 | 0.4151 | 9 {'Read': 1, 'Bash': 7, 'SubagentHandback': 1} | You are task T05-uqkit-sa-calib. Your complete specification is in the file /hom |
| agent:a323d1cd9e1e4bfdf | T00-dfg-refcheck | claude-sonnet-5-5 | 2 | 16.2 | 4 | 2,352 | 4,290 | 17,311 | 0 | 0.0672 | 3 {'WebFetch': 2, 'SubagentHandback': 1} | Fetch the FEATFLOW DFG benchmark pages (Schäfer & Turek 1996, "Benchmark computa |
| agent:a658c769b12c2a779 | T06-ufe-steady | claude-sonnet-5-5 | 18 | 439.5 | 36 | 32,360 | 1,203,443 | 83,214 | 0 | 0.6521 | 20 {'Read': 1, 'Bash': 18, 'SubagentHandback': 1} | You are task T06-ufe-steady. Your complete specification is in the file /home/ai |
| agent:a7d7a52385de2d139 | T07-ufe-unsteady | claude-sonnet-5-5 | 91 | 13408.0 | 186 | 87,941 | 10,624,318 | 777,808 | 0 | 3.8867 | 102 {'Read': 1, 'Bash': 98, 'Write': 1, 'ToolSearch': 1, 'SubagentHandback': 1} | You are task T07-ufe-unsteady. Your complete specification is in the file /home/ |
| agent:a29695a385d1619a8 | T08-adapter | claude-sonnet-5-5 | 18 | 598.3 | 40 | 13,857 | 949,244 | 58,633 | 0 | 0.3802 | 17 {'Read': 2, 'Bash': 12, 'Monitor': 2, 'SubagentHandback': 1} | You are task T08-adapter. Your complete specification is in the file /home/ai-us |
| agent:adcd9a4529cb37f0d | T09-study-steady | claude-sonnet-5-5 | 125 | 6401.6 | 250 | 116,950 | 22,644,148 | 251,906 | 0 | 4.0642 | 129 {'Read': 6, 'Bash': 120, 'Write': 2, 'SubagentHandback': 1} | You are task T09-study-steady. Your complete specification is in the file /home/ |
| agent:a67a9782acffb7563 | T10-onset | claude-sonnet-5-5 | 131 | 8954.7 | 274 | 62,779 | 13,552,297 | 287,709 | 0 | 2.7028 | 131 {'Read': 1, 'Bash': 120, 'Monitor': 9, 'SubagentHandback': 1} | You are task T10-onset. Your complete specification is in the file /home/ai-user |
| agent:a9771b77dd269bbfd | T11-study-unsteady | claude-sonnet-5-5 | 136 | 8576.8 | 278 | 117,760 | 21,990,376 | 1,029,566 | 0 | 5.9511 | 152 {'Read': 3, 'Bash': 147, 'Write': 1, 'SubagentHandback': 1} | You are task T11-study-unsteady. Your complete specification is in the file /hom |
| agent:a2997b11b6483535f | T12-docs | claude-sonnet-5-5 | 27 | 559.3 | 54 | 35,596 | 2,414,351 | 126,206 | 0 | 0.9130 | 28 {'Read': 1, 'Bash': 25, 'Write': 1, 'SubagentHandback': 1} | You are task T12-docs. Your complete specification is in the file /home/ai-user/ |
| agent:a6e0e8bc153a7ca4b | T13-wb-services-core | claude-sonnet-5-5 | 42 | 1317.3 | 84 | 89,744 | 4,861,735 | 167,153 | 0 | 1.8017 | 43 {'Read': 2, 'Bash': 40, 'SubagentHandback': 1} | You are task T13-wb-services-core. Your complete specification is in the file /h |
| agent:a1f6bdcb4e1e8f87f | T14-wb-ui-shell-case-results | claude-sonnet-5-5 | 33 | 592.2 | 66 | 62,489 | 2,904,303 | 114,492 | 0 | 1.2017 | 33 {'Read': 1, 'Bash': 31, 'SubagentHandback': 1} | You are task T14-wb-ui-shell-case-results. Your complete specification is in the |
| agent:a74578109876607b7 | T15-wb-campaign-surrogates | claude-sonnet-5-5 | 43 | 597.7 | 86 | 76,089 | 4,476,874 | 168,708 | 0 | 1.6305 | 45 {'Read': 1, 'Bash': 39, 'Write': 4, 'SubagentHandback': 1} | You are task T15-wb-campaign-surrogates. Your complete specification is in the f |
| agent:a8df609583db3cd42 | T16-wb-calibration | claude-sonnet-5-5 | 26 | 574.3 | 54 | 47,566 | 1,978,821 | 104,481 | 0 | 0.9349 | 26 {'Read': 1, 'Bash': 22, 'Monitor': 1, 'bash': 1, 'SubagentHandback': 1} | You are task T16-wb-calibration. Your complete specification is in the file /hom |
| agent:a40551ca37adfc160 | T17-wb-polish-docs | claude-sonnet-5-5 | 68 | 881.1 | 138 | 69,235 | 8,859,360 | 194,526 | 0 | 2.0649 | 72 {'Read': 5, 'Bash': 65, 'bash': 1, 'SubagentHandback': 1} | You are task T17-wb-polish-docs. Your complete specification is in the file /hom |

## Tasks (orchestrator ledger)

| task | spawns | status | model | spec | spec chars | reported tokens | reported tools | reported s |
|---|---|---|---|---|---|---|---|---|
| T01-ufe-mesh | 1 | ok | claude-sonnet-5-5 | telemetry/specs/T01-ufe-mesh.md | 6383 | 62761 | 11 | 265 |
| T02-ufe-fem | 1 | ok | claude-sonnet-5-5 | telemetry/specs/T02-ufe-fem.md | 6094 | 88367 | 15 | 303 |
| T03-uqkit-core | 1 | ok | claude-sonnet-5-5 | telemetry/specs/T03-uqkit-core.md | 6269 | 62258 | 6 | 164 |
| T04-uqkit-surrogates | 1 | ok | claude-sonnet-5-5 | telemetry/specs/T04-uqkit-surrogates.md | 6186 | 70001 | 9 | 220 |
| T05-uqkit-sa-calib | 1 | ok | claude-sonnet-5-5 | telemetry/specs/T05-uqkit-sa-calib.md | 6235 | 58167 | 8 | 154 |
| T00-dfg-refcheck | 1 | ok | claude-sonnet-5-5 | telemetry/specs/T00-dfg-refcheck.md | 762 | 19232 | 2 | 16 |
| T06-ufe-steady | 1 | ok | claude-sonnet-5-5 | telemetry/specs/T06-ufe-steady.md | 6873 | 97325 | 19 | 440 |
| T07-ufe-unsteady | 1 | ok | claude-sonnet-5-5 | telemetry/specs/T07-ufe-unsteady.md | 7047 | 173863 | 101 | 5658 |
| T08-adapter | 1 | ok | claude-sonnet-5-5 | telemetry/specs/T08-adapter.md | 5510 | 71349 | 16 | 598 |
| T09-study-steady | 1 | ok | claude-sonnet-5-5 | telemetry/specs/T09-study-steady.md | 6721 | 266097 | 128 | 6402 |
| T10-onset | 3 | ok | claude-sonnet-5-5 | telemetry/specs/T10-onset.v3.md | 7005 (+839 in 2 re-spec) | 157072 | 130 | 8143 |
| T11-study-unsteady | 4 | ok | claude-sonnet-5-5 | telemetry/specs/T11-study-unsteady.v4.md | 8107 (+1892 in 3 re-spec) | 263390 | 151 | 8577 |
| T12-docs | 1 | ok | claude-sonnet-5-5 | telemetry/specs/T12-docs.md | 5663 | 140117 | 27 | 559 |
| T13-wb-services-core | 1 | ok | claude-sonnet-5-5 | telemetry/specs/T13-wb-services-core.md | 8317 | 181325 | 42 | 1318 |
| T14-wb-ui-shell-case-results | 1 | ok | claude-sonnet-5-5 | telemetry/specs/T14-wb-ui-shell-case-results.md | 7871 | 128663 | 32 | 593 |
| T15-wb-campaign-surrogates | 1 | ok | claude-sonnet-5-5 | telemetry/specs/T15-wb-campaign-surrogates.md | 8029 | 182991 | 44 | 598 |
| T16-wb-calibration | 1 | ok | claude-sonnet-5-5 | telemetry/specs/T16-wb-calibration.md | 7318 | 118432 | 25 | 575 |
| T17-wb-polish-docs | 2 | ok | claude-sonnet-5-5 | telemetry/specs/T17-wb-polish-docs.v2.md | 7658 (+3065 in 1 re-spec) | 209048 | 71 | 881 |

## Reconciliation

- Tool calls (build sessions): transcripts 1043 vs PostToolUse hooks 991.
- Per agent: transcript tool_use blocks (deduplicated by id) vs PostToolUse hooks; reported = figures copied from the Agent result into the ledger (`subagent_tokens` there is the sub-agent's own token count as reported by the harness, compared with transcript output and total tokens).

| agent | task | transcript tools | hook tools | reported tools | transcript out | transcript total tok | reported tokens |
|---|---|---|---|---|---|---|---|
| main:434d053a | (coordinator) | 188 | 184 |  | 213,114 | 49,393,428 |  |
| agent:a10c87f0090d48def | T01-ufe-mesh | 12 | 12 | 11 | 26,520 | 558,985 | 62761 |
| agent:a553a4199b220a2a5 | T02-ufe-fem | 16 | 16 | 15 | 46,877 | 1,057,857 | 88367 |
| agent:a41e89f6ef03ac6f9 | T03-uqkit-core | 7 | 7 | 6 | 28,079 | 332,252 | 62258 |
| agent:aefdd7a9cdfab40df | T04-uqkit-surrogates | 10 | 10 | 9 | 33,126 | 504,660 | 70001 |
| agent:a3ad8ab9339a3a615 | T05-uqkit-sa-calib | 9 | 9 | 8 | 23,998 | 416,746 | 58167 |
| agent:a323d1cd9e1e4bfdf | T00-dfg-refcheck | 3 | 3 | 2 | 2,352 | 23,957 | 19232 |
| agent:a658c769b12c2a779 | T06-ufe-steady | 20 | 19 | 19 | 32,360 | 1,319,053 | 97325 |
| agent:a7d7a52385de2d139 | T07-ufe-unsteady | 102 | 90 | 101 | 87,941 | 11,490,253 | 173863 |
| agent:a29695a385d1619a8 | T08-adapter | 17 | 16 | 16 | 13,857 | 1,021,774 | 71349 |
| agent:adcd9a4529cb37f0d | T09-study-steady | 129 | 124 | 128 | 116,950 | 23,013,254 | 266097 |
| agent:a67a9782acffb7563 | T10-onset | 131 | 121 | 130 | 62,779 | 13,903,059 | 157072 |
| agent:a9771b77dd269bbfd | T11-study-unsteady | 152 | 145 | 151 | 117,760 | 23,137,980 | 263390 |
| agent:a2997b11b6483535f | T12-docs | 28 | 27 | 27 | 35,596 | 2,576,207 | 140117 |
| agent:a6e0e8bc153a7ca4b | T13-wb-services-core | 43 | 39 | 42 | 89,744 | 5,118,716 | 181325 |
| agent:a1f6bdcb4e1e8f87f | T14-wb-ui-shell-case-results | 33 | 33 | 32 | 62,489 | 3,081,350 | 128663 |
| agent:a74578109876607b7 | T15-wb-campaign-surrogates | 45 | 42 | 44 | 76,089 | 4,721,757 | 182991 |
| agent:a8df609583db3cd42 | T16-wb-calibration | 26 | 24 | 25 | 47,566 | 2,130,922 | 118432 |
| agent:a40551ca37adfc160 | T17-wb-polish-docs | 72 | 70 | 71 | 69,235 | 9,123,259 | 209048 |

## Excluded sessions (not part of this build)

- main:0cebd6f2 model claude-sonnet-5-5, 16:44–16:54 UTC, 15 turns, USD 0.74: no SessionStart hook of the build; excluded from totals.

## CPU time (machine-side compute)

Machine: 20 logical CPUs (10 physical cores), 16 GB RAM. Build window (ledger): 4.16 h, i.e. 83 logical-CPU-hours available (42 physical-core-hours).

| estimate | CPU-hours | what it is |
|---|---|---|
| A. machine busy since boot | 48.1 | all processes since boot (4.71 h ago, ~33 min before the build), incl. desktop/IDE |
| A′. A minus idle baseline | 46.0 | baseline 0.44 busy cores measured now × time since boot; upper bound for the build |
| B. Claude Code process + reaped children (pid 27190) | 4.5 | 0.30 h the CLI itself + 4.2 h foreground commands/tests/scripts; lower bound (nohup'd background jobs not counted) |
| C. solver runs (itemised, wall × 1 thread) | 26.4 | core-occupancy of recorded solver runs (below) |

Itemised solver runs (C):

| group | runs | core-hours |
|---|---|---|
| DFG 2D-2 verification runs | 6 | 1.77 |
| onset map_level0 | 83 | 2.02 |
| onset map_level1 | 8 | 1.00 |
| onset validate | 4 | 1.23 |
| study runs: pilot/runs | 16 | 0.01 |
| study runs: quickstart_study/runs | 4 | 0.01 |
| study runs: study_steady/L0 | 1991 | 1.61 |
| study runs: study_steady/L1 | 56 | 0.24 |
| study runs: study_steady/L2 | 17 | 0.49 |
| study runs: study_steady/U0 | 2 | 0.03 |
| study runs: study_unsteady/L0 | 160 | 13.32 |
| study runs: study_unsteady/L1 | 10 | 3.64 |
| study runs: study_unsteady/conv_prod | 6 | 0.26 |
| study runs: study_unsteady/conv_tight | 6 | 0.64 |
| study runs: study_unsteady/dim | 4 | 0.13 |

Solver core-occupancy timeline from C (mean busy cores per 30 min, UTC):

| 17:00 | 17:30 | 18:00 | 18:30 | 19:00 | 19:30 | 20:00 | 20:30 | 21:00 |
|---|---|---|---|---|---|---|---|---|
| 0.0 | 1.3 | 3.5 | 2.2 | 2.0 | 8.6 | 12.0 | 10.7 | 0.4 |

Reading: estimate A′ gives about 46 logical-CPU-hours over the 4.2 h build window, i.e. on average 11.1 busy logical CPUs out of 20 (the machine has 10 physical cores). The load was very uneven: G0–G2 were mostly agent reasoning and short tests, while the G3/G4 campaigns kept 9–12 solver processes busy for about 1.5 h (timeline), on top of surrogate fitting, samplers and tests in parent processes. The recorded solver runs (C, 26 core-hours) are dominated by the periodic-regime study (level-0 training set plus level-1 truths). In that phase CPU and RAM were the binding constraints, not LLM throughput: load reached ~31 on 20 logical CPUs, memory fell to 1.5 GB, and the user-approved cuts (level-1 verification pairs, test-set size, onset level-1 checks) traded CPU-hours for wall-clock time. C is wall-based, so in oversubscribed periods it overstates the CPU each run actually received, and it omits work outside recorded runs (fits, MCMC, tests, the steady study's early discarded passes, T10's stopped map pool).

## Analysis (coordinator, written after the final `aggregate.py report`)

Figures as of the final regeneration (21:25 UTC). The coordinator session keeps accruing tokens until it ends; rerun `aggregate.py collect && aggregate.py report` for later totals.

Scope: one coordinator session (Claude Opus 5.5, effort medium) and 18 Sonnet 5.5 sub-agents
(medium effort, set through the Agent tool's `effort` parameter, recorded on every `spawn`, and VERIFIED in the transcripts: every API request of all 18 workers and of the coordinator carries `"effort":"medium"`). One
earlier, unrelated Sonnet session in the same project directory (16:44–16:54 UTC, before the go-ahead) is
excluded; see "Excluded sessions". Ledger timestamps are UTC; some note texts quote local time (UTC+1).

### Coordinator vs workers
| role | model | agents | output tokens | all tokens | USD | share |
|---|---|---|---|---|---|---|
| coordinator | claude-opus-5-5 | 1 | 213,114 (18.0 %) | 49.4 M (32.3 %) | 16.92 | 36.9 % |
| workers | claude-sonnet-5-5 | 18 | 973,318 (82.0 %) | 103.5 M (67.7 %) | 28.91 | 63.1 % |
| total | | 19 | 1,186,432 | 152.9 M | 45.83 | |
- The coordinator produced ~18 % of output tokens but ~37 % of the cost. Its cost is
  mostly cache reads of a long, growing context (Opus rates, 1 h cache writes). The workers' cost is spread
  over many short contexts (5 min cache writes).
- Policy: every worker row is `claude-sonnet-5-5` (no violation); the coordinator is `claude-opus-5-5`.
  No task was escalated to Opus.

### Spec size vs what the agents did
- Specs are compact and uniform: 5.5–8.3 k characters each (task text plus a shared preamble, and for
  G4/WP5 a shared context block). The Agent prompt itself was a 1-line pointer to the logged spec file, so
  the recorded spec is exactly what each worker read. T00, the 0.8 k-character web check, is the
  exception.
- Effort is not proportional to spec size. Output tokens range 14 k–117 k and tool calls 7–131 for specs of
  similar length. The heavy tail is the compute-bound tasks: T07 (2D-2 on level 2), T09 (steady study),
  T10 (onset map) and T11 (periodic study). Most of their tool calls are polling of background runs, and
  their wall time is solver time, not reasoning. The pure-code tasks (T01–T06, T08, T12–T16) finished in
  3–22 min.

### Retries and rework
- No worker failed and none was respawned (`spawns` = 1 for every task except the re-specs below).
- Re-specs recorded as versioned spawns:
  - T11: v2 compute dial-down, v3 level-0-only, v4 stop at 160 runs plus trimmed analysis. All three were
    user-driven scope changes.
  - T10: v2 added the steady-overlap estimate; v3 stopped the level-1 check and the long validation run.
- Rework caused by defects:
  - T09 found a real solver bug: the `ufe.dfg.steady` cache key was missing `U_max`. It silently
    corrupted 11 of 568 sensitivity rows. T09 re-ran them, and the coordinator fixed the key and added a
    regression test.
  - The coordinator fixed a min-angle bug in T01's quality metric.
  - T09 killed and relaunched its coverage stage after the BLAS-thread oversubscription.
- Process rework from resource incidents: the CPU oversubscription and the memory squeeze (T10
  stability workers, fixed with `maxtasksperchild=1`) cost re-launches and slow-downs, but no results.
- Open quality debt at report time: per-step history stored in unsteady `info` (~1 MB JSON per Study run); level-1 Re_c checked at 8/83 points; 32-point periodic test set; wide binomial CIs on calibration coverage (10–24 truths); stretch goals U-h/U-i and parametric derivatives not done.

### Parallelism
- Build span 4.15 h (includes the post-build reporting phase); sum of sub-agent wall time 12.2 h; sub-agents active (union) 3.82 h.
  Concurrency: max 7, mean 3.20 while any sub-agent was active.
- Waves:
  - G1: 5 workers in parallel, all done in ~5 min.
  - G2: 2 in parallel.
  - G3/G4: overlapping T09, T10 and T11, with G4 started early at the user's request.
  - WP5: 4 GUI workers in parallel on frozen interface stubs, integrated without API mismatches.
- The wall clock is set by solver compute, not by agent reasoning:
  - DFG 2D-2 level-2 runs took 36–49 min each.
  - The steady study pipeline ran ~45 min.
  - The onset map and the periodic study ran > 2 h on a machine with 10 physical cores.
- The binding constraints were CPU and RAM on the shared machine. Agent concurrency was not; it was
  deliberately capped once the machine saturated.

### Reconciliation
- Tool calls: the transcripts carry 1043 tool_use blocks (deduplicated by id) and the
  PostToolUse hooks logged 989.
  - Per agent, the transcript count is the ledger-reported count + 1, because `SubagentHandback` is not
    counted in the Agent result.
  - The hook count is lower for long-running agents. The tool calls without a PostToolUse event are
    `SubagentHandback` and long-running/background `Bash`/`Monitor` calls.
- Tokens: the `subagent_tokens` copied from Agent results into the ledger are not cumulative usage. They
  track the size of the sub-agent's final context: e.g. T09 reported 266 k against 23 M total
  (mostly cache reads) and 117 k output in its transcript. The transcript figures are used for cost.
- Parser fixes made to `aggregate.py` (transcripts are ground truth):
  1. One API message is written as several transcript lines; tool_use blocks are now counted on every
     line, deduplicated by id. The coordinator was undercounted at 106 vs 126.
  2. Sessions without a build SessionStart hook are excluded and listed separately.
  3. Added: task mapping, coordinator/worker split, policy check, parallelism metrics, per-agent
     reconciliation.

### Spec size (with re-specs)
Re-specs add little text but are where rework shows:
- T10: 7.0 k chars + 0.8 k in 2 re-specs.
- T11: 8.1 k + 1.9 k in 3 re-specs.
- T17: 7.7 k + 3.1 k in 1 re-spec (the snapshot-animation feature).

The scope changes came from the user (compute dial-downs, GUI work package, animation), not from
worker failures.

### Timeline and scope
- G0 17:16 UTC; G1 passed 17:28; G2 passed 19:05; G3 passed ~19:36; G4 passed 21:07 UTC.
- The WP5 workbench GUI (user-requested, outside SPEC §9) ran 20:05–21:18 UTC in parallel with G4.
- About a quarter of the coordinator's tokens went to monitoring and user status checks. These include
  resource triage (CPU oversubscription, a memory squeeze, two never-ending watcher loops left by
  workers), not only orchestration proper.
- The coordinator's context grew over 4 h, and cache reads of that context dominate its cost.

### CPU time
See the "CPU time" section, produced by `telemetry/cpu_usage.py`:
- About 46 logical-CPU-hours of machine time, against 46 USD of LLM usage.
- Recorded solver campaigns: 26 core-hours, 13 of them in the periodic study's level-0 training set.
- Machine-side compute, not tokens, set the wall clock from G3 onward.

### Takeaways
1. Frozen interfaces written by the coordinator before each parallel wave (Mesh/Model contracts,
   DFGConfig, workbench stubs) allowed 4–5 workers per wave with zero merge conflicts and no API-mismatch
   rework.
2. The one real correctness bug (a cache key) was caught by a downstream worker through a science-level
   check: a Sobol index looked wrong. It was not caught by unit tests. The dimensional-analysis check
   and known-answer tests paid off.
3. On a single workstation (≈ 46 CPU-hours used in 4.1 h on 10 physical cores), the CPU/RAM budget across concurrent compute-heavy workers needs explicit
   policing: single-thread BLAS, per-worker process caps, `maxtasksperchild`. Agent concurrency was not the
   bottleneck.
