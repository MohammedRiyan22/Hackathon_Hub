import streamlit as st
import operations
import components
import utils


def show_page():
    config = st.session_state.db_config
    st.header("Teams")
    components.show_flash_message()
    members = operations.get_team_members(config)
    projects = operations.get_projects(config)
    project_map = {f'{p["name"]} (ID: {p["id"]})': p["id"] for p in projects}
    project_labels = ["Unassigned"] + list(project_map)

    view_tab, add_tab, manage_tab = st.tabs(["View Members", "Add Member", "Manage Members"])

    with view_tab:
        if members:
            search = st.text_input("Search team members", key="member_search").lower()
            filtered = [m for m in members if search in m["name"].lower() or search in m["email"].lower()]
            components.display_table(filtered, ["id", "name", "email", "role", "skills", "project_name"])
        else:
            st.info("No team members added yet.")

    with add_tab:
        with st.form("add_member_form"):
            name = st.text_input("Full Name")
            email = st.text_input("Email")
            phone = st.text_input("Phone")
            role = st.text_input("Role")
            skills = st.text_area("Skills")
            project = st.selectbox("Project", project_labels)
            submitted = st.form_submit_button("Add Team Member")

        if submitted:
            if not utils.validate_required(name) or not utils.validate_email(email):
                st.error("Enter a name and a valid email address.")
            elif not utils.validate_phone(phone):
                st.error("Phone must contain 10 to 15 digits, optionally beginning with +.")
            else:
                operations.add_team_member(config, {
                    "name": name.strip(), "email": email.strip(), "phone": phone.strip(),
                    "role": role.strip(), "skills": skills.strip(),
                    "project_id": project_map.get(project)
                })
                components.set_flash_message(
                    "Team member added successfully! 🎉"
                )
                st.rerun()

    with manage_tab:
        if not members:
            st.info("There are no team members to manage.")
        else:
            choices = {f'{m["name"]} — {m["email"]} (ID: {m["id"]})': m for m in members}
            selected = choices[st.selectbox("Select Team Member", list(choices))]
            current_project = next(
                (label for label, project_id in project_map.items() if project_id == selected["project_id"]),
                "Unassigned"
            )
            with st.form("update_member_form"):
                name = st.text_input("Full Name", value=selected["name"])
                email = st.text_input("Email", value=selected["email"])
                phone = st.text_input("Phone", value=selected["phone"] or "")
                role = st.text_input("Role", value=selected["role"] or "")
                skills = st.text_area("Skills", value=selected["skills"] or "")
                project = st.selectbox("Project", project_labels, index=project_labels.index(current_project))
                update = st.form_submit_button("Update Member")

            if update:
                if not utils.validate_required(name) or not utils.validate_email(email):
                    st.error("Enter a name and a valid email address.")
                elif not utils.validate_phone(phone):
                    st.error("Enter a valid phone number.")
                else:
                    operations.update_team_member(config, selected["id"], {
                        "name": name.strip(), "email": email.strip(), "phone": phone.strip(),
                        "role": role.strip(), "skills": skills.strip(),
                        "project_id": project_map.get(project)
                    })
                    components.set_flash_message(
                        "Team member updated successfully! ✅"
                    )
                    st.rerun()

            if st.button(
                    "🗑️ Delete Selected Member",
                    type="primary",
                    key=f"delete_member_{selected['id']}"
            ):
                components.confirm_delete(
                    item_name=selected["name"],
                    delete_action=lambda: operations.delete_team_member(
                        config, selected["id"]
                    ),
                    success_message="Team member deleted successfully! 🗑️"
                )
