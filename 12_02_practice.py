import pandas as pd
F = 'practice/12_metro_compressor.csv' 
F_D = 'practice/12_metro_digital.csv' 


# print("-----실습1-----")
# df = pd.read_csv(F)
# print(df.head())

# print(df.tail())
# print(df.head(3))
# print(df.tail(10))
# #인덱스3번째에서 오일온도가 NaN값 가짐

# print("-----실습2-----")
# df = pd.read_csv(F_D)
# print(df.shape)

# print(df.columns.tolist())

# print(df.dtypes)
# print(df.head())
# print(f'이 표는 {df.shape}크기,str1개 int64-3개, 값은 0과 1')

# print("-----실습3-----")
# df = pd.read_csv(F)
# df.info()
# print(f'전체 행 수 200개/오일온도 199개/ 결측 1개')


# print("------실습4------")
# df = pd.read_csv(F)
# desc = df.describe().round(2)
# print(f'전체요약\n{desc}')

# print(desc.loc[['mean','50%']])
# mm = desc.loc['mean','모터전류']
# mmed = desc.loc['50%','모터전류']

# print(f'모터전류 평균{mm}/모터전류 중앙값{mmed}')
# motor = df['모터전류']
# act = df['가동상태']

# act_mean = motor[act == '가동'].mean().round(2)
# stop_mean = motor[act == '정지'].mean().round(2)

# print(f'모터 전류 평균-> 가동시:{act_mean}/ 정지시:{stop_mean}')

print("=====실습6=====")
df = pd.read_csv('practice/12_metro_small.csv')
print(df.head())
print(df.shape)
df.info() #결측있는 열 = 오일온도

