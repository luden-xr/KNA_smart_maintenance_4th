import pandas as pd

F_PROC = 'practice/15_사출성형_공정.csv'
F_LOG = 'practice/15_사출성형_로그.csv'


print("=====실습5=====")
df = pd.read_csv(F_PROC)
mask = df['최대사출압'].isna()
mean_val = df['최대사출압'].mean()
median_val = df['최대사출압'].median()
print(f'결측 수{mask.sum()}/ 평균{mean_val:.2f}/ 중앙값{median_val:.2f}')

n_mean = df['최대사출압'].fillna(mean_val)
n_median = df['최대사출압'].fillna(median_val)

print(n_mean.isna().sum())
print(n_median.isna().sum())

matrix = pd.DataFrame(['대체 평균':n_mean ,'대체 중앙값':n_median])
print(matrix)


  