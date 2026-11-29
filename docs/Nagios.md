# PythonTools Nagios

**Part of:** Linktech Engineering Tools Suite
**Document:** Nagios
**Author:** Leon McClatchey, Linktech Engineering LLC
**License:** MIT
**Requires:** PythonTools
**Last Updated:** 2026-11-29

---

## Table of Contents

1. [Overview](#1-overview)
2. [Purpose](#2-purpose)
3. [Nagios Philosophy](#3-nagios-philosophy)
4. [Nagios Components](#4-nagios-components)
   1. [Plugin Framework](#41-plugin-framework)
   2. [Status Modeling](#42-status-modeling)
   3. [Performance Data](#43-performance-data)
   4. [Output Formatting](#44-output-formatting)
   5. [Threshold Evaluation](#45-threshold-evaluation)
5. [Networking Integration](#5-networking-integration)
6. [Logging Integration](#6-logging-integration)
7. [Exception Integration](#7-exception-integration)
8. [Responsibility Boundaries](#8-responsibility-boundaries)
9. [Stability Model](#9-stability-model)
10. [Summary](#10-summary)
11. [Notes](#11-notes)

---

## 1. Overview

PythonTools provides reusable Nagios monitoring capabilities used throughout the Linktech Engineering Tools Suite.

The Nagios subsystem supplies common monitoring, status evaluation, threshold processing, output formatting, and performance-data functionality that can be shared across multiple projects.

Nagios capabilities are designed to be deterministic, reusable, application-independent, and suitable for long-term operational use.

---

## 2. Purpose

The Nagios subsystem exists to:

* Provide reusable monitoring functionality.
* Standardize Nagios plugin behavior.
* Eliminate duplicate monitoring code.
* Simplify monitoring plugin development.
* Support consistent status modeling.
* Standardize monitoring output.
* Support performance-data generation.

PythonTools supplies monitoring capabilities without imposing application-specific monitoring policies.

---

## 3. Nagios Philosophy

PythonTools follows several monitoring design principles.

### Deterministic

A given state should always produce the same monitoring result.

Repeated executions against identical inputs should generate identical status values and output.

### Reusable

Nagios components should remain useful across multiple projects.

Functionality that applies only to a single monitoring application generally belongs within that application.

### Application-Agnostic

Nagios components evaluate conditions and produce monitoring output.

Applications determine what is monitored and how information is collected.

### Observable

Monitoring operations should support troubleshooting and diagnostics.

Failures should be identifiable through structured output and logging.

### Modular

Monitoring functionality should remain independent from application workflows.

Individual monitoring components should be usable without requiring unrelated modules.

### Nagios-Compatible

All output should remain compatible with established Nagios conventions.

Generated output should remain suitable for Nagios, Naemon, Icinga, and compatible monitoring platforms.

---

## 4. Nagios Components

PythonTools provides several classes of Nagios-related functionality.

### 4.1 Plugin Framework

The plugin framework provides common functionality used by monitoring tools.

Typical capabilities include:

* Argument processing.
* Status generation.
* Output generation.
* Common helper functions.
* Diagnostic support.

The framework promotes consistency across monitoring implementations.

---

### 4.2 Status Modeling

PythonTools provides standardized handling of monitoring status values.

Supported states include:

```text
OK
WARNING
CRITICAL
UNKNOWN
```

Status modeling ensures consistent interpretation of monitoring results across applications.

Applications determine the conditions that produce each state.

---

### 4.3 Performance Data

Performance-data components support Nagios-compatible metric reporting.

Typical examples include:

* Response times.
* Utilization percentages.
* Resource consumption.
* Object counts.
* Environmental measurements.

Example:

```text
OK - Response time 0.42s | response_time=0.42s;1;2;0;
```

PythonTools standardizes metric formatting while leaving metric selection to applications.

---

### 4.4 Output Formatting

Output-formatting components support consistent monitoring output.

Typical capabilities include:

* Single-line status messages.
* Human-readable formatting.
* Verbose diagnostic output.
* Monitoring-friendly presentation.

Normal output should remain concise and immediately actionable.

Verbose output may provide additional diagnostic detail when requested.

---

### 4.5 Threshold Evaluation

Threshold-evaluation components support comparison and alert generation.

Typical uses include:

* Warning thresholds.
* Critical thresholds.
* Range validation.
* Boundary evaluation.
* State determination.

PythonTools performs threshold evaluation.

Applications determine the thresholds appropriate for their environments.

---

## 5. Networking Integration

Nagios components frequently operate alongside PythonTools networking functionality.

Examples include:

```text
Networking establishes connectivity.

Nagios evaluates and reports results.
```

```text
Networking performs requests.

Nagios determines status.
```

Networking provides communication.

Nagios provides monitoring evaluation and reporting.

Applications provide monitoring policy.

---

## 6. Logging Integration

Nagios components integrate with the PythonTools logging model.

Typical events include:

* Check execution.
* Status transitions.
* Threshold violations.
* Connection failures.
* Monitoring failures.
* Diagnostic events.

Monitoring output and logging serve different purposes.

Nagios output is intended for monitoring systems.

Logs are intended for troubleshooting and operational analysis.

Sensitive information should never be exposed through plugin output or logs.

Examples include:

* Passwords.
* API tokens.
* Authentication credentials.
* Private keys.

Applications remain responsible for logging policy and retention decisions.

---

## 7. Exception Integration

Nagios components integrate with the PythonTools exception model.

Typical exception categories include:

* Validation errors.
* Configuration errors.
* Network failures.
* Authentication failures.
* Service failures.
* Internal errors.

Exception handling should be translated into appropriate Nagios status values whenever practical.

Example mappings include:

```text
NetworkError        -> CRITICAL
AuthenticationError -> CRITICAL
ConfigurationError  -> UNKNOWN
ValidationError     -> UNKNOWN
```

PythonTools provides exception classification.

Applications determine monitoring significance.

---

## 8. Responsibility Boundaries

PythonTools Nagios functionality is responsible for:

* Status modeling.
* Threshold evaluation.
* Performance-data formatting.
* Monitoring output generation.
* Plugin framework support.
* Nagios compatibility.

PythonTools Nagios functionality is not responsible for:

* Business logic.
* Monitoring policies.
* Escalation decisions.
* Notification workflows.
* Check scheduling.
* Dashboard configuration.
* Operational procedures.

These responsibilities belong to the consuming application and monitoring platform.

---

## 9. Stability Model

Nagios interfaces are considered part of the PythonTools public API.

The following guarantees apply:

* Existing functionality should remain stable.
* Additional capabilities may be introduced.
* Compatibility should be preserved where practical.
* Breaking changes require a version increment.
* Deterministic monitoring behavior should be maintained.

Applications should be able to upgrade PythonTools Nagios components without significant modifications.

---

## 10. Summary

PythonTools provides reusable Nagios capabilities for the Linktech Engineering Tools Suite.

Key characteristics include:

* Deterministic monitoring behavior.
* Reusable plugin components.
* Standardized status modeling.
* Performance-data support.
* Threshold evaluation.
* Structured logging integration.
* Exception integration.
* Application independence.

Nagios components evaluate monitoring conditions and generate monitoring output while leaving monitoring policy and business decisions to consuming applications.

---

## 11. Notes

This document describes the Nagios architecture used by PythonTools.

For related information, see:

* [API_Reference.md](API_Reference.md)
* [Caching.md](Caching.md)
* [Design.md](Design.md)
* [ExceptionModeling.md](ExceptionModeling.md)
* [Finance.md](Finance.md)
* [GUI.md](GUI.md)
* [Integrations.md](Integrations.md)
* [Logging.md](Logging.md)
* [Market.md](Market.md)
* [Networking.md](Networking.md)
* [Sessions.md](Sessions.md)
* [Troubleshooting.md](Troubleshooting.md)
* [Weather.md](Weather.md)

Nagios components provide reusable monitoring primitives that support multiple Linktech Engineering monitoring and automation applications.