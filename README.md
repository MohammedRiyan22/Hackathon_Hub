# Hackathon Hub – Project Management System

Hackathon Hub is a simple Streamlit and MySQL application for organizing hackathon work in one place.

## Modules

1. **Dashboard** – View project, team, and task summaries.
2. **Projects** – Create, view, update, and delete projects.
3. **Teams** – Add and manage team members and assign them to projects.
4. **Tasks** – Create, assign, update, and track project tasks.
5. **Resources** – Store project-related links such as repositories, datasets, documentation, and presentations.

Analytics has intentionally been excluded to keep the application focused on its core workflow.

## Technology Stack

- Python
- Streamlit
- MySQL
- mysql-connector-python
- Pandas

## Project Structure

```text
Hackathon_Hub/
├── app.py
├── database.py
├── operations.py
├── components.py
├── utils.py
├── modules/
│   ├── __init__.py
│   ├── dashboard.py
│   ├── projects.py
│   ├── teams.py
│   ├── tasks.py
│   └── resources.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Setup

### 1. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 2. Start MySQL

Make sure your MySQL server is running. The MySQL user must have permission to create a database and tables.

### 3. Run the application

From the project root directory:

```bash
streamlit run app.py
```

### 4. Connect to MySQL

Enter your MySQL host, port, username, password, and database name in the sidebar, then click **Connect**. The application creates the database and required tables automatically if they do not already exist. It also updates the older Resources table column name (`type`) to `resource_type` when needed.

## Notes

- MySQL credentials are entered through the Streamlit sidebar; they are not stored in this project.
- The default database name is `hackathon_workspace`.
- Deleting a project also deletes its tasks and resources. Team members assigned to that project become unassigned.
- This is a learning/portfolio project and does not currently include user authentication or role-based access control.


The Python page modules are stored in `modules/` rather than Streamlit's reserved `pages/` folder. This prevents Streamlit from creating a second, automatic navigation menu; the app uses the single navigation menu defined in `app.py`.

## Connection and welcome screen

- When the app opens before connecting to MySQL, it displays a short welcome page describing the workspace modules and how to get started.
- After connecting, the sidebar displays a **Disconnect** button.
- Dashboard task totals are calculated from tasks associated with existing projects, matching the tasks shown in the application.
