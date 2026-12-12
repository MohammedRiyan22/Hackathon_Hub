import streamlit as st
import operations
import components
import utils
from datetime import date


STATUSES = ["Planning", "In Progress", "Active", "On Hold", "Completed"]
PRIORITIES = ["Low", "Medium", "High", "Critical"]


def show_page():
    config = st.session_state.db_config
    st.header("Projects")
    components.show_flash_message()
    categories = operations.get_categories(config)
    projects = operations.get_projects(config)
    category_map = {item["name"]: item["id"] for item in categories}
    category_names = list(category_map)

    view_tab, create_tab, manage_tab = st.tabs(["View Projects", "Create Project", "Manage Projects"])

    with view_tab:
        if projects:
            search = st.text_input("Search projects", key="project_search").lower()
            filtered = [p for p in projects if search in p["name"].lower()]
            components.display_table(filtered, ["id", "name", "category_name", "status", "priority", "deadline"])
        else:
            st.info("No projects available. Create your first project.")

    with create_tab:
        with st.form("create_project_form"):
            name = st.text_input("Project Name")
            problem = st.text_area("Problem Statement")
            category = st.selectbox("Category", category_names)
            technologies = st.text_input("Technology Stack", placeholder="Python, Streamlit, MySQL")
            github = st.text_input("GitHub Link")
            col1, col2 = st.columns(2)
            start_date = col1.date_input("Start Date", value=date.today())
            deadline = col2.date_input("Deadline", value=date.today())
            status = st.selectbox("Status", STATUSES)
            priority = st.selectbox("Priority", PRIORITIES, index=1)
            submitted = st.form_submit_button("Create Project")

        if submitted:
            if not utils.validate_required(name) or not utils.validate_required(problem):
                st.error("Project name and problem statement are required.")
            elif not utils.validate_url(github):
                st.error("Enter a valid GitHub URL beginning with http:// or https://.")
            elif not utils.validate_dates(start_date, deadline):
                st.error("Deadline cannot be earlier than the start date.")
            else:
                operations.create_project(config, {
                    "name": name.strip(), "problem_statement": problem.strip(),
                    "category_id": category_map[category], "technology_stack": technologies.strip(),
                    "github_link": github.strip(), "start_date": start_date, "deadline": deadline,
                    "status": status, "priority": priority
                })
                components.set_flash_message(
                    "Project created successfully! 🎉"
                )
                st.rerun()

    with manage_tab:
        if not projects:
            st.info("There are no projects to manage.")
        else:
            choices = {f'{p["name"]} (ID: {p["id"]})': p for p in projects}
            selected_label = st.selectbox("Select Project", list(choices))
            selected = choices[selected_label]
            selected_category = selected.get("category_name")
            default_category = category_names.index(selected_category) if selected_category in category_names else 0

            with st.form("update_project_form"):
                name = st.text_input("Project Name", value=selected["name"])
                problem = st.text_area("Problem Statement", value=selected["problem_statement"] or "")
                category = st.selectbox("Category", category_names, index=default_category)
                technologies = st.text_input("Technology Stack", value=selected["technology_stack"] or "")
                github = st.text_input("GitHub Link", value=selected["github_link"] or "")
                col1, col2 = st.columns(2)
                start_date = col1.date_input("Start Date", value=selected["start_date"] or date.today())
                deadline = col2.date_input("Deadline", value=selected["deadline"] or date.today())
                status = st.selectbox("Status", STATUSES, index=STATUSES.index(selected["status"]) if selected["status"] in STATUSES else 0)
                priority = st.selectbox("Priority", PRIORITIES, index=PRIORITIES.index(selected["priority"]) if selected["priority"] in PRIORITIES else 1)
                update = st.form_submit_button("Update Project")

            if update:
                if not utils.validate_required(name) or not utils.validate_required(problem):
                    st.error("Project name and problem statement are required.")
                elif not utils.validate_url(github):
                    st.error("Enter a valid URL.")
                elif not utils.validate_dates(start_date, deadline):
                    st.error("Deadline cannot be earlier than the start date.")
                else:
                    operations.update_project(config, selected["id"], {
                        "name": name.strip(), "problem_statement": problem.strip(),
                        "category_id": category_map[category], "technology_stack": technologies.strip(),
                        "github_link": github.strip(), "start_date": start_date, "deadline": deadline,
                        "status": status, "priority": priority
                    })
                    components.set_flash_message(
                        "Project updated successfully! ✅"
                    )
                    st.rerun()

            if st.button(
                    "🗑️ Delete Selected Project",
                    type="primary",
                    key=f"delete_project_{selected['id']}"
            ):
                components.confirm_delete(
                    item_name=selected["name"],
                    delete_action=lambda: operations.delete_project(
                        config, selected["id"]
                    ),
                    success_message="Project deleted successfully! 🗑️"
                )
