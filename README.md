
````md
# VPD — Visual Python Debugger

VPD is a backend-first visual Python debugger engine.

The goal of VPD is to scan Python projects, trace runtime execution, capture stack/scope/object/mutation data, and eventually feed that information into a visual frontend.

At first, VPD is not trying to be a polished visual app. It is trying to become a reliable debugging data engine.

The long-term vision is a tool where a developer can run:

```bash
vpd trace entry_point.py
````

And get a structured trace showing:

* where execution is in the code
* what function called what
* what files/modules depend on each other
* what local variables exist
* what objects are referenced
* what values changed
* what object fields mutated
* what global state changed
* what exceptions happened
* what data should eventually be shown in a visual debugger UI

Eventually, VPD should become a Visual Project Debugger that can support more than Python, but the first target is Python only.

---

## Project Status

VPD is currently in early foundation mode.

Current focus:

* project structure
* CLI entry point
* basic command stubs
* JSON output helpers
* path helpers
* README/project standards
* smoke tests

The first real milestone is a static Python repo indexer.

---

## MVP Scope

The MVP version of VPD is intentionally narrow.

VPD MVP will support:

* Python only
* local repositories only
* CLI usage only
* JSON output
* static repo indexing
* runtime line tracing
* stack inspection
* local variable snapshots
* basic mutation detection
* shallow object/heap snapshots
* saved trace files

The first target project is the Python backend of Gumbo.

The expected early workflow is:

```bash
cd path/to/python/project
vpd index .
vpd trace entry_point.py
```

The initial output will be printed to the console and saved as JSON. The web frontend comes later.

---

## Non-Goals

These are not goals for the early MVP:

* no C++ support yet
* no JavaScript/TypeScript support yet
* no multi-language repo analysis yet
* no visual frontend yet
* no LLM explanations yet
* no hosted execution of user code
* no full heap dump
* no perfect static analysis
* no editing target project code
* no automatic bug fixing
* no production-grade security sandbox yet

These may become future goals, but they should not distract from the backend engine.

---

## Core Design Principle

VPD should start as a reliable data engine.

The visual UI can only be as good as the data underneath it.

That means the backend should produce structured, predictable, frontend-ready data from the beginning.

Console output is only a temporary view. The real product is the structured event data.

---

## Main Capabilities Planned

### Static Analysis

VPD will scan a Python project and identify:

* Python files
* imports
* modules
* functions
* async functions
* classes
* methods
* obvious function calls
* obvious assignments
* likely mutation points

Example:

```bash
vpd index .
```

Expected future output:

```text
Files: 22
Functions: 84
Classes: 12
Imports: 49
Static calls: 240
Mutation candidates: 71
Index saved to .vpd/index.json
```

---

### Runtime Tracing

VPD will run a Python entry point and observe execution.

Example:

```bash
vpd trace main.py
```

It should eventually capture:

* call events
* line events
* return events
* exception events
* current file
* current line
* current function
* call stack
* local variables
* selected globals
* mutations between events

Example event shape:

```json
{
  "event_id": 42,
  "event_type": "line",
  "file": "app/main.py",
  "line": 31,
  "function": "run_app"
}
```

---

### Mutation Tracking

VPD should eventually detect changes like:

```python
x = 10
user.name = "Jeff"
items.append("new item")
data["key"] = "value"
```

And report:

```text
MUTATION: x changed 9 -> 10
MUTATION: user.name changed "Bob" -> "Jeff"
MUTATION: items length changed 2 -> 3
MUTATION: data["key"] was created
```

Mutation detection will start simple and become more advanced over time.

---

### Object and Heap Snapshot MVP

VPD will not attempt to show the full Python heap at first.

Instead, it will focus on useful local object snapshots:

```text
current stack frame
  user -> User#123
    name: "Jeff"
    email: "jeff@example.com"
```

The first version should show:

* local variables
* object identity using `id(obj)`
* selected shallow object fields
* whether two variables reference the same object

Full recursive heap visualization is intentionally out of scope for now.

---

## Folder Responsibilities

```text
src/vpd/
  cli.py
    CLI entry point and command routing.

  core/
    Shared application logic that does not belong specifically to static analysis,
    runtime tracing, exporting, or utilities.

  static/
    Repo indexing and AST analysis.
    This includes file discovery, import extraction, symbol extraction,
    static call extraction, and static mutation candidate detection.

  runtime/
    Runtime tracing and debugging logic.
    This includes sys.settrace usage, execution events, stack inspection,
    local/global snapshots, mutation detection, and debug session controls.

  models/
    Dataclasses and schemas used across the project.
    Runtime events, static index objects, mutation records, stack frames,
    heap snapshots, and trace summaries should live here.

  export/
    JSON and trace output logic.
    This includes writing index files, trace JSONL files, summary files,
    and future trace bundles.

  utils/
    Shared helper functions.
    This includes path handling, JSON printing, safe repr helpers,
    filtering helpers, and other small reusable utilities.
