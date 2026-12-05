# MCP Bridge Design

## Goal

Let OpenPip connect to external MCP servers so the project can scale integrations without writing every connector by hand.

## Plain English

MCP is a tool/data protocol. If OpenPip can talk to MCP servers, then community-built tools can become available to OpenPip through a standard interface.

## Future architecture

```text
OpenPip
 |
 |-- MCP Bridge
      |
      |-- filesystem MCP server
      |-- GitHub MCP server
      |-- SQLite MCP server
      |-- browser MCP server
      |-- Google Drive MCP server
```

## MVP bridge responsibilities

- read configured MCP servers
- list available tools
- describe tool schemas
- call selected tool
- return structured result to OpenPip

## Safety rules

- MCP tools must be explicitly enabled
- destructive tools must default to dry-run
- shell/file-delete tools require extra permission
- tool results must be logged
