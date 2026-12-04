# Python — Object-Relational Mapping

## Description

This project explores database access in Python using MySQLdb for direct SQL queries and SQLAlchemy as an Object-Relational Mapper (ORM). It introduces fundamental techniques for querying and modifying data, as well as mapping Python classes to database tables.

## Learning Objectives

- Connect a Python script to a MySQL database.
- Retrieve rows from a MySQL table using `SELECT`.
- Insert rows into a MySQL table using `INSERT`.
- Explain the purpose of an Object-Relational Mapper (ORM).
- Map a Python class to a MySQL table.

## Requirements

- Use one of the following editors: `vi`, `vim`, or `emacs`.
- Run all files on Ubuntu 20.04 LTS with Python 3.8.5.
- Use MySQLdb 2.0.x and SQLAlchemy 1.4.x.
- End each Python file with a newline.
- Begin every Python file with the exact shebang `#!/usr/bin/python3`.
- Include a `README.md` file at the project root.
- Follow pycodestyle 2.7.
- Make all files executable.
- Note that file lengths are checked using `wc`.
- Provide documentation for every module, class, and function. For example:
  - Module: `python3 -c 'print(__import__("my_module").__doc__)'`
  - Class: `python3 -c 'print(__import__("my_module").MyClass.__doc__)'`
  - Function: `python3 -c 'print(__import__("my_module").my_function.__doc__)'`
- Write documentation as a complete sentence that explains the purpose of the module, class, or function.
- Do not use SQLAlchemy's `execute` method.

## Files

| File | Description |
| --- | --- |
| `0-select_states.py` | Retrieves and lists all states from a MySQL database. |
| `1-filter_states.py` | Lists states whose names begin with uppercase `N`, ordered by ascending state ID. |
| `2-my_filter_states.py` | Retrieves a state by name from the database. |
| `3-my_safe_filter_states.py` | Retrieves a state by name using parameterized SQL. |
| `4-cities_by_state.py` | 
