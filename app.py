import streamlit as st

st.title("EXPENSE TRACKER")

st.write("WELCOME TO EXPENSE TRACKER..!!!")

if "trackers" not in st.session_state:
    st.session_state.trackers =[]

st.subheader("ADD EXPENSE")

month = int(st.number_input("ENTER MONTH NUMBER : ",step=1))
amount = float(st.number_input("ENTER AMOUNT : "))

if st.button("ADD EXPENSE"):
    st.session_state.trackers.append([month,amount])
    st.success("EXPENSE ADDED")

st.subheader("LIST EXPENSE")

if st.button("LIST EXPENSE'S"):
    for i in st.session_state.trackers:
        st.write(i[0]," ",i[1])
    st.success("LISTED ALL")

st.subheader("CALCULATE EXPENSE")

num = int(st.number_input("MONTH NUMBER (1-12)",step=1))

if(st.button("CALCULATE MONTHLY EXPENSE")):
    expense=0
    for i in st.session_state.trackers:
        if(i[0]==num):
            expense+=i[1]
    st.write(expense)
    st.success("CALCULATED SUCCESFULLY")

st.subheader("TOTAL EXPENSE")

if(st.button("TOTAL EXPENSE")):
    expense=0
    for i in st.session_state.trackers:
        expense+=i[1]
    st.write(expense)
    st.success("TOTAL CALCULATED SUCCESFULLY")