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

def set_flash_message(message, message_type="success"):
    st.session_state["flash_message"] = message
    st.session_state["flash_type"] = message_type


def show_flash_message():
    message = st.session_state.pop("flash_message", None)
    message_type = st.session_state.pop("flash_type", "success")

    if message:
        if message_type == "success":
            st.success(message)
        elif message_type == "error":
            st.error(message)
        elif message_type == "info":
            st.info(message)
        elif message_type == "warning":
            st.warning(message)

@st.dialog("Confirm Deletion")
def confirm_delete(item_name, delete_action, success_message):

    st.warning(
        f"Are you sure you want to delete **{item_name}**?"
    )

    st.caption("This action cannot be undone.")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Cancel", use_container_width=True):
            st.rerun()

    with col2:
        if st.button(
            "Yes, Delete",
            type="primary",
            use_container_width=True
        ):
            try:
                delete_action()

                set_flash_message(
                    success_message,
                    "success"
                )

                st.rerun()

            except Exception as e:
                st.error(f"Unable to delete {item_name}: {e}")