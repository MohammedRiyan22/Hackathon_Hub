import streamlit as st
import database
from modules import dashboard, projects, teams, tasks, resources

st.set_page_config(
    page_title="Hackathon Hub",
    page_icon="🚀",
    layout="wide"
)

if "db_connected" not in st.session_state:
    st.session_state.db_connected = False
if "db_config" not in st.session_state:
    st.session_state.db_config = None

with st.sidebar.expander("Database Configuration", expanded=not st.session_state.db_connected):
    host = st.text_input("Host", value="localhost")
    port = st.number_input("Port", min_value=1, max_value=65535, value=3306)
    user = st.text_input("Username", value="root")
    password = st.text_input("Password", type="password")
    db_name = st.text_input("Database Name", value="hackathon_workspace")

    if st.button("Connect", use_container_width=True):
        config = {
            "host": host.strip(),
            "port": int(port),
            "user": user.strip(),
            "password": password,
            "database": db_name.strip()
        }
        try:
            database.initialize_database(config)
            st.session_state.db_config = config
            st.session_state.db_connected = True
            st.rerun()
        except Exception as exc:
            st.session_state.db_config = None
            st.session_state.db_connected = False
            st.sidebar.error(f"Connection failed: {exc}")

st.sidebar.markdown("---")
if st.session_state.db_connected:
    st.sidebar.success("Successfully connected")
else:
    st.sidebar.error("Not connected")

if st.session_state.db_connected:
    st.sidebar.button(
        "Disconnect",
        use_container_width=True,
        on_click=lambda: (
            st.session_state.update(
                db_connected=False,
                db_config=None
            )
        )
    )

if not st.session_state.db_connected:
    st.title("🚀 Welcome to Hackathon Hub")
    st.subheader("Your team's workspace for building better hackathon projects.")
    st.write(
        "Plan projects, organize your team, track tasks, and keep important "
        "project resources together in one place."
    )

    st.markdown("---")
    st.subheader("What you can do with Hackathon Hub")

    feature_columns = st.columns(2)
    features = [
        ("📊 Projects at a glance", "Track project details, categories, priorities, and deadlines."),
        ("👥 Team management", "Keep team member information and project assignments organized."),
        ("✅ Task tracking", "Create tasks, assign responsibilities, and follow progress."),
        ("🔗 Shared resources", "Save repositories, datasets, documentation, and useful links.")
    ]

    for column, (title, description) in zip(
        [feature_columns[0], feature_columns[1], feature_columns[0], feature_columns[1]],
        features
    ):
        with column:
            st.markdown(f"### {title}")
            st.write(description)

    st.markdown("---")
    st.subheader("Get started")
    st.write(
        "Open **Database Configuration** in the sidebar, enter your MySQL "
        "connection details, and select **Connect**. Your workspace will "
        "open once the database connection is successful."
    )
    st.info("Your MySQL credentials are used to connect to your database and are not saved in a project configuration file.")
    st.stop()

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Projects", "Teams", "Tasks", "Resources"]
)

if page == "Dashboard":
    dashboard.show_page()
elif page == "Projects":
    projects.show_page()
elif page == "Teams":
    teams.show_page()
elif page == "Tasks":
    tasks.show_page()
elif page == "Resources":
    resources.show_page()
