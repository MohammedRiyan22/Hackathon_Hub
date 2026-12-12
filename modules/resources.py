import streamlit as st
import operations
import components
import utils


RESOURCE_TYPES = [
    "GitHub Repository", "Documentation", "Dataset", "Research Paper",
    "Design", "Presentation", "Deployment", "Other"
]


def show_page():
    config = st.session_state.db_config
    st.header("Resources")
    components.show_flash_message()
    st.caption("Keep useful links and project materials in one place.")

    projects = operations.get_projects(config)
    resources = operations.get_resources(config)
    project_map = {f'{p["name"]} (ID: {p["id"]})': p["id"] for p in projects}

    view_tab, add_tab, manage_tab = st.tabs(["View Resources", "Add Resource", "Manage Resources"])

    with view_tab:
        if resources:

            search = st.text_input(
                "Search resources",
                key="resource_search"
            ).lower()

            filtered = [
                r for r in resources
                if search in r["name"].lower()
                   or search in r["resource_type"].lower()
                   or search in r["project_name"].lower()
            ]

            if filtered:

                for resource in filtered:
                    with st.container(border=True):
                        col1, col2 = st.columns([4, 1])

                        with col1:
                            st.subheader(resource["name"])

                            st.caption(
                                f'{resource["resource_type"]} | '
                                f'{resource["project_name"]}'
                            )

                            st.markdown(
                                f'🔗 [{resource["link"]}]({resource["link"]})'
                            )

                        with col2:
                            st.link_button(
                                "Open ↗",
                                resource["link"],
                                use_container_width=True
                            )

            else:
                st.info("No matching resources found.")

        else:
            st.info("No resources have been added yet.")

    with add_tab:
        if not projects:
            st.info("Create a project before adding resources.")
        else:
            with st.form("add_resource_form"):
                name = st.text_input("Resource Name")
                resource_type = st.selectbox("Resource Type", RESOURCE_TYPES)
                link = st.text_input("Resource URL")
                project = st.selectbox("Project", list(project_map))
                submitted = st.form_submit_button("Add Resource")

            if submitted:
                if not utils.validate_required(name) or not utils.validate_url(link) or not link.strip():
                    st.error("Enter a resource name and a valid URL beginning with http:// or https://.")
                else:
                    operations.add_resource(config, {
                        "name": name.strip(), "resource_type": resource_type,
                        "link": link.strip(), "project_id": project_map[project]
                    })
                    components.set_flash_message(
                        "Resource added successfully! 🎉"
                    )
                    st.rerun()

    with manage_tab:
        if not resources:
            st.info("There are no resources to manage.")
        else:
            choices = {f'{r["name"]} — {r["project_name"]} (ID: {r["id"]})': r for r in resources}
            selected = choices[st.selectbox("Select Resource", list(choices))]
            st.write(f'**Type:** {selected["resource_type"]}')
            st.write(f'**Project:** {selected["project_name"]}')
            st.write(f'**Link:** {selected["link"]}')
            if st.button(
                    "🗑️ Delete Selected Resource",
                    type="primary",
                    key=f"delete_resource_{selected['id']}"
            ):
                components.confirm_delete(
                    item_name=selected["name"],
                    delete_action=lambda: operations.delete_resource(
                        config, selected["id"]
                    ),
                    success_message="Resource deleted successfully! 🗑️"
                )