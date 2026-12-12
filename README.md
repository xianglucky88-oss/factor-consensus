# factor-consensus

有限状态模型的精确推断参考库。Factor 使用有理数张量保存概率质量，供小规模模型验证、证据更新和决策比较。 库使用 Python 3.11.2 标准库。在仓库根目录即可导入。

```sh
python3.11 -m unittest discover -s tests -v
docker build -t factor-consensus .
docker run --rm factor-consensus
```


```python
from fractions import Fraction
from factor_consensus import Axis, Factor, posterior

alarm = Axis('alarm', ('off', 'on'))
weather = Axis('weather', ('dry', 'wet'))
joint = Factor((alarm, weather), (6, 2, 1, 3))
assert posterior([joint], ['weather'], {'alarm': 'on'}).mass == (Fraction(1, 4), Fraction(3, 4))
```

张量最右边的轴变化最快。同名轴需要相同状态顺序。输入可使用整数、Fraction 或精确分数文本。零质量的条件分布使用显式异常，条件表中的零质量父配置保留为 `None`。稠密因子的内存随轴数量增长，适用场景是小规模参考计算。

## 带内存预算的精确推断

`bounded_posterior(factors, keep, observed, max_cells=...)` 返回精确后验及消元计划。它先根据逻辑轴和观测计算中间因子形状，每步优先消去预计需要最小稠密乘积表的轴。计划保存参与因子、输出轴、乘积表大小及最大单表大小。并列时优先选择更小的投影，随后按输入轴顺序解决并列。

预检涵盖条件化因子、中间乘积和最终输出。超限时 `FactorBudgetExceeded` 给出阶段、所需单元数和上限。预算约束单张新建的表，进程内存还包括调用方输入、同时存活的表以及有理数对象。消元顺序采用贪心选择。

传入 `max_states` 时改用精确顺序搜索。若观测后有 H 个待消轴，搜索需要 2ᴴ 个子集状态。超过上限立即抛出 `SearchBudgetExceeded`。在同一已消轴集合下，剩余轴之间是否相邻只取决于原图中是否存在内部节点全被消去的路径。动态规划据此求各子集的最小后续峰值并回溯顺序，再把顺序编译为带槽号的计划。优化对象是逐轴消元时最大单表的单元数，未优化总计算量。

例如四条边 `ac, ad, bc, bd` 的状态数分别取 `a=3, b=3, c=2, d=5`，保留 `d`。贪心先消 `c`，下一步需 45 个单元。使用 `max_states=8, max_cells=30` 则能完成推断。可运行 `tests/test_optimal_order.py` 中的小图全排列对照。
