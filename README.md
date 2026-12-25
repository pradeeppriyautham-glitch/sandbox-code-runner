# Sandboxed Code Runner API

*Name:* Pradeep U  
*Registration Number:* 24BCE2642  

## Overview
A Flask REST API that safely executes user-submitted Python code against test cases. It uses AST-based inspection to block dangerous imports and builtins, runs code in isolated subprocesses with strict timeouts, and stores submission history in SQLite.

## Features
- AST allowlist validator (math, collections, itertools, etc. allowed; os, subprocess, eval, exec blocked)
- Subprocess isolation using Python -I isolated mode
- Time limit enforcement (TLE detection)
- Test case evaluation with verdicts: Accepted, Wrong Answer, Runtime Error, Time Limit Exceeded, Forbidden
- SQLite submission history (/submissions)

## Tech Stack
Python, Flask, AST, subprocess, SQLite, Pytest, Docker

## Setup & Run
```bash
pip install -r requirements.txt
python -m flask --app app.app run