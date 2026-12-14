# 使い方

`shop.pricing.total` は、明細の合計に割引を 1 回だけ適用する。

```python
from shop.pricing import total

total([1000, 500, 500], 25)  # 1500
```
