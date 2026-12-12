import streamlit as st
import operations
import components
import utils
from datetime import date


STATUSES = ["Pending", "In Progress", "Blocked", "Completed"]
PRIORITIES = ["Low", "Medium", "High", "Critical"]


def show_page():
    config = st.session_state.db_config
    st.header("Tasks")
    components.show_flash_message()
    projects = operations.get_projects(config)
    members = operations.get_team_members(config)
    tasks = operations.get_tasks(config)

    project_map = {f'{p["name"]} (ID: {p["id"]})': p["id"] for p in projects}
    member_map = {"Unassigned": None}
    member_map.update({f'{m["name"]} (ID: {m["id"]})': m["id"] for m in members})

    view_tab, create_tab, manage_tab = st.tabs(["View Tasks", "Create Task", "Manage Tasks"])

    with view_tab:
        if tasks:
            status_filter = st.selectbox("Filter by Status", ["All"] + STATUSES)
            search = st.text_input("Search task title").lower()
            filtered = [
                t for t in tasks
                if (status_filter == "All" or t["status"] == status_filter)
                and search in t["title"].lower()
            ]
            components.display_table(filtered, ["id", "title", "project_name", "assignee_name", "status", "priority", "deadline"])
        else:
            st.info("No tasks created yet.")

    with create_tab:
        if not projects:
            st.info("Create a project before adding tasks.")
        else:
            with st.form("create_task_form"):
                title = st.text_input("Task Title")
                description = st.text_area("Description")
                project = st.selectbox("Project", list(project_map))
                assignee = st.selectbox("Assign To", list(member_map))
                status = st.selectbox("Status", STATUSES)
                priority = st.selectbox("Priority", PRIORITIES, index=1)
                deadline = st.date_input("Deadline", value=date.today())
                submitted = st.form_submit_button("Create Task")

            if submitted:
                if not utils.validate_required(title):
                    st.error("Task title is required.")
                else:
                    operations.create_task(config, {
                        "title": title.strip(), "description": description.strip(),
                        "assigned_to": member_map[assignee], "project_id": project_map[project],
                        "status": status, "priority": priority, "deadline": deadline
                    })
                    components.set_flash_message(
                        "Task created successfully! 🎉"
                    )
                    st.rerun()

    with manage_tab:
        if not tasks:
            st.info("There are no tasks to manage.")
        elif not projects:
            st.info("Create a project before managing tasks.")
        else:
            choices = {f'{t["title"]} (ID: {t["id"]})': t for t in tasks}
            selected = choices[st.selectbox("Select Task", list(choices))]
            current_project = next(
                (label for label, project_id in project_map.items() if project_id == selected["project_id"]),
                list(project_map)[0]
            )
            current_assignee = next(
                (label for label, member_id in member_map.items() if member_id == selected["assigned_to"]),
                "Unassigned"
            )
            with st.form("update_task_form"):
                title = st.text_input("Task Title", value=selected["title"])
                description = st.text_area("Description", value=selected["description"] or "")
                project = st.selectbox("Project", list(project_map), index=list(project_map).index(current_project))
                assignee = st.selectbox("Assign To", list(member_map), index=list(member_map).index(current_assignee))
                status = st.selectbox("Status", STATUSES, index=STATUSES.index(selected["status"]) if selected["status"] in STATUSES else 0)
                priority = st.selectbox("Priority", PRIORITIES, index=PRIORITIES.index(selected["priority"]) if selected["priority"] in PRIORITIES else 1)
                deadline = st.date_input("Deadline", value=selected["deadline"] or date.today())
                update = st.form_submit_button("Update Task")

            if update:
                if not utils.validate_required(title):
                    st.error("Task title is required.")
                else:
                    operations.update_task(config, selected["id"], {
                        "title": title.strip(), "description": description.strip(),
                        "assigned_to": member_map[assignee], "project_id": project_map[project],
                        "status": status, "priority": priority, "deadline": deadline
                    })
                    components.set_flash_message(
                        "Task updated successfully! ✅"
                    )
                    st.rerun()

            if st.button(
                    "🗑️ Delete Selected Task",
                    type="primary",
                    key=f"delete_task_{selected['id']}"
            ):
                components.confirm_delete(
                    item_name=selected["title"],
                    delete_action=lambda: operations.delete_task(
                        config, selected["id"]
                    ),
                    success_message="Task deleted successfully! 🗑️"
                )
