import pandas as pd
import plotly.express as px
import streamlit as st
st.set_page_config(page_title='데이터 시각화', page_icon='📊', layout='wide')
st.title('📊 데이터 업로드 & 기술통계 시각화')
st.write('CSV 파일을 업로드하면 주요 변수의 기술통계와 분포를 plotly 차트로 보여줍니다.')
uploaded = st.file_uploader('CSV 파일을 올려 주세요 (예: SeoulBikeData.csv)', type='csv')
if uploaded is None:
    st.info('👆 파일을 올리면 분석이 시작됩니다.')
    st.stop()
try:
    df = pd.read_csv(uploaded)
except Exception:
    uploaded.seek(0)
    df = pd.read_csv(uploaded, encoding='latin1')
st.success(f'업로드 완료! {df.shape[0]:,}행 x {df.shape[1]}열')
st.subheader('1. 데이터 미리보기')
st.dataframe(df.head(10), use_container_width=True)
num_cols = df.select_dtypes('number').columns.tolist()
if len(num_cols) == 0:
    st.warning('숫자형 변수가 없어 시각화를 만들 수 없습니다.')
    st.stop()
st.subheader('2. 기술통계 요약표')
st.dataframe(df[num_cols].describe().round(2), use_container_width=True)
st.subheader('3. 변수별 분포 살펴보기')
col = st.selectbox('변수를 선택하세요', num_cols)
c1, c2 = st.columns(2)
fig1 = px.histogram(df, x=col, nbins=40, title=f'{col} 히스토그램')
c1.plotly_chart(fig1, use_container_width=True)
fig2 = px.box(df, y=col, title=f'{col} 박스플롯')
c2.plotly_chart(fig2, use_container_width=True)
st.subheader('4. 두 변수의 관계 (산점도)')
x_col = st.selectbox('가로축(X)', num_cols, index=0)
y_col = st.selectbox('세로축(Y)', num_cols, index=min(1, len(num_cols) - 1))
fig3 = px.scatter(df, x=x_col, y=y_col, opacity=0.4, title=f'{x_col} vs {y_col}')
st.plotly_chart(fig3, use_container_width=True)
cat_cols = [c for c in df.columns if c not in num_cols and df[c].nunique() <= 10]
if len(cat_cols) > 0:
    st.subheader('5. 그룹별 비교 (박스플롯)')
    g_col = st.selectbox('그룹 변수', cat_cols)
    v_col = st.selectbox('비교할 값', num_cols, key='groupval')
    fig4 = px.box(df, x=g_col, y=v_col, color=g_col, title=f'{g_col}별 {v_col} 분포')
    st.plotly_chart(fig4, use_container_width=True)
