# LocalSession

**Suite:** PythonTools  
**Author:** Leon McClatchey, Linktech Engineering LLC  
**License:** MIT  
**Requires:** PythonTools.net.tools  
**Last Updated:** 2026-12-02

---

## Table of Contents

1. [Overview](#1-overview)
2. [Purpose](#2-purpose)
3. [Architecture](#3-architecture)
4. [Construction](#4-construction)
5. [Command Execution](#5-command-execution)
6. [Result Object](#6-result-object)
7. [Logging Integration](#7-logging-integration)
8. [Lifecycle Management](#8-lifecycle-management)
9. [Design Considerations](#9-design-considerations)
10. [Documentation](#10-documentation)

---

## 1. Overview

`LocalSession` provides a reusable interface for executing commands on the local system.

The class serves as the standard execution mechanism for local administrative tasks throughout PythonTools. It abstracts direct command execution behind a consistent API and provides compatibility with other session-based execution models such as `SSHSession`.

Applications are encouraged to interact with `LocalSession` instead of invoking shell commands directly.

---

## 2. Purpose

The primary goals of `LocalSession` are:

* Standardize local command execution.
* Provide consistent result handling.
* Support optional elevated privileges.
* Integrate application logging.
* Maintain interface compatibility with other session implementations.
* Reduce direct dependency on subprocess management.

By centralizing command execution, application logic remains focused on business requirements rather than execution details.

---

## 3. Architecture

`LocalSession` serves as a wrapper around lower-level execution helpers provided by the PythonTools networking subsystem.

### Execution Flow

```text
Application
      │
      ▼
 LocalSession
      │
      ▼
 local_command()
      │
      ▼
 Command Execution
      │
      ▼
 Standardized Result
```

When elevated privileges are requested:

```text
Application
      │
      ▼
 LocalSession
      │
      ▼
 sudo_run()
      │
      ▼
 Command Execution
      │
      ▼
 Standardized Result
```

This architecture provides a consistent interface regardless of privilege level.

---

## 4. Construction

### Basic Creation

```python
from PythonTools.sessions import LocalSession

session = LocalSession()
```

### Logger Integration

```python
session = LocalSession(
    logger=logger,
)
```

### Sudo Support

```python
session = LocalSession(
    logger=logger,
    sudo_password=password,
)
```

### Parameters

| Parameter | Description |
|------------|-------------|
| logger | Optional logger instance |
| sudo_password | Optional password used when running privileged commands |

---

## 5. Command Execution

Commands are executed through the `run()` method.

### Basic Usage

```python
result = session.run(
    "hostname"
)
```

### Sudo Execution

```python
result = session.run(
    "systemctl restart nginx",
    use_sudo=True,
)
```

### Command Input

Commands that require standard input may provide an input string.

```python
result = session.run(
    command="some-command",
    input_text="input data",
)
```

### Method Signature

```python
run(
    command: str,
    use_sudo: bool = False,
    input_text: str | None = None,
)
```

---

## 6. Result Object

The session returns a standardized result object to simplify application development.

Available attributes include:

| Attribute | Description |
|------------|-------------|
| stdout | Standard output |
| stderr | Standard error |
| returncode | Command exit code |
| code | Alias for returncode |
| msg | Alias for stdout |
| as_tuple | Legacy tuple format |

### Example

```python
result = session.run(
    "hostname"
)

if result.returncode == 0:
    print(result.stdout)
else:
    print(result.stderr)
```

### Legacy Compatibility

For older codebases, tuple access remains available:

```python
stdout, code, stderr = result.as_tuple
```

---

## 7. Logging Integration

`LocalSession` supports optional logging at all execution stages.

When a logger is supplied, the session records:

* Command execution requests.
* Execution mode.
* Exit status.
* Standard output.
* Standard error.
* Session lifecycle events.

### Example Log Flow

```text
[LocalSession] Executing (local): hostname
[LocalSession] Result code=0
```

For sudo operations:

```text
[LocalSession] Executing (sudo): systemctl restart nginx
[LocalSession] Result code=0
```

This behavior improves troubleshooting and operational visibility.

---

## 8. Lifecycle Management

Unlike remote sessions, `LocalSession` does not maintain a persistent connection.

The class remains stateless between command executions.

### Close Operation

```python
session.close()
```

The `close()` method currently performs no resource cleanup and exists primarily for interface compatibility with other session implementations.

This allows application code to treat all session types consistently.

### Compatibility Pattern

```python
session.close()
```

may safely be called regardless of whether the underlying session is local or remote.

---

## 9. Design Considerations

Several architectural decisions influenced the implementation of `LocalSession`.

### Unified Interface

The class exposes execution behavior through a single public method.

### Session Compatibility

The public API is intentionally aligned with other session implementations.

### Logging First

Execution visibility is treated as a first-class feature.

### Standardized Results

Applications receive a predictable result structure regardless of command type.

### Dependency Isolation

Applications should not depend directly on subprocess execution mechanisms.

### Future Expansion

The session abstraction enables future enhancements without requiring changes to application logic.

Potential additions include:

* Execution timing metrics.
* Command history collection.
* Execution auditing.
* Policy enforcement.
* Enhanced privilege management.

---

## 10. Documentation

### 10.1 Navigation

* README.md
* local_sessions.py

### 10.2 Related Documents

* [README.md](../README.md)
* [SSHSession.md](SSHSession.md)
* [SystemdRunner.md](SystemdRunner.md)
* [README.md](../README.md)
* [Root README](../../README.md)
* ../net/README.md
* ../net/tools/README.md