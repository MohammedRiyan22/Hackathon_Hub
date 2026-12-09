import streamlit as st
import pandas as pd
import operations
import components


def show_page():
    config = st.session_state.db_config
    st.header("Dashboard")
    st.caption("A quick overview of your hackathon workspace.")

    stats = operations.get_dashboard_statistics(config)
    components.display_dashboard_metrics(stats)

    st.markdown("---")
    st.subheader("Recent Projects")
    projects = operations.get_projects(config)
    if projects:
        recent = projects[:5]
        frame = pd.DataFrame(recent)
        columns = ["id", "name", "category_name", "status", "priority", "deadline"]
        st.dataframe(frame[[c for c in columns if c in frame.columns]],
                     use_container_width=True, hide_index=True)
    else:
        st.info("No projects have been created yet.")

    st.markdown("---")
    st.subheader("Task Status Overview")

    tasks = operations.get_tasks(config)
    if tasks:
        counts = pd.DataFrame(tasks)["status"].fillna("Unspecified").value_counts().to_dict()
        status_order = ["Pending", "In Progress", "Blocked", "Completed"]
        other_statuses = [status for status in counts if status not in status_order]
        displayed_statuses = status_order + other_statuses
        status_columns = st.columns(min(len(displayed_statuses), 4))

        for index, status in enumerate(displayed_statuses):
            status_columns[index % len(status_columns)].metric(
                status,
                counts.get(status, 0)
            )

        total_tasks = len(tasks)
        completed_tasks = counts.get("Completed", 0)
        completion_rate = completed_tasks / total_tasks if total_tasks else 0

        st.caption(f"Overall task completion: {completion_rate:.0%}")
        st.progress(completion_rate)
    else:
        st.info("No tasks have been created yet.")
