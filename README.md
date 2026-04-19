## 1. 任务拆解与 AI 协作策略
本次任务拆解为四个阶段：
1. 数据清洗阶段：利用 Pandas 处理制表符分隔符和时间格式转换，并由 AI 辅助识别异常的 0 站点记录。
2. 统计计算阶段：通过 AI 生成任务 3 的函数签名，并使用 Numpy 的布尔索引进行高效的时段筛选。
3. 高级聚合阶段：在任务 4 中，要求 AI 按照 5 分钟和 15 分钟粒度进行重采样聚合，这是计算 PHF 的核心。
4. 可视化阶段：分别调用 matplotlib 和 seaborn 库，由 AI 辅助调整颜色映射（Palette）和误差棒参数。

## 2. 核心 Prompt 迭代记录
*   **初代 Prompt**：帮我写一个计算高峰小时系数 PHF 的代码。
*   **AI 生成的问题**：AI 默认使用了固定的小时窗口，没有按照要求先自动识别全天刷卡量最高的小时。
*   **优化后的 Prompt**：请先统计 `boarding_df` 中 `hour` 的频次找到最大值对应的小时，然后对该小时内的数据以 5min 和 15min 为窗口执行 `resample().size().max()`，最后代入公式 PHF = 总量 / (倍数 * 最大片段量)。

## 3. Debug 记录
*   **报错现象**：画图时中文显示为方块。
*   **解决过程**：通过搜索了解到 matplotlib 需要手动指定中文字体，加入了 `plt.rcParams['font.sans-serif'] = ['SimHei']` 后解决。
*   **逻辑偏差**：任务 1 中计算 `ride_stops` 时忘记取绝对值，导致出现负数站点数，后加入 `np.abs()` 修正。

## 4. 人工代码审查（任务 4 核心代码逐行注释）
```python
# 找到全天刷卡量最高的小时索引
peak_hour = boarding_df['hour'].value_counts().idxmax()
# 筛选出该高峰小时内的所有刷卡记录
peak_hour_df = boarding_df[boarding_df['hour'] == peak_hour].copy()
# 记录该小时的总刷卡量用于分子计算
peak_hour_count = len(peak_hour_df)

# 将交易时间设为索引，以便进行时间序列重采样
peak_hour_df.set_index('交易时间', inplace=True)
# 以5分钟为一个窗口进行聚合，取所有窗口中刷卡量最大的那个
max_5min_swipes = peak_hour_df.resample('5min').size().max()
# 根据公式计算PHF5：总次数 / (12个5分钟片段 * 最大片段量)
phf5 = peak_hour_count / (12 * max_5min_swipes)
