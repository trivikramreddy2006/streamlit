##it is a tool that runss on python declarative code
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import requests
# st.title("my first streamlit app")
# st.header("this is a header")
# st.subheader("this is a sub")
# st.write("this is a write function")

# numb=st.selectbox("select a number",[1,2,3,4,5])
# st.write(f"your choose {numb} excellent choice")

# st.success("yu have successfully created your first streamlit statement")

##widgets
# st.title("chai maker app")
# if st.button("make a chai"):
#     st.success("your chai is brewed")
# add_masala=st.checkbox("add masala")
# if add_masala:
#     st.write("masala added")

# tea_type=st.radio("pick your chai base:",["milk","honey","sugar","water"])
# st.write(f"you picked {tea_type} as your chai base")

# flavour=st.selectbox("pick your flavour",["ginger","tulsi","elaichi","lemon"])
# st.write(f"{flavour} will be added to your chai")

# sugar=st.slider("how much sugar do you want?",0,5,4)
# st.write(f"{sugar} will be added to your chai")

# cups=st.number_input("how many cups of chai do you want?",min_value=1,max_value=10,step=1)
# st.write(f"you selected {cups} cups")

# name=st.text_input("enter your name")
# if name:
#     st.write(f"hello {name},your chai will be ready soon")

# dob=st.date_input("enter your date of birth")
# st.write(f"your date of birth is {dob}")


##chapter 3
# st.title("chai taste poll")
# col1,col2=st.columns(2)
# with col1:
#     st.header("masala chai")
#     vote1=st.button("vote for masala chai")

# with col2:
#     st.header("adrak chai")
#     st.image("https://imgs.search.brave.com/AfT-Loo1zY1AHfpu0h5n29DjmIOWZktWSbv023GazbA/rs:fit:500:0:1:0/g:ce/aHR0cHM6Ly9jZG4u/Y3JlYXRlLnZpc3Rh/LmNvbS9hcGkvbWVk/aWEvc21hbGwvMjA3/NTM1MTgyL3N0b2Nr/LXBob3RvLXN1cGVy/aGVyby1sZXR0ZXIt/dXBwZXJjYXNlLXJl/bmRlci1zdHlsaXpl/ZC1yZXRyby12aW9s/ZXQtYmVpZ2UtZm9u/dC1pc29sYXRlZA",width=100)
#     vote2=st.button("vote for adrka chai")
# if vote1:
#     st.write("thanks for voting masala chai")
# elif vote2:
#     st.write("thanks for voting adrak chai")

# name=st.sidebar.text_input("enter your name:")
# tea=st.sidebar.selectbox("choose your tea:",["masala","adrak","green","black"])

# with st.expander("show chai making steps:"):
#     st.write("""
#              1.boil water\n
#              2.add tea leaves\n
#              3.serve hot""")
# st.markdown('###welcome to chai app')

##chapter 4
# st.title("chai sales dashboard")
# file=st.file_uploader("upload your csv file",type=["csv"])
# if file:
#     df=pd.read_csv(file)
#     st.subheader("data preview")
#     st.dataframe(df.head())
# if file:
#     st.subheader("summary stats)")
#     st.write(df.describe())
# if file:
#     names=df["Name"].unique()
#     selected=st.checkbox("filter by names",names)
#     filtered_df=df[df["Name"]==selected]

##chapter 5
st.title("live currency converter")
amount=st.number_input("enter the amount in INR:",min_value=1)
target_currency=st.selectbox("convert to:",["USD","EUR","GBP","JPY"])
if st.button("convert"):
    url="https://api.exchangerate-api.com/v4/latest/INR"
    response=requests.get(url)
    if response.status_code==200:
        data=response.json()
        data_rates=data["rates"][target_currency]
        converted_amount=amount*data_rates
        st.success(f"{amount} INR is equal to {converted_amount} {target_currency}")
    else:
        st.error("failed to fetch exchange rates")