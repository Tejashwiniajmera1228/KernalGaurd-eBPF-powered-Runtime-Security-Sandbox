
# KernelGuard - Development Environment Setup

## 1. Project Overview

KernelGuard is an eBPF-powered Runtime Security Sandbox.
Python is used for backend development, system monitoring,
security analysis and dashboard integration.

## 2. Technology Stack

- Python: Backend development
- FastAPI: Backend API framework
- Uvicorn: API server
- eBPF: Linux runtime monitoring
- BCC: eBPF tooling (planned)
- SQLite: Local database (planned)
- Streamlit: Dashboard
- Pytest: Automated testing
- Git and GitHub: Version control

## 3. Development Environment

- Operating System: Windows with Ubuntu on WSL2
- Python: 3.14.4
- Git: 2.53.0
- Build tools: GCC and G++

## 4. Python Environment Setup

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## 5. Development Workflow

1. Develop features in separate modules.
2. Test code before committing.
3. Document important changes.
4. Use Git for version control.
5. Push completed changes to GitHub.

## 6. Linux Requirement

The eBPF monitoring component requires a
compatible Linux kernel and appropriate permissions.

Kernel compatibility and eBPF tooling will be
verified before implementing the monitoring layer.
