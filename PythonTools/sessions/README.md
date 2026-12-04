# PythonTools Sessions

**Suite:** PythonTools  
**Author:** Leon McClatchey, Linktech Engineering LLC  
**License:** MIT  
**Requires:** Python 3.12+, PythonTools.net  
**Last Updated:** 2026-12-02

---

## Table of Contents

1. [Overview](#1-overview)
2. [Purpose](#2-purpose)
3. [Architecture](#3-architecture)
4. [Components](#4-components)
5. [Session Abstraction](#5-session-abstraction)
6. [Execution Workflows](#6-execution-workflows)
7. [Design Principles](#7-design-principles)
8. [Future Expansion](#8-future-expansion)
9. [Package Layout](#9-package-layout)
10. [Documentation](#10-documentation)

---

## 1. Overview

The `PythonTools.sessions` package provides execution and orchestration services for local and remote system operations. It establishes a common execution model that allows higher-level applications to perform administrative, automation, deployment, and scheduling tasks without needing to understand the underlying execution mechanism.

The package serves as the execution layer for many PythonTools modules and applications.

---

## 2. Purpose

The Sessions package exists to provide:

* Consistent command execution interfaces.
* Local and remote execution support.
* Systemd integration services.
* Common result and logging behavior.
* Separation between application logic and execution logic.
* Future extensibility for additional execution targets.

Applications interact with sessions and runners rather than managing subprocesses or SSH connections directly.

---

## 3. Architecture

The package follows a layered execution model.

```text
Application
     │
     ▼
 BaseSession
     │
 ┌─────────────┐
 │             │
 ▼             ▼
LocalSession SSHSession
     │             │
     └──── Execution Layer ────┘

SystemdRunner
     │
     ▼
Session Services
```

This architecture allows application code to remain independent from the transport, execution method, or operating environment.

---

## 4. Components

The Sessions package currently contains four primary components.

### BaseSession

Defines the common session contract used by all execution providers.

Primary responsibilities include:

* Defining the session execution interface.
* Providing a common abstraction for command execution.
* Supporting transport-independent application code.
* Establishing lifecycle requirements for session implementations.

Current contract:

* run_command()
* close()

All session implementations must provide these operations.

### LocalSession

Provides local command execution services.

Primary responsibilities include:

* Executing commands on the local system.
* Supporting optional elevated execution.
* Providing a standardized result object.
* Integrating with application logging.

### SSHSession

Provides remote command execution over SSH.

Primary responsibilities include:

* Establishing remote connections.
* Executing commands on remote hosts.
* Collecting command results.
* Providing a session interface compatible with LocalSession.

### SystemdRunner

Provides a dedicated interface for systemd operations.

Primary responsibilities include:

* Service management.
* Timer management.
* Unit interrogation.
* Status collection.
* Systemd-specific execution helpers.

---

## 5. Session Abstraction

A primary design goal of the package is execution abstraction.

Applications should not be concerned with whether a command executes:

* Locally.
* On a remote host.
* Through systemd.
* Through a future execution provider.

Instead, application code interacts with the BaseSession contract.

Concrete implementations such as LocalSession and SSHSession provide
the actual execution behavior while exposing a common interface to
higher-level applications.

### Benefits

* Reduced code duplication.
* Improved maintainability.
* Consistent logging behavior.
* Easier testing.
* Simplified future expansion.

---

## 6. Execution Workflows

Typical execution flow:

```text
Application Request
        │
        ▼
   Session Layer
        │
        ▼
 Command Execution
        │
        ▼
  Result Collection
        │
        ▼
 Standardized Response
```

The specific implementation details are delegated to the underlying session or runner component.

---

## 7. Design Principles

The Sessions package follows several important architectural principles.

### Common Session Contract

All execution providers must implement the BaseSession contract.

Applications should depend on BaseSession rather than concrete
session implementations whenever practical.

This allows applications to execute commands locally or remotely
without requiring execution-specific logic.

### Unified Interfaces

Execution components should expose predictable public APIs wherever practical.

### Separation of Concerns

Applications define *what* should be executed.

Sessions determine *how* execution occurs.

### Transport Independence

Application code should not care whether execution is local or remote.

### Deterministic Results

Execution results should be consistent and predictable regardless of execution method.

### Observability

Logging and diagnostics should be available throughout the execution lifecycle.

### Extensibility

New execution providers should be added without requiring significant changes to existing applications.

---

## 8. Future Expansion

The current architecture supports future execution providers including:

* ContainerSession
* WinRMSession
* APIExecutionSession
* SandboxSession

Additional components should follow the same abstraction and result patterns established by existing session implementations.

---

## 9. Package Layout

```text
sessions/
├── __init__.py
├── base_session.py
├── local_sessions.py
├── ssh_sessions.py
├── systemd_runner.py
└── sessions.docs/
    ├── BaseSession.md
    ├── LocalSession.md
    ├── SSHSession.md
    └── SystemdRunner.md
```

The package README provides architectural documentation, while detailed implementation guidance is maintained within the component-specific documentation.

---

## 10. Documentation

### 10.1 Navigation

* README.md
* base_session.py
* local_sessions.py
* ssh_sessions.py
* systemd_runner.py

### 10.2 Related Documents

* BaseSession.md
* [LocalSessions.md](docs/LocalSessions.md)
* [SSHSession.md](docs/SSHSession.md)
* [SystemdRunner.md](docs/SystemdRunner.md)
* [Root README.md](../../README.md)
* ../net/README.md
* ../gui/README.md
* [filesystems README.md](../filesystems/README.md)