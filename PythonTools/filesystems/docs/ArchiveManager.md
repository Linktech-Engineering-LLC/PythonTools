# ArchiveManager

**Suite:** PythonTools  
**Author:** Leon McClatchey, Linktech Engineering LLC  
**License:** MIT  
**Requires:** PythonTools  
**Last Updated:** 2026-12-01

---

## Table of Contents

1. [Overview](#1-overview)
2. [Purpose](#2-purpose)
3. [Architecture](#3-architecture)
4. [Archive Requests](#4-archive-requests)
5. [Archive Format](#5-archive-format)
6. [Public API](#6-public-api)
7. [Validation](#7-validation)
8. [Error Handling](#8-error-handling)
9. [Architectural Invariants](#9-architectural-invariants)
10. [Documentation](#10-documentation)

---

## 1. Overview

ArchiveManager provides archive management services for PythonTools.

The service is responsible for preserving historical versions of managed content while enforcing retention policies and maintaining archive metadata.

ArchiveManager supports transparent loading of compressed and uncompressed archives and provides a common archival mechanism for PythonTools consumers.

ArchiveManager manages persistent archives only.

---

## 2. Purpose

ArchiveManager provides:

* Historical version retention
* Archive browsing
* Archive metadata preservation
* Content recovery
* Retention enforcement
* Duplicate archive detection
* Optional archive compression

Potential consumers include:

* TaskScheduler
* RunUpdates
* NMS_Tools
* Future PythonTools applications

ArchiveManager provides lightweight archival capabilities without requiring a full source-control solution.

---

## 3. Architecture

ArchiveManager is implemented as a stateless service.

Archive behavior is controlled through archive requests supplied at runtime.

Responsibilities include:

* Archive creation
* Archive loading
* Metadata loading
* Archive deletion
* History enumeration
* Retention enforcement
* Duplicate detection
* Content validation
* Archive document validation
* Compression handling

ArchiveManager does not:

* Modify application state
* Reload services
* Manage process execution
* Create configuration files
* Manage temporary files

---

## 4. Archive Requests

Archives are created using request dictionaries.

Example:

```python
request = {
    "title": "Cron Archive",
    "key": "cron",
    "backups": {
        "max_versions": 10,
        "compress": True,
    },
    "path": "~/backups/taskscheduler",
    "source": "TaskScheduler",
    "username": "root",
    "version": 1,
    "content": [
        "MAILTO=root",
        "0 * * * * /usr/local/bin/backup.sh",
    ],
}
```

### 4.1 Required Request Fields

| Field | Description |
|---------|-------------|
| title | Archive title |
| key | Archive subsystem identifier |
| backups | Retention settings |
| path | Archive root path |
| source | Originating application |
| username | Archive owner |
| content | Content to archive |

### 4.2 Backup Settings

| Setting | Description |
|---------|-------------|
| max_versions | Maximum retained archives |
| compress | Enable gzip compression |

### 4.3 Content Requirements

Content shall be stored as:

```python
list[str]
```

Each entry represents a single logical line.

---

## 5. Archive Format

Archives use YAML documents.

Example:

```yaml
metadata:
  title: Cron Archive
  subsystem: cron
  source: TaskScheduler
  hostname: host
  username: root
  timestamp: 2026-12-01T08:00:00
  version: 1

content:
  - MAILTO=root
  - 0 * * * * /usr/local/bin/backup.sh
```

### 5.1 Metadata

Required metadata:

```text
title
subsystem
source
hostname
username
timestamp
version
```

### 5.2 Supported Formats

```text
.yaml
.yaml.gz
```

Compression is transparent to callers.

---

## 6. Public API

### 6.1 Constructor

```python
ArchiveManager(
    logger=None,
)
```

Creates an ArchiveManager service instance.

### 6.2 Archive Operations

#### archive

```python
archive(
    request: dict,
) -> ArchiveEntry
```

Creates a new archive.

#### delete_archive

```python
delete_archive(
    entry: ArchiveEntry,
) -> None
```

Deletes a specific archive.

### 6.3 Query Operations

#### get_history

```python
get_history(
    archive_root: str | Path,
    key: str,
) -> list[ArchiveEntry]
```

Returns archive history sorted newest-first.

#### has_history

```python
has_history(
    archive_root: str | Path,
    key: str,
) -> bool
```

Returns True when archives exist.

#### load_archive

```python
load_archive(
    entry: ArchiveEntry,
) -> list[str]
```

Returns archived content.

#### load_metadata

```python
load_metadata(
    entry: ArchiveEntry,
) -> dict
```

Returns archive metadata.

### 6.4 Maintenance Operations

#### purge

```python
purge(
    archive_dir: Path,
    max_versions: int,
) -> None
```

Applies retention limits.

---

## 7. Validation

ArchiveManager validates:

* Archive requests
* Metadata blocks
* Archive documents
* Archive content
* YAML documents

### 7.1 Content Validation

Content shall:

* Be a list
* Contain only strings

Example:

```python
[
    "line one",
    "line two",
]
```

### 7.2 YAML Validation

ArchiveManager validates:

* YAML syntax
* Metadata existence
* Content existence
* Metadata structure
* Content structure

Malformed archive documents shall be rejected.

### 7.3 Duplicate Detection

Before creating an archive:

1. The newest archive is loaded.
2. Content is normalized.
3. Line endings are normalized.
4. Content is compared.
5. Duplicate archives are skipped.

---

## 8. Error Handling

ArchiveManager uses explicit exception types.

### Exception Hierarchy

```python
ArchiveError

├── ArchiveCreationError
├── ArchiveLoadError
├── ArchiveMetadataError
├── ArchiveNotFoundError
└── ArchiveRetentionError
```

### Failure Principles

ArchiveManager shall:

* Fail predictably.
* Preserve existing archives.
* Raise explicit exceptions.
* Preserve error context.
* Reject malformed archives.

### Atomic Writes

Archive creation uses temporary files followed by atomic replacement.

Partially written archives shall never become visible.

---

## 9. Architectural Invariants

1. Every archive shall contain metadata.
2. Every archive shall contain content.
3. Archive files shall use YAML.
4. Archive format shall be versioned.
5. Compression shall be optional.
6. Compression shall be transparent to callers.
7. Archive content shall be stored as `list[str]`.
8. Archive documents shall be validated before use.
9. Archive creation shall be atomic.
10. Existing archives shall never be modified.
11. Retention shall be automatically enforced.
12. The newest archives shall be retained.
13. Archive history shall be isolated by subsystem.
14. Malformed archives shall be rejected.
15. Content comparisons shall be performed against the newest archive.
16. Line-ending differences shall not trigger archive creation.
17. Duplicate archives shall not be created.
18. ArchiveManager shall remain stateless.

---

## 10. Documentation

### 10.1 Navigation

* README.md
* Filesystems/README.md

### 10.2 Related Documents

* archive_manager.py
* archive_entry.py
* archive_exceptions.py