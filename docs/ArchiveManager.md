# PythonTools ArchiveManager

**Part of:** Linktech Engineering Tools Suite
**Document:** ArchiveManager
**Author:** Leon McClatchey, Linktech Engineering LLC
**License:** MIT
**Requires:** PythonTools
**Last Updated:** 2026-11-29

---

# Table of Contents

1. [Overview](#1-overview)
2. [Purpose](#2-purpose)
3. [Architecture](#3-architecture)
4. [Configuration](#4-configuration)
5. [Archive Format](#5-archive-format)
6. [Public API](#6-public-api)
7. [Data Models](#7-data-models)
8. [Error Handling](#8-error-handling)
9. [Architectural Invariants](#9-architectural-invariants)
10. [Documentation](#10-documentation)

---

# 1. Overview

ArchiveManager provides a reusable archival service for PythonTools and applications built upon PythonTools.

The service is responsible for preserving historical versions of managed artifacts while enforcing retention policies and maintaining metadata associated with each archived version.

ArchiveManager is intended to support:

* TaskScheduler
* RunUpdates
* NMS_Tools
* Future PythonTools consumers

ArchiveManager manages persistent archives only. Temporary file management is intentionally delegated to TempFileManager.

---

# 2. Purpose

The purpose of ArchiveManager is to provide:

* Configuration history
* Artifact retention
* Archive browsing
* Archive restoration support
* Archive metadata preservation
* Optional archive compression

Supported artifact types may include:

* Crontabs
* Systemd unit definitions
* Environment configurations
* Application configuration files
* Project configuration files
* Future managed artifacts

ArchiveManager provides lightweight version retention without requiring a full source-control solution.

---

# 3. Architecture

## 3.1 Responsibilities

ArchiveManager shall:

* Archive text-based content.
* Archive existing files.
* Store metadata with every archive.
* Enforce retention policies.
* Enumerate archive history.
* Load archive content.
* Delete archive content.
* Transparently handle compressed archives.

## 3.2 Non-Responsibilities

ArchiveManager shall not:

* Create temporary files.
* Install software.
* Reload services.
* Modify system configuration.
* Modify cron jobs.
* Modify systemd units.
* Manage runtime process state.

These activities remain the responsibility of the consuming application.

## 3.3 Archive Storage Layout

Example:

```text
backups/
├── cron/
│   ├── cron_20261130_081504.yaml
│   └── cron_20261129_172155.yaml
│
├── systemd/
│   ├── systemd_20261130_081504.yaml.gz
│   └── systemd_20261128_121500.yaml.gz
│
└── environment/
    ├── environment_20261130_081504.yaml
    └── environment_20261125_102055.yaml
```

Each subsystem maintains an independent archive history.

ArchiveManager shall automatically create subsystem directories as required.

---

# 4. Configuration

Example:

```yaml
backups:
  cron:
    max_versions: 10
    compress: true

  systemd:
    max_versions: 5
    compress: true

  environment:
    max_versions: 5
    compress: false
```

## 4.1 Settings

| Setting | Description |
|----------|-------------|
| max_versions | Maximum number of archives retained |
| compress | Enable gzip compression |

## 4.2 Retention Behavior

```text
max_versions = 0
```

Disables archive creation.

```text
max_versions > 0
```

Enables archive creation.

Retention is applied independently for each subsystem.

---

# 5. Archive Format

Archive files shall use YAML.

Example:

```yaml
metadata:
  title: Cron Archive
  subsystem: cron
  source: TaskScheduler
  hostname: host
  username: user
  timestamp: 2026-11-30T08:15:04
  version: 1

content: |
  MAILTO=root

  0 * * * * /usr/local/bin/backup.sh
```

Requirements:

* Metadata section shall always exist.
* Content section shall always exist.
* Archive version shall always exist.
* Archive files shall remain readable when decompressed.

## 5.1 Compression

Supported formats:

```text
.yaml
.yaml.gz
```

Compression shall be transparent to callers.

ArchiveManager shall automatically determine the correct format when loading archives.

---

# 6. Public API

## 6.1 Constructor

```python
ArchiveManager(
    root: Path,
    config: dict,
    logger=None,
)
```

Creates an ArchiveManager instance.

## 6.2 Archive Operations

### archive_text

```python
archive_text(
    subsystem: str,
    content: str,
    source: str,
    title: str,
) -> ArchiveEntry
```

Creates an archive from text content.

### archive_file

```python
archive_file(
    subsystem: str,
    file_path: Path,
    source: str,
    title: str,
) -> ArchiveEntry
```

Creates an archive from an existing file.

### delete_archive

```python
delete_archive(
    entry: ArchiveEntry,
) -> None
```

Deletes a specific archive.

## 6.3 Query Operations

### get_history

```python
get_history(
    subsystem: str,
) -> list[ArchiveEntry]
```

Returns history sorted newest-first.

### has_history

```python
has_history(
    subsystem: str,
) -> bool
```

Returns True when archives exist.

### load_archive

```python
load_archive(
    entry: ArchiveEntry,
) -> str
```

Returns archive content.

### load_metadata

```python
load_metadata(
    entry: ArchiveEntry,
) -> dict
```

Returns archive metadata.

## 6.4 Maintenance Operations

### purge

```python
purge(
    subsystem: str,
) -> None
```

Applies retention limits.

---

# 7. Data Models

## 7.1 ArchiveEntry

```python
@dataclass(slots=True)
class ArchiveEntry:
    subsystem: str
    filename: str
    path: Path
    timestamp: datetime
    size: int
    compressed: bool
```

ArchiveEntry represents a single archive managed by ArchiveManager.

---

# 8. Error Handling

## 8.1 General Requirements

ArchiveManager shall:

* Fail predictably.
* Raise explicit exceptions.
* Never silently discard data.
* Never overwrite existing archives.
* Log failures when a logger is available.
* Preserve existing archives during failures.
* Validate inputs before archive creation.

## 8.2 Exception Hierarchy

```python
class ArchiveError(Exception):
    pass


class ArchiveConfigurationError(ArchiveError):
    pass


class ArchiveCreationError(ArchiveError):
    pass


class ArchiveNotFoundError(ArchiveError):
    pass


class ArchiveLoadError(ArchiveError):
    pass


class ArchiveMetadataError(ArchiveError):
    pass


class ArchiveRetentionError(ArchiveError):
    pass
```

Applications may catch:

```python
ArchiveError
```

for generic archive handling.

## 8.3 Configuration Validation

ArchiveManager shall validate:

* Backup root exists or can be created.
* Subsystem configuration exists.
* max_versions is valid.
* Compression settings are valid.

Invalid configuration shall raise:

```python
ArchiveConfigurationError
```

## 8.4 Archive Creation Failures

Archive creation shall fail immediately when:

* Archive directory cannot be created.
* Archive file cannot be written.
* Metadata generation fails.
* Compression fails.

Partial archives shall never be committed.

Failures shall raise:

```python
ArchiveCreationError
```

## 8.5 Metadata Validation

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

Missing required metadata shall raise:

```python
ArchiveMetadataError
```

## 8.6 Archive Loading Failures

Failures include:

* Missing file.
* Corrupt archive.
* Invalid YAML.
* Missing content block.
* Missing metadata.

Failures shall raise:

```python
ArchiveLoadError
```

Partial data shall never be returned.

## 8.7 Retention Failures

Retention cleanup occurs after successful archive creation.

If retention fails:

* Existing archives remain intact.
* Newly created archive remains intact.
* Failure is logged.

Failures shall raise:

```python
ArchiveRetentionError
```

## 8.8 Corrupted Archives

Corrupted archives shall not affect valid archives.

Users shall retain access to healthy archives even if one archive becomes unreadable.

## 8.9 Compression Failures

If compression is enabled and compression fails:

* Archive creation fails.
* Partial files are removed.
* Existing archives remain untouched.

Failures shall raise:

```python
ArchiveCreationError
```

## 8.10 Logging Requirements

### INFO

Archive created
Archive deleted
Archive loaded
Retention applied

### WARNING

Archive disabled
Archive skipped
Retention failure
Corrupted archive

### ERROR

Archive creation failure
Archive loading failure
Metadata validation failure
Configuration failure
Compression failure

## 8.11 Data Integrity Requirements

ArchiveManager shall guarantee:

1. Existing archives shall never be modified.
2. Archive creation shall be atomic.
3. Corrupted archives shall not affect valid archives.
4. Archive files shall never be overwritten.
5. Loading an archive shall not modify it.
6. Retention cleanup shall only remove the oldest archives.
7. ArchiveManager shall never delete the newest successful archive.
8. Failed archive operations shall never destroy archive history.

---

# 9. Architectural Invariants

1. Every archive shall contain metadata.
2. Every archive shall contain content.
3. Archive files shall use YAML.
4. Archive format shall be versioned.
5. Compression shall be optional.
6. Compression shall be transparent to callers.
7. ArchiveManager shall not create temporary files.
8. ArchiveManager shall not modify system configuration.
9. Archives shall be organized by subsystem.
10. Retention shall be automatically enforced.
11. Existing archives shall never be modified.
12. Archive creation shall be atomic.
13. Archive files shall remain human-readable when decompressed.

---

# 10. Documentation

## 10.1 Navigation

* Full Index found in root [README.md](../README.md)

## 10.2 Related Documents

* [API_Reference.md](API_Reference.md)
* [Caching.md](Caching.md)
* [Design.md](Design.md)
* [ExceptionModeling.md](ExceptionModeling.md)
* [Finance.md](Finance.md)
* [GUI.md](GUI.md)
* [Integrations.md](Integrations.md)
* [Logging.md](Logging.md)
* [Market.md](Market.md)
* [Nagios.md](Nagios.md)
* [Networking.md](Networking.md)
* [Sessions.md](Sessions.md)
* [Troubleshooting.md](Troubleshooting.md)
* [Weather.md](Weather.md)
