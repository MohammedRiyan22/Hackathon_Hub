import streamlit as st
import pandas as pd


def display_dashboard_metrics(statistics):
    first = st.columns(3)
    second = st.columns(3)

    metrics = [
        ("Total Projects", statistics.get("total_projects", 0)),
        ("Active Projects", statistics.get("active_projects", 0)),
        ("Team Members", statistics.get("total_members", 0)),
        ("Total Tasks", statistics.get("total_tasks", 0)),
        ("Completed Tasks", statistics.get("completed_tasks", 0)),
        ("Pending Tasks", statistics.get("pending_tasks", 0))
    ]

    for column, (label, value) in zip(first + second, metrics):
        column.metric(label, value)


def display_table(records, columns=None):
    if not records:
        st.info("No records found.")
        return
    frame = pd.DataFrame(records)
    if columns:
        available = [column for column in columns if column in frame.columns]
        frame = frame[available]
    st.dataframe(frame, use_container_width=True, hide_index=True)


def show_error(message):
    st.error(message)


def show_success(message):
    st.success(message)
