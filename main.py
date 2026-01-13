import streamlit as st
import plotly.express as px
import pandas as pd

df = pd.read_csv("happy.csv")
columns = df.columns

st.title("In Search for Happiness")
x_data = st.selectbox("Select the data for the X-axis",
                      columns)
y_data = st.selectbox("Select the data for the Y-axis",
                      columns)


st.subheader(f"{x_data.title()} and {y_data.title()}")

def get_data(row, column):
    x_value = df[row]
    y_value = df[column]
    return x_value, y_value

x_axis, y_axis = get_data(x_data, y_data)

figure = px.scatter(x=x_axis, y=y_axis, labels={"x": x_data, "y": y_data})
st.plotly_chart(figure)