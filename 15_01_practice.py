import pandas as pd

F_PROC = 'practice/15_사출성형_공정.csv'
F_LOG = 'practice/15_사출성형_로그.csv'

#결측 처리
#-종류: NaN, None, NA,NaT
# 표현은 달라도 isna()로 결측 여부 확인 가능

# s = pd.Series([10, None, 20])
# print(s.mean()) #15.0 ->NaN 값이 있따고 해서 계산이 멈춘다!



# print("-----실습1-----")
# df = pd.read_csv(F_LOG)
# print(df.shape)

# nan_col = df.isna().sum()
# nan_total = nan_col.sum()
# print("한 열에 몇개?\n", nan_col)
# print("NaN 전체 개수\n", nan_total)

# cnt_zero = (df['사출압력'] == 0).sum()
# cnt_vel = (df['스크루속도'] == -999).sum()
# cnt_nine = (df['배럴온도'] == 999).sum()

# print(cnt_zero, cnt_vel, cnt_nine)


# print("-----실습2-----")
# df=pd.read_csv(F_PROC)
# print(df.shape, df.head(3).to_string(index=False))
# df.info()
# max_vel=df['최대사출속도'].describe()
# print(max_vel[['count','min','max']])


print("-----실습3-----")


print("-----실습4-----")



# print('------실습5-----')
# df=pd.read_csv(F_PROC)
# missing_rate = df.isna().mean()*100
# top3_miss = missing_rate.sort_values(ascending=False).head(3).round(1)
# for x in top3_miss:
#         print(x,"%")

# row_nan = df.isna().sum(axis=1) #한 행의 결측치 개수는?

# nan_row = (row_nan== 0).sum()  #결측치 ㅇ
# nonan_row = (row_nan > 0).sum() #결측치 ㄴㄴ
# more_than_five = (row_nan >= 5).sum()

# print(f'결측치 있는 행{nonan_row}/결측치 없는 행{nan_row}/결측치 5개 이상인 행{more_than_five}')

# 