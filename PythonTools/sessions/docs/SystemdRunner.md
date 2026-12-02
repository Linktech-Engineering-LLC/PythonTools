# SystemdRunner

**Suite:** PythonTools  
**Author:** Leon McClatchey, Linktech Engineering LLC  
**License:** MIT  
**Requires:** systemd, LocalSession or SSHSession, Python 3.12+  
**Last Updated:** 2026-12-02

---

## Table of Contents

1. [Overview](#1-overview)
2. [Purpose](#2-purpose)
3. [Architecture](#3-architecture)
4. [Transient Unit Execution](#4-transient-unit-execution)
5. [Status Monitoring](#5-status-monitoring)
6. [Log Collection](#6-log-collection)
7. [Session Integration](#7-session-integration)
8. [Logging and Diagnostics](#8-logging-and-diagnostics)
9. [Design Considerations](#9-design-considerations)
10. [Documentation](#10-documentation)

---

## 1. Overview

`SystemdRunner` provides a high-level interface for executing commands through `systemd-run`. The class creates transient systemd units, monitors execution progress, retrieves journald output, and returns standardized execution results.

Unlike LocalSession and SSHSession, which directly execute commands, SystemdRunner delegates execution to systemd itself and monitors the resulting unit lifecycle.

The implementation operates using an existing session object, allowing identical workflows to be used for both local and remote systems.

---

## 2. Purpose

The purpose of SystemdRunner is to simplify long-running or managed command execution through systemd.

Key objectives include:

* Creating transient systemd services.
* Executing commands independently of the initiating process.
* Monitoring execution status.
* Collecting journald output.
* Providing a unified execution model for local and remote hosts.
* Integrating with existing PythonTools session infrastructure.

Applications should use SystemdRunner when command execution benefits from systemd supervision and lifecycle management.

---

## 3. Architecture

SystemdRunner acts as a layer above the session abstraction.

```text
Application
      │
      ▼
 SystemdRunner
      │
      ▼
Session Interface
      │
 ┌────┴────┐
 │         │
 ▼         ▼
Local   Remote
      │
      ▼
 systemd-run
      │
      ▼
Transient Unit
```

The runner does not execute commands directly.

All command execution is delegated through an existing session object, which may represent either a local or remote execution target.

---

## 4. Transient Unit Execution

SystemdRunner executes commands by creating transient systemd units through `systemd-run`.

The workflow consists of:

```text
Submit Command
       │
       ▼
 Create Unit
       │
       ▼
 Execute Payload
       │
       ▼
 Collect Results
```

Commands are executed within systemd-managed units rather than as child processes of the calling application.

This approach provides:

* Independent execution.
* Service-level accounting.
* Journal integration.
* Systemd lifecycle management.
* Reliable status reporting.

Transient units are automatically collected after completion.

---

## 5. Status Monitoring

SystemdRunner provides status monitoring through systemd unit inspection.

Execution state is obtained directly from systemd using unit metadata.

The runner evaluates information such as:

* Active state.
* Execution result.
* Exit status.
* Completion status.

This information is used to determine whether execution completed successfully.

Status monitoring allows applications to track long-running operations without directly managing process lifecycles.

---

## 6. Log Collection

Execution output is retrieved from the system journal.

After a unit completes, the runner can collect journald records associated with the transient unit.

Benefits include:

* Persistent execution logs.
* Centralized systemd diagnostics.
* Unified output collection.
* Improved troubleshooting.

The runner exposes log retrieval as part of the execution workflow, allowing applications to access execution details after completion.

---

## 7. Session Integration

SystemdRunner is independent of the execution transport.

The runner only requires a session object that provides a compatible command execution interface.

Supported session types include:

* LocalSession
* SSHSession

This design allows identical workflows regardless of whether the target system is local or remote.

Applications interact with a consistent API while the session implementation determines how commands are delivered.

---

## 8. Logging and Diagnostics

SystemdRunner supports optional logging through an injected logger.

When logging is enabled, the runner records:

* Unit creation requests.
* Execution commands.
* Status polling activity.
* Log retrieval operations.
* Execution completion events.
* Timeout conditions.
* Error conditions.

This information assists with troubleshooting and operational visibility.

The logging model follows the conventions established throughout the PythonTools ecosystem.

---

## 9. Design Considerations

Several architectural principles guided the development of SystemdRunner.

### Session Independence

The runner relies on session abstractions rather than transport-specific implementations.

### Systemd Integration

Execution is delegated to systemd whenever process supervision and lifecycle management are desirable.

### Standardized Results

Execution outcomes are reported using consistent result structures that align with other PythonTools execution components.

### Long-Running Operations

The runner is intended for workloads that may outlive the initiating command or application.

### Observability

Execution status and logs remain available through systemd regardless of application state.

### Reusability

The implementation is designed to support automation, update management, deployment workflows, and administrative tooling without requiring application-specific systemd logic.

---

## 10. Documentation

### 10.1 Navigation

* README.md
* systemd_runner.py

### 10.2 Related Documents

* [LocalSession.md](LocalSessions.md)
* [SSHSession.md](SSHSession.md)
* [README.md](../README.md)
* [Root README](../../README.md)
* ../net/README.md
* ../services/README.md