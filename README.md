# Hackathon Hub – Project Management System

Hackathon Hub is a Streamlit and MySQL-based application designed to organize and manage hackathon projects in one centralized workspace. It simplifies project management by bringing project details, team coordination, task tracking, and resource management together.

## Modules

1. **Dashboard** – View project, team, and task summaries.
2. **Projects** – Create, view, update, and delete projects.
3. **Teams** – Add and manage team members and assign them to projects.
4. **Tasks** – Create, assign, update, and track project tasks.
5. **Resources** – Store and manage project-related links, including repositories, datasets, documentation, and presentations. Resource links can be opened directly in the browser.

## Key Features

- Centralized hackathon project management.
- CRUD operations for projects, teams, tasks, and resources.
- Success and error notifications after database operations.
- Reusable deletion confirmation dialogs to prevent accidental deletions.
- Automatic page refresh after successful operations.
- Clickable resource links with direct browser access.
- Search and filtering for easier record management.
- Dashboard summaries for monitoring workspace activities.
- Automatic database and table initialization.
- MySQL connection and disconnection through the application sidebar.
- Welcome screen with application overview and usage instructions.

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

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Start MySQL

Make sure your MySQL server is running. The MySQL user must have permission to create databases and tables.

### 3. Run the Application

From the project root directory:

```bash
streamlit run app.py
```

### 4. Connect to MySQL

Enter your MySQL host, port, username, password, and database name in the sidebar, then click **Connect**.

The application automatically creates the database and required tables if they do not already exist.

The application automatically creates the database and required tables if they do not already exist. The Resources table uses `resource_type` as its column name.

## User Experience Enhancements

- **Success Notifications:** Displays confirmation messages after successful create, update, and delete operations.
- **Error Notifications:** Provides feedback when database operations fail.
- **Delete Confirmation:** Displays a confirmation dialog before deleting records to prevent accidental data loss.
- **Clickable Resources:** Allows users to open stored resource URLs directly in their default web browser.
- **Automatic Refresh:** Refreshes the displayed records after successful database operations.

## Notes

- MySQL credentials are entered through the Streamlit sidebar and are not stored in the project.
- The default database name is `hackathon_workspace`.
- Deleting a project also deletes its associated tasks and resources. Team members assigned to that project become unassigned.
- This is a learning and portfolio project and does not currently include user authentication or role-based access control.

## Application Navigation

The Python page modules are stored in `modules/` rather than Streamlit's reserved `pages/` folder. This prevents Streamlit from creating a second automatic navigation menu. The application uses a single navigation menu defined in `app.py`.

## Connection and Welcome Screen

- When the application opens before connecting to MySQL, it displays a welcome page describing the workspace modules and how to get started.
- After connecting, the sidebar displays a **Disconnect** button.
- Dashboard task totals are calculated from tasks associated with existing projects, matching the tasks displayed in the application.