```

---

## Event Schema Philosophy

Runtime observations should become structured event objects.

Bad:

```python
print("line event happened")
```

Better:

```python
LineEvent(
    event_id=42,
    file="app/main.py",
    line=31,
    function="run_app",
)
```

Then the event can be rendered in different ways:

* printed to console
* written to JSON
* replayed later
* sent to a frontend
* inspected by tests
* explained by an LLM later

The tracer should not become print-spaghetti.

The rule is:

> Capture first. Render second.

---

## Testing Rules

VPD should be built with small, reliable tests.

Testing expectations:

* every parser/indexer feature should have a small fixture test
* CLI commands should have smoke tests
* the tiny example project should always remain runnable
* tests should not depend on Gumbo directly
* Gumbo should be used later as integration test material
* tests should prefer small fake projects under `examples/` or `tests/fixtures/`

Good test targets:

* file discovery
* ignored folders
* AST parsing
* import extraction
* function extraction
* class extraction
* CLI command behavior
* JSON output formatting
* runtime event generation

---

## Initial Commands

The initial CLI command shape is:

```bash
vpd --help
vpd version
vpd index .
vpd trace main.py
vpd inspect .
```

Early versions may return stub output like:

```json
{
  "command": "index",
  "target": ".",
  "status": "not_implemented"
}
```

That is fine during foundation work.

---

## Planned Milestones

### Milestone 1 — Static VPD

VPD can statically map a Python repo.

Expected command:

```bash
vpd index .
```

Expected data:

* files
* imports
* functions
* classes
* methods
* static calls
* static mutation candidates

---

### Milestone 2 — Trace VPD

VPD can trace Python execution and show stack/scope state.

Expected command:

```bash
vpd trace main.py --show-stack --show-locals
```

Expected data:

* call events
* line events
* return events
* exception events
* stack frames
* local variables
* selected globals

---

### Milestone 3 — Mutation VPD

VPD can step through Python code and show mutations and object state.

Expected command:

```bash
vpd debug main.py
```

Expected data:

* primitive local changes
* local creation/deletion
* list/dict/set shallow changes
* object attribute changes
* global changes
* shallow object snapshots

---

### Milestone 4 — Visual VPD

VPD can load saved trace data in a browser and visually inspect execution.

Expected UI panels:

* code panel
* execution timeline
* call stack panel
* locals panel
* mutations panel
* dependency graph panel
* object/heap panel

---

### Milestone 5 — Public VPD

VPD can be used by someone else through local tracing and a hosted viewer.

Safer product model:

```text
User runs VPD locally.
VPD generates trace files.
User uploads trace bundle to hosted viewer.
Hosted viewer visualizes the trace.
```

This avoids running untrusted user code on a server.

---

## Development Workflow

The intended development flow is ticket-based:

```text
get ticket -> build -> test -> commit -> get next ticket
```

Each ticket should have:

* title
* phase
* subphase
* goal
* implementation notes
* acceptance criteria
* test cases
* dependencies
* status

Do not jump ahead to frontend polish before the backend trace/index data is reliable.

---

## Installation for Local Development

From the project root:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e .
```

Then run:

```bash
vpd --help
python -m vpd --help
```

---

## Running Tests

Tests should be run with:

```bash
pytest
```

If `pytest` is not installed yet:

```bash
pip install pytest
```

Later, test dependencies should be added properly to project configuration.

---

## Example Project

VPD includes a tiny example project under:

```text
examples/tiny_project/
```

This project exists so VPD has a safe, predictable target for early indexing and tracing work.

It should always be runnable:

```bash
python examples/tiny_project/main.py
```

---

## Long-Term Vision

The long-term version of VPD should help developers understand code visually.

Instead of only reading console traces and stack dumps, a developer should be able to see:

* current execution line
* current call stack
* file dependency graph
* function call graph
* mutable state
* object references
* value changes
* side effects
* exception path
* what depends on the current code
* what the current code depends on

The final goal is not just a debugger.

The final goal is a visual program comprehension tool.

```
```

