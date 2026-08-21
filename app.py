import streamlit as st
import pandas as pd
import numpy as np
st.title("Hello, Streamlit")
st.write("this is my first streamlit :streamlit:")
st.text("let's get started")
name = st.text_input("Enter your Name :")

if st.button("Greets!"):
    st.success(f"Hello {name} !* Ma'am")

df =  pd.DataFrame(np.random.randn(10,2), columns =['A','B'])
st.line_chart(df)
st.bar_chart(df)

st.video("https://youtu.be/q3AuP01daL4?si=YkMUO8Lb6HEZ3l3j")
st.image("https://tse2.mm.bing.net/th/id/OIP.7cRYFyLoDEDh4sRtM73vvwHaDg?r=0&pid=Api&P=0&h=180")

upload_file = st.file_uploader("upload a csv.",type="csv")
if upload_file:
    df=pd.read_csv(upload_file)
    st.dataframe(df)

st.sidebar.title("Navigator")

st.number_input("Enter your marks",min_value=0,max_value=100)
st.slider("Choose your body temperature", min_value=0,max_value=100)
st.slider("Give rating",0,10)
st.text_area("Enter 300s word essay:")
st.markdown("I am **Bold**, I am *ittalic*,I am 'code'[YCCE](http://ycce.edu/)")
st.code("for i in range(5):print(i)",language="python")
st.selectbox("select your Grade",["A","B","C"])
st.multiselect("select your choice",["chutti","roj chutti"])