import torch
from torch.distributions import multinomial
# 掷10次公平骰子
fair_probs = torch.ones([6]) / 6
print(multinomial.Multinomial(1, fair_probs).sample())
dist = multinomial.Multinomial(10, fair_probs)
result = dist.sample()
print(f"\n10次掷骰结果: {result}")
print(f"统计：")
for i in range(6):
    print(f"  第{i+1}面出现了 {result[i].item()} 次")