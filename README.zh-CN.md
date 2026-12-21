# Rattle 实证笔记 · 一条线路的两端

**VOLT 0.2.0-rc6-preview · 研究预览版**

[English](README.md) · [VOLT RC6](https://github.com/xiule0108/volt/blob/v0.2.0-rc6-preview/README.zh-CN.md) · [试验记录](evidence/mutations.jsonl)

把线路接收端的索引从 `to[k]` 写成 `from[k]`，两个索引仍可能都在合法范围内。RC5 的故障注入版完成证明构建，运行时也成功退出，但两次场景中末端电流相对原程序的最大偏差达到 **0.298194 kA**。[RC5 原始记录](evidence/baseline/mutations.jsonl)把这个现象定位到 VOLT 的契约覆盖范围。

RC6 把端点读取放进接收完整编译网架的 [terminals 函数](https://github.com/xiule0108/volt/blob/v0.2.0-rc6-preview/src/verified.rt)。[Terminals 规约](https://github.com/xiule0108/volt/blob/v0.2.0-rc6-preview/specs/Lib.antt)要求返回的有序对分别等于当前行发送列、接收列，且两项均在母线范围内。反向条件还要求每个符合规约的端点对都能被返回。这样，遇到合法行就返回空值也会触发证明失败。

| 故意更改的内容 | 首先发现问题的位置 | 复核记录 |
|---|---|---|
| 接收端误取发送列，接收端固定取第 0 行，对调两端，合法行返回空值 | 4 次证明拒绝 | [误列](evidence/mutations/wrong_index.log) · [误行](evidence/mutations/wrong_row.log) · [交换](evidence/mutations/swapped.log) · [空值](evidence/mutations/empty.log) |
| 把严格阈值改成含等号，停止行号递增，把缩放乘法改成加法 | 3 次证明拒绝 | [阈值](evidence/mutations/equality.log) · [行号](evidence/mutations/duplicate.log) · [缩放](evidence/mutations/scale.log) |
| 调用方另行覆盖接收端，反接编译行，漏报场景，重复场景 | 4 次运行时拒绝 | [变异记录](evidence/mutations.jsonl) |
| 只把输出的末端电流写成首端电流 | 1 次外部比对发现 | 末端数值最大偏差 **0.271085 kA** |

[脚本](experiments/mutations.py)每次只改一处，单独构建完整 `volt_proved`。构建成功的变体再用同一台账运行两行 `inspect-series`。最后一项比较变体与基线程序，另在主仓用 pandapower 复算设备电流。电流偏差是故意改错后的读数。

编译证明约束的是从已编译网架读取有序索引的函数。运行时还把读到的两端和建表时保存的有序对比较。网架是否忠实于原台账、潮流数值和最终输出字段分别接受独立试验。根据 [Rattle 的可信基础说明](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/THREAT_MODEL.md)，本例可归因于 VOLT 先前遗漏了业务规约，确认的上游缺陷为 **0 项**。

用 Python 3.12 或更高版本在本仓库目录运行 `python3 -B verify.py` 可复算记录。与主仓并排放置时会核对日志和脚本是否逐字节一致。重新编译见[复现说明](https://github.com/xiule0108/volt/blob/v0.2.0-rc6-preview/docs/reproduce.md)。[Apache-2.0 许可](LICENSE)。
