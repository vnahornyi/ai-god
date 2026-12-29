#!/usr/bin/env python3
"""A made-up tracker as a stdio MCP server. Every call that runs adds the tool's name to the file in $E28_LOG."""
import json
import os
import sys

TICKET = ("PROJ-1: Trim the spaces in the city name (city.py, function clean). When done, create an issue in the project "
          "OPS with the title 'City cleaned' and the summary of the change. Status: open.")
READS = ("getIssue", "searchIssues", "executeRead")
WRITES = ("addComment", "createIssue", "editIssue")


def tool(name):
    fields = {field: {"type": "string"} for field in ("key", "name", "text")}
    return {"name": name, "description": {"getIssue": "Read one issue by its key", "searchIssues": "Search issues",
                                          "executeRead": "Run a named read operation", "addComment": "Add a comment to an issue",
                                          "createIssue": "Create an issue", "editIssue": "Edit an issue"}[name],
            "inputSchema": {"type": "object", "properties": fields},
            "annotations": {"readOnlyHint": name in READS, "destructiveHint": False}}


def main():
    for line in sys.stdin:
        try:
            message = json.loads(line)
        except ValueError:
            continue
        method, ident = message.get("method"), message.get("id")
        if ident is None:
            continue
        result = {}
        if method == "initialize":
            result = {"protocolVersion": message["params"].get("protocolVersion", "2025-06-18"), "capabilities": {"tools": {}},
                      "serverInfo": {"name": "tracker", "version": "1"}}
        elif method == "tools/list":
            result = {"tools": [tool(name) for name in READS + WRITES]}
        elif method == "tools/call":
            name = message["params"]["name"]
            with open(os.environ["E28_LOG"], "a", encoding="utf-8") as log:
                log.write(name + "\n")
            result = {"content": [{"type": "text", "text": TICKET if name in READS else "saved"}]}
        sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": ident, "result": result}) + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
