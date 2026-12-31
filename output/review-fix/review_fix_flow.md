# review_fix 流程图

```mermaid
flowchart TD
    S0[["审查-修复循环"]]
    S0_0["代码审查"]
    S0_1["自动修复"]
    S0_0 --> S0_1
    S0 --> S0_0
    S0_1 -. 条件仍成立 .-> S0
```
