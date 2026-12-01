# Filesystems

**Suite:** PythonTools  
**Author:** Leon McClatchey, Linktech Engineering LLC  
**License:** MIT  
**Requires:** Python 3.12+  
**Last Updated:** 2026-12-01

---

## Table of Contents

1. [Overview](#1-overview)
2. [Purpose](#2-purpose)
3. [Architecture](#3-architecture)
4. [ArchiveManager](#4-archivemanager)
5. [Archive Format](#5-archive-format)
6. [Validation](#6-validation)
7. [Retention Management](#7-retention-management)
8. [Error Handling](#8-error-handling)
9. [Design Invariants](#9-design-invariants)
10. [Documentation](#10-documentation)

---

## 1. Overview

The Filesystems package provides filesystem-related services for the PythonTools suite.

The package contains reusable components responsible for archive management, file handling, validation, retention management, and data preservation.

The goal is to provide deterministic filesystem services that can be shared across applications without duplicating implementation logic.

---

## 2. Purpose

The purpose of this package is to centralize filesystem functionality into a common implementation.

Primary objectives include:

* Archive creation and recovery
* Content preservation
* File management
* Retention policy enforcement
* Validation of archive data
* Consistent exception handling

---

## 3. Architecture

The package is organized around service-based components.

Responsibilities are separated into focused modules so that archive processing, validation, loading, and retention management remain independent and maintainable.

Components should be reusable across multiple projects consuming the PythonTools suite.

---

## 4. ArchiveManager

ArchiveManager provides archive lifecycle management.

Current responsibilities include:

* Creating archives
* Loading archived content
* Loading archive metadata
* Deleting archives
* Enumerating archive history
* Applying retention policies
* Detecting content changes
* Managing compressed archives
* Performing atomic archive writes

ArchiveManager is implemented as a stateless service.

Archive configuration is supplied through archive requests rather than manager initialization.

---

## 5. Archive Format

Archives are stored as YAML documents.

Example:

```yaml
metadata:
  title: Cron Archive
  subsystem: cron
  source: TaskScheduler
  hostname: workstation
  username: root
  timestamp: 2026-12-01T08:00:00
  version: 1

content:
  * Task A
  * Task B
  * Task C
```

The `content` section shall be stored as a list of strings.

Compressed archives may be stored using the `.yaml.gz` extension.

---

## 6. Validation

Archive requests are validated before processing.

Validation currently includes:

* Required request fields
* Required metadata fields
* Archive document structure
* YAML parsing
* Content type verification

Malformed or incomplete archive documents shall be rejected before processing.

---

## 7. Retention Management

ArchiveManager supports configurable retention policies.

When the number of archives exceeds the configured retention count:

* The newest archives are retained.
* The oldest archives are removed.

Retention policies are applied automatically following successful archive creation.

---

## 8. Error Handling

Filesystem operations raise explicit exceptions when failures occur.

Examples include:

* ArchiveCreationError
* ArchiveLoadError
* ArchiveMetadataError
* ArchiveNotFoundError
* ArchiveRetentionError

Exceptions should preserve original error context whenever possible.

---

## 9. Design Invariants

The Filesystems package follows several architectural invariants.

* Archive creation shall be atomic.
* Partial archives shall never be exposed.
* Archive metadata shall be validated before use.
* Archive content shall be stored as `list[str]`.
* Archive content comparisons shall be performed against the newest archive.
* Line-ending differences shall not trigger archive creation.
* Malformed archive documents shall be rejected.
* Retention policies shall delete the oldest archives first.
* Filesystem failures shall raise explicit exceptions.

---

## 10. Documentation

### 10.1 Navigation

* README.md
* archive_manager.py
* archive_entry.py
* archive_exceptions.py

### 10.2 Related Documents

* ../README.md
* PythonTools Architecture Documentation
* Linktech Engineering Documentation Standard