# Student Data Management System

A Python lab that stores, filters, and processes student records using core data structures.

## Features
- Lists, tuples, dicts, sets: records are dicts, summaries are (name, major) tuples, courses are sets.
- List comprehensions: filter by major, GPA, or course.
- Dict and set comprehensions: GPA by name, students per major, unique majors, all courses.
- Set operations: common courses (&) and differing courses (^).
- Generator expressions: lazy GPA iteration, average GPA, honor-roll streaming.

## Setup
    python --version
    pipenv install
    pipenv shell

## Usage
    python student_manager.py
    pytest -x

## Structure
- student_manager.py: main module
- test_student_manager.py: tests
