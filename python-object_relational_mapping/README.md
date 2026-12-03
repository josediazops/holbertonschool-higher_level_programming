# Python - Object Relational Mapping

## Description
This project connects Python with MySQL using MySQLdb for SQL queries and SQLAlchemy as an Object Relational Mapper (ORM).

## Learning Objectives

- How to connect to a MySQL database from a Python script
- How to `SELECT` rows in a MySQL table from a Python script
- How to `INSERT` rows in a MySQL table from a Python script
- What ORM means
- How to map a Python Class to a MySQL table

## Requirements

- Allowed editors: `vi`, `vim`, `emacs`
- All files will be interpreted or compiled on Ubuntu 20.04 LTS using Python 3 (version 3.8.5)
- All files will be executed with MySQLdb version 2.0.x
- All files will be executed with SQLAlchemy version 1.4.x
- All files should end with a new line
- The first line of every file should be exactly `#!/usr/bin/python3`
- A `README.md` file at the project root is mandatory
- Code should use pycodestyle (version 2.7.*)
- All files must be executable
- The length of files will be tested using `wc`
- All modules must include documentation (for example: `python3 -c 'print(__import__("my_module").__doc__)'`)
- All classes must include documentation (for example: `python3 -c 'print(__import__("my_module").MyClass.__doc__)'`)
- All functions, both inside and outside classes, must include documentation (for example: `python3 -c 'print(__import__("my_module").my_function.__doc__)'`)
- Documentation must be a real sentence explaining the purpose of the module, class, or method; a single word is not sufficient
- The SQLAlchemy `execute` method is not allowed

## Files

| Files                  | Description |
| ---------------------- | ----------- |
| `0-select_states.py`   | Python script that retrieves and lists all states from a MySQL database. |
| `1-filter_states.py`   | Connects to a MySQL database and retrieves all states whose names begin with uppercase N, ordered by ascending state ID. |
| `2-my_filter_states.py` | Connects to a MySQL database and retrieves the state matching a name provided as a command-line argument, ordered by ascending state ID. |