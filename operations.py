import database


def _fetch_all(config, query, params=()):
    connection = database.get_connection(config)
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(query, params)
        return cursor.fetchall()
    finally:
        cursor.close()
        connection.close()


def _fetch_one(config, query, params=()):
    connection = database.get_connection(config)
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute(query, params)
        return cursor.fetchone()
    finally:
        cursor.close()
        connection.close()


def _execute(config, query, params=()):
    connection = database.get_connection(config)
    cursor = connection.cursor()
    try:
        cursor.execute(query, params)
        connection.commit()
        return cursor.lastrowid
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()
        connection.close()


# Categories
def get_categories(config):
    return _fetch_all(config, "SELECT id, name FROM categories ORDER BY name")


# Projects
def create_project(config, data):
    return _execute(config, """
        INSERT INTO projects
        (name, problem_statement, category_id, technology_stack, github_link,
         start_date, deadline, status, priority)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        data["name"], data["problem_statement"], data["category_id"],
        data["technology_stack"], data["github_link"], data["start_date"],
        data["deadline"], data["status"], data["priority"]
    ))


def get_projects(config):
    return _fetch_all(config, """
        SELECT p.*, c.name AS category_name
        FROM projects p
        LEFT JOIN categories c ON p.category_id = c.id
        ORDER BY p.created_at DESC
    """)


def update_project(config, project_id, data):
    _execute(config, """
        UPDATE projects
        SET name=%s, problem_statement=%s, category_id=%s,
            technology_stack=%s, github_link=%s, start_date=%s,
            deadline=%s, status=%s, priority=%s
        WHERE id=%s
    """, (
        data["name"], data["problem_statement"], data["category_id"],
        data["technology_stack"], data["github_link"], data["start_date"],
        data["deadline"], data["status"], data["priority"], project_id
    ))


def delete_project(config, project_id):
    _execute(config, "DELETE FROM projects WHERE id=%s", (project_id,))


# Team members
def add_team_member(config, data):
    return _execute(config, """
        INSERT INTO team_members (name, email, phone, role, skills, project_id)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (
        data["name"], data["email"], data["phone"], data["role"],
        data["skills"], data["project_id"]
    ))


def get_team_members(config):
    return _fetch_all(config, """
        SELECT tm.*, p.name AS project_name
        FROM team_members tm
        LEFT JOIN projects p ON tm.project_id = p.id
        ORDER BY tm.name
    """)


def update_team_member(config, member_id, data):
    _execute(config, """
        UPDATE team_members
        SET name=%s, email=%s, phone=%s, role=%s, skills=%s, project_id=%s
        WHERE id=%s
    """, (
        data["name"], data["email"], data["phone"], data["role"],
        data["skills"], data["project_id"], member_id
    ))


def delete_team_member(config, member_id):
    _execute(config, "DELETE FROM team_members WHERE id=%s", (member_id,))


# Tasks
def create_task(config, data):
    return _execute(config, """
        INSERT INTO tasks
        (title, description, assigned_to, project_id, status, priority, deadline)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (
        data["title"], data["description"], data["assigned_to"],
        data["project_id"], data["status"], data["priority"], data["deadline"]
    ))


def get_tasks(config):
    return _fetch_all(config, """
        SELECT t.*, p.name AS project_name, tm.name AS assignee_name
        FROM tasks t
        JOIN projects p ON t.project_id = p.id
        LEFT JOIN team_members tm ON t.assigned_to = tm.id
        ORDER BY t.created_at DESC
    """)


def update_task(config, task_id, data):
    _execute(config, """
        UPDATE tasks
        SET title=%s, description=%s, assigned_to=%s, project_id=%s,
            status=%s, priority=%s, deadline=%s
        WHERE id=%s
    """, (
        data["title"], data["description"], data["assigned_to"],
        data["project_id"], data["status"], data["priority"],
        data["deadline"], task_id
    ))


def delete_task(config, task_id):
    _execute(config, "DELETE FROM tasks WHERE id=%s", (task_id,))


# Resources
def add_resource(config, data):
    return _execute(config, """
        INSERT INTO resources (name, resource_type, link, project_id)
        VALUES (%s, %s, %s, %s)
    """, (data["name"], data["resource_type"], data["link"], data["project_id"]))


def get_resources(config):
    return _fetch_all(config, """
        SELECT r.*, p.name AS project_name
        FROM resources r
        JOIN projects p ON r.project_id = p.id
        ORDER BY r.created_at DESC
    """)


def delete_resource(config, resource_id):
    _execute(config, "DELETE FROM resources WHERE id=%s", (resource_id,))


# Dashboard
def get_dashboard_statistics(config):
    row = _fetch_one(config, """
        SELECT
            (SELECT COUNT(*) FROM projects) AS total_projects,
            (SELECT COUNT(*) FROM projects WHERE status IN ('In Progress', 'Active')) AS active_projects,
            (SELECT COUNT(*) FROM team_members) AS total_members,
            (SELECT COUNT(*) FROM tasks t
             INNER JOIN projects p ON t.project_id = p.id) AS total_tasks,
            (SELECT COUNT(*) FROM tasks t
             INNER JOIN projects p ON t.project_id = p.id
             WHERE t.status='Completed') AS completed_tasks,
            (SELECT COUNT(*) FROM tasks t
             INNER JOIN projects p ON t.project_id = p.id
             WHERE t.status='Pending') AS pending_tasks
    """)
    return row or {}
