import streamlit as st

left_column, right_column = st.columns(2)

# You can use a columns just like st.sidebar:
left_column.button('Press me !')

# or even better, call streamlit function inside a "with" block:
with right_column:
    chosen = st.radio(
        'Sorting hat',
        ("Gryffinder","Ravenclaw","Hufflepuff","Slytherin")
    )
    st.write(f"You are in {chosen} house!")