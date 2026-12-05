# Data Model

OpenPip should eventually maintain structured records for memory, tasks, files, tool runs, connectors, and reports.

## Suggested SQLite tables

### files

```sql
CREATE TABLE files (
  id INTEGER PRIMARY KEY,
  path TEXT NOT NULL,
  filename TEXT NOT NULL,
  extension TEXT,
  sha256 TEXT,
  size_bytes INTEGER,
  created_at TEXT,
  modified_at TEXT,
  indexed_at TEXT,
  tags TEXT
);
```

### tool_runs

```sql
CREATE TABLE tool_runs (
  id INTEGER PRIMARY KEY,
  tool_name TEXT NOT NULL,
  connector_id TEXT,
  input_json TEXT,
  output_json TEXT,
  status TEXT,
  started_at TEXT,
  finished_at TEXT,
  error TEXT
);
```

### reports

```sql
CREATE TABLE reports (
  id INTEGER PRIMARY KEY,
  title TEXT NOT NULL,
  path TEXT NOT NULL,
  report_type TEXT,
  created_at TEXT,
  source_files TEXT
);
```

### tasks

```sql
CREATE TABLE tasks (
  id INTEGER PRIMARY KEY,
  title TEXT NOT NULL,
  status TEXT DEFAULT 'open',
  priority TEXT,
  project TEXT,
  source TEXT,
  created_at TEXT,
  due_at TEXT,
  notes TEXT
);
```

### connectors

```sql
CREATE TABLE connectors (
  id TEXT PRIMARY KEY,
  name TEXT,
  enabled INTEGER,
  auth_type TEXT,
  manifest_path TEXT,
  updated_at TEXT
);
```

## Why SQLite

SQLite is:

- local
- free
- simple
- inspectable
- easy to back up
- good enough for the first serious version
