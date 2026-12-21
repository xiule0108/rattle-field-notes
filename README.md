# Rattle field notes · Both ends of a branch

**VOLT 0.2.0-rc6-preview · Research Preview**

[中文](README.zh-CN.md) · [VOLT RC6](https://github.com/xiule0108/volt/blob/v0.2.0-rc6-preview/README.md) · [Records](evidence/mutations.jsonl)

An in-range index can still select the wrong bus. In the [RC5 control](evidence/baseline/mutations.jsonl), changing the receiving index from `to[k]` to `from[k]` passed the proof build and execution. The maximum change to receiving current across the two scenarios was **0.298194 kA**.

RC6 moves the lookup into [terminals](https://github.com/xiule0108/volt/blob/v0.2.0-rc6-preview/src/verified.rt), taking a compiled grid and a row. The [specification](https://github.com/xiule0108/volt/blob/v0.2.0-rc6-preview/specs/Lib.antt) requires the returned ordered pair to match both columns of that row and both bus indices to be in bounds. Its converse requires every valid pair to be returned. A function that always returns an empty result fails the converse.

| Deliberate edit | First detection | Evidence |
|---|---|---|
| Read the sending column twice, use row zero, reverse the pair, return an empty result | 4 proof rejections | [Column](evidence/mutations/wrong_index.log) · [Row](evidence/mutations/wrong_row.log) · [Swap](evidence/mutations/swapped.log) · [Empty](evidence/mutations/empty.log) |
| Make a strict bound inclusive, freeze the row counter, replace multiplication by addition | 3 proof rejections | [Bound](evidence/mutations/equality.log) · [Order](evidence/mutations/duplicate.log) · [Scale](evidence/mutations/scale.log) |
| Override the receiving index in the caller, reverse an input branch, skip a scenario, duplicate a scenario | 4 runtime rejections | [Records](evidence/mutations.jsonl) |
| Serialize the sending current in the receiving field | 1 external comparison | Maximum difference **0.271085 kA** |

The [experiment](experiments/mutations.py) makes one edit in an isolated package and runs the full `volt_proved` build. Successful builds receive two identical `inspect-series` scenarios. The last control compares the altered output against the original executable. Separate main-repository tests compare terminal currents with pandapower.

The theorem covers ordered lookup on the compiled grid. Runtime checks compare the result against the pair saved at construction. Conversion fidelity, numerical results and output formatting each need separate evidence. Within the published [Rattle trust model](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/THREAT_MODEL.md), the reproduced defect was a missing VOLT contract. Confirmed upstream defects in this study total **zero**.

Use Python 3.12 or newer. Run `python3 -B verify.py` in a clean checkout of this repository. With the repositories side by side, it also compares the records and mutation script byte for byte. See [reproduction](https://github.com/xiule0108/volt/blob/v0.2.0-rc6-preview/docs/reproduce.md) and the [Apache-2.0 license](LICENSE).
