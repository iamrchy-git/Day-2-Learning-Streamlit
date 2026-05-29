import streamlit as st

x = st.slider('x')
st.write(x,'Squared is',x * x)


"""" Text Input"""
st.text_input("Your Name",key="name")
# You can access the value at any point with:

st.session_state.name



"""" Use Check Boxes to show / hide data"""
import numpy as np
import pandas as pd

if st.checkbox('Show dataframe'):
    chart_data = pd.DataFrame(
        np.random.randn(20,3),
        columns=['a','b','c']
    )
    chart_data



""""" Selectbox for options """
df = pd.DataFrame({
    'first columns':[1,2,3,4],
    'second column':[10,20,30,40]
})

option = st.selectbox(
    'Which number do you like best',
    df['first columns']

)

'You selected:',option
