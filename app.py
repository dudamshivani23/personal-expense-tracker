import streamlit as st
import pandas as pd

# Page Settings
st.set_page_config(
    page_title="Personal Expense Tracker",
    layout="wide"
)

# Sidebar Navigation
st.sidebar.title("📌 Navigation")

page = st.sidebar.radio(
    "Go To",
    ["Home", "Add Transaction", "View Transactions", "Summary"]
)

# Store Data
if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(
        columns=["Title", "Amount", "Category"]
    )

# HOME PAGE
if page == "Home":

    st.title("💰 Personal Expense Tracker")

    st.write(
        "This application helps users manage their income and expenses easily."
    )

    st.subheader("🎯 Features")

    st.markdown("""
    - Add Income
    - Add Expenses
    - View Transactions
    - Calculate Balance
    - Category-wise Expense Summary
    """)

# ADD TRANSACTION
elif page == "Add Transaction":

    st.header("➕ Add Transaction")

    title = st.text_input("Enter Title")

    amount = st.number_input(
        "Enter Amount",
        min_value=0
    )

    category = st.selectbox(
        "Select Category",
        ["Travel", "Food", "Shopping", "Bills"]
    )

    if st.button("Add Expense"):

        new_data = pd.DataFrame({
            "Title": [title],
            "Amount": [amount],
            "Category": [category]
        })

        st.session_state.data = pd.concat(
            [st.session_state.data, new_data],
            ignore_index=True
        )

        st.success("Expense Added Successfully!")

# VIEW TRANSACTIONS
elif page == "View Transactions":

    st.header("📋 Transaction History")

    st.dataframe(st.session_state.data)

# SUMMARY
elif page == "Summary":

    st.header("📊 Expense Summary")

    if not st.session_state.data.empty:

        total = st.session_state.data["Amount"].sum()

        st.write(f"### Total Expense: ₹{total}")

        category_summary = (
            st.session_state.data.groupby("Category")["Amount"]
            .sum()
        )

        st.bar_chart(category_summary)

    else:
        st.warning("No transactions added yet!")