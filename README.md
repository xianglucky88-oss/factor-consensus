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
