import sys
import os

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from data.generate_data import generate_data
from src.reconcile import reconcile

st.title("Payments Reconciliation Dashboard")

platform, bank = generate_data()

st.subheader("Platform Data")
st.dataframe(platform)

st.subheader("Bank Data")
st.dataframe(bank)

result = reconcile(platform, bank)

st.subheader("Issues")
st.write(result["issues"])

st.subheader("Duplicates in Bank")
st.dataframe(result["dup_bank"])

st.subheader("Refund Issues")
st.dataframe(result["refund_issues"])