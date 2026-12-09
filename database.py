import re
import mysql.connector


def get_connection(config):
    """Create and return a MySQL connection."""
    return mysql.connector.connect(**config)


def initialize_database(config):
    """Create the database and required tables if they do not exist."""
    db_name = config["database"].strip()

    # Database identifiers cannot be passed as SQL parameters.
    if not re.fullmatch(r"[A-Za-z0-9_]+", db_name):
        raise ValueError("Database name may contain only letters, numbers, and underscores.")

    server_config = {
        "host": config["host"],
        "port": config["port"],
        "user": config["user"],
        "password": config["password"]
    }

    connection = mysql.connector.connect(**server_config)
    cursor = connection.cursor()
    try:
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}`")
    finally:
        cursor.close()
        connection.close()

    connection = get_connection(config)
    cursor = connection.cursor()
    try:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS categories (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL UNIQUE
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS projects (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(200) NOT NULL,
                problem_statement TEXT NOT NULL,
                category_id INT NULL,
                technology_stack TEXT,
                github_link VARCHAR(500),
                start_date DATE,
                deadline DATE,
                status VARCHAR(50) NOT NULL DEFAULT 'Planning',
                priority VARCHAR(30) NOT NULL DEFAULT 'Medium',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (category_id) REFERENCES categories(id)
                    ON DELETE SET NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS team_members (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(150) NOT NULL,
                email VARCHAR(200) NOT NULL UNIQUE,
                phone VARCHAR(30),
                role VARCHAR(100),
                skills TEXT,
                project_id INT NULL,
                FOREIGN KEY (project_id) REFERENCES projects(id)
                    ON DELETE SET NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INT AUTO_INCREMENT PRIMARY KEY,
                title VARCHAR(200) NOT NULL,
                description TEXT,
                assigned_to INT NULL,
                project_id INT NOT NULL,
                status VARCHAR(50) NOT NULL DEFAULT 'Pending',
                priority VARCHAR(30) NOT NULL DEFAULT 'Medium',
                deadline DATE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (assigned_to) REFERENCES team_members(id)
                    ON DELETE SET NULL,
                FOREIGN KEY (project_id) REFERENCES projects(id)
                    ON DELETE CASCADE
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS resources (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(200) NOT NULL,
                resource_type VARCHAR(80) NOT NULL,
                link VARCHAR(1000) NOT NULL,
                project_id INT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (project_id) REFERENCES projects(id)
                    ON DELETE CASCADE
            )
        """)


        # Backward compatibility: earlier versions used the column name "type".
        cursor.execute("SHOW COLUMNS FROM resources")
        resource_columns = {row[0] for row in cursor.fetchall()}
        if "type" in resource_columns and "resource_type" not in resource_columns:
            cursor.execute(
                "ALTER TABLE resources CHANGE COLUMN `type` `resource_type` VARCHAR(80) NOT NULL"
            )

        default_categories = [
            ("Artificial Intelligence",),
            ("Machine Learning",),
            ("Web Development",),
            ("Mobile Application",),
            ("Data Science",),
            ("IoT",),
            ("Cybersecurity",),
            ("Other",)
        ]
        cursor.executemany(
            "INSERT IGNORE INTO categories (name) VALUES (%s)",
            default_categories
        )
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()
        connection.close()
