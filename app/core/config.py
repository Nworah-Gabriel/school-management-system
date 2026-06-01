"""Application configuration.

Centralised settings, overridable via environment variables. Keeping this in
one place means the rest of the codebase never reads ``os.environ`` directly.
"""

import os


class Settings:
    PROJECT_NAME: str = "School Management System API"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = (
        "A simple backend for managing students. Supports creating, listing, "
        "updating and deleting student records. Each student has a full name, "
        "age, class and gender.\n\n"
        "This interactive Swagger UI is served from the home page (`/`)."
    )

    # SQLite database file. Lives at the project root by default; override with
    # the SCHOOL_DB_PATH environment variable (used by the test suite).
    DB_PATH: str = os.environ.get(
        "SCHOOL_DB_PATH",
        os.path.join(
            os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
            "school.db",
        ),
    )


settings = Settings()
