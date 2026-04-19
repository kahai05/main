import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# ==========================================
# 任务 1: 数据预处理
# ==========================================
df = pd.read_csv('ICData.csv') # 已根据你的数据改为默认逗号分隔

df['交易时间'] = pd.to_datetime(df['交易时间'])
df['hour'] = df['交易时间'].dt.hour

df['ride_stops'] = np.abs(df['下车站点'] - df['上车站点'])
initial_count = len(df)
df = df[df['ride_stops'] != 0].copy()

df.dropna(inplace=True)

# ==========================================
# 任务 2: 时间分布分析
# ==========================================
boarding_df = df[df['刷卡类型'] == 0]
hours_arr = boarding_df['hour'].values

morning_peak_count = np.sum(hours_arr < 7)
late_night_count = np.sum(hours_arr >= 22)
total_boarding = len(hours_arr)

hour_counts = boarding_df['hour'].value_counts().sort_index()
plt.figure(figsize=(10, 5))
colors = ['#ff9999' if (h < 7 or h >= 22) else '#66b3ff' for h in range(24)]

plt.bar(hour_counts.index, hour_counts.values, color=colors)
plt.title('24 小时刷卡量分布图')
plt.xlabel('小时 (0~23)')
plt.ylabel('刷卡量（次）')
plt.xticks(np.arange(0, 24, 2))
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.savefig('hour_distribution.png', dpi=150)
plt.show()

# ==========================================
# 任务 3: 线路站点分析
# ==========================================
def analyze_route_stops(df, route_col='线路号', stops_col='ride_stops'):
    result = df.groupby(route_col)[stops_col].agg(['mean', 'std']).reset_index()
    result.columns = [route_col, 'mean_stops', 'std_stops']
    return result.sort_values(by='mean_stops', ascending=False)

route_analysis = analyze_route_stops(df)
top_15_routes = route_analysis.head(15)
plt.figure(figsize=(10, 8))
sns.barplot(
    data=top_15_routes,
    y='线路号',
    x='mean_stops',
    hue='线路号',
    palette='Blues_d',
    orient='h',
    capsize=0.3,
    legend=False
)
plt.errorbar(
    x=top_15_routes['mean_stops'],
    y=range(len(top_15_routes)),
    xerr=top_15_routes['std_stops'],
    fmt='none', c='black', capsize=3
)
plt.title('平均搭乘站点数最高的前 15 条线路')
plt.xlabel('平均搭乘站点数')
plt.ylabel('线路号')
plt.savefig('route_stops.png', dpi=150)
plt.show()

# ==========================================
# 任务 4: 高峰小时系数计算
# ==========================================
peak_hour = boarding_df['hour'].value_counts().idxmax()
peak_hour_df = boarding_df[boarding_df['hour'] == peak_hour].copy()
peak_hour_count = len(peak_hour_df)

peak_hour_df.set_index('交易时间', inplace=True)
max_5min_swipes = peak_hour_df.resample('5min').size().max()
phf5 = peak_hour_count / (12 * max_5min_swipes)

max_15min_swipes = peak_hour_df.resample('15min').size().max()
phf15 = peak_hour_count / (4 * max_15min_swipes)

print(f"\n高峰小时：{peak_hour:02d}:00 ~ {peak_hour+1:02d}:00，刷卡量：{peak_hour_count} 次")
print(f"PHF5 = {phf5:.4f}, PHF15 = {phf15:.4f}")

# ==========================================
# 任务 5: 线路驾驶员信息批量导出
# ==========================================
target_routes = df[(df['线路号'] >= 1101) & (df['线路号'] <= 1120)]
output_dir = '线路驾驶员信息'
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

for r_id in sorted(target_routes['线路号'].unique()):
    r_data = target_routes[target_routes['线路号'] == r_id]
    relations = r_data[['车辆编号', '驾驶员编号']].drop_duplicates()
    file_path = os.path.join(output_dir, f'{r_id}.txt')
    with open(file_path, 'w', encoding='utf-8') as f:
        content = f"线路号: {r_id} 车辆编号 驾驶员编号 "
        rel_list = [f"{int(row['车辆编号'])} {int(row['驾驶员编号'])}" for _, row in relations.iterrows()]
        f.write(content + " ".join(rel_list))
    print(f"文件已生成: {file_path}")

# ==========================================
# 任务 6: 服务绩效排名与热力图
# ==========================================
metrics = {'司机': '驾驶员编号', '线路': '线路号', '上车站点': '上车站点', '车辆': '车辆编号'}
top_10_data = {}
for label, col in metrics.items():
    top_10 = boarding_df[col].value_counts().head(10)
    top_10_data[label] = top_10

# 这里修复了 pd.DataFrame 的拼写
heatmap_data = pd.DataFrame([top_10_data[k].values for k in metrics.keys()],
                            index=metrics.keys(),
                            columns=[f'Top{i}' for i in range(1, 11)])

plt.figure(figsize=(12, 6))
sns.heatmap(heatmap_data, annot=True, fmt='g', cmap='YlOrRd')
plt.title('服务绩效 Top 10 维度热力图')
plt.savefig('performance_heatmap.png', dpi=150, bbox_inches='tight')
plt.show()

conclusion = "通过热力图观察，Top 1线路与核心站点的客流量远超其他实体，存在显著的客流聚集现象。部分司机的服务人次非常突出，表明其所在线路属于热点线路。"
print(f"\n结论说明：\n{conclusion}")