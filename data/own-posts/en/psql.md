---
title: psql — Meta-Commands
genre: data
---

psql meta-commands (backslash commands) are interpreted by the psql client, not sent to the PostgreSQL server. They manage the session, database catalog, query buffer, output settings, and large objects.

## Create

Commands that produce a new persistent artifact — a database object, a file on disk, or new rows in a table.

| Command | Target | Description |
|---|---|---|
| `\lo_import <file> [comment]` | Large Object | Import a local file into the database as a new large object; prints the assigned OID |
| `\w <file>` | File | Write the current query buffer to a new file |
| `\copy {table\|query} FROM <file> [opts]` | Table Rows | Bulk-insert rows from a local file into a table |

## Read

Commands that retrieve or display information without modifying any state.

### Database Catalog

`[+]` denotes an optional `+` suffix that expands the output with extra columns (e.g. size, owner, description). Example: `\dt` lists tables; `\dt+` also shows their on-disk size and comment.

| Command | Target | Description |
|---|---|---|
| `\l[+] [pattern]` | Databases | List databases (`+` shows size, tablespace, description) |
| `\d[+] [pattern]` | Any Object | Describe a table, view, index, sequence, or composite type |
| `\dt[+] [pattern]` | Tables | List tables |
| `\dv[+] [pattern]` | Views | List views |
| `\dm[+] [pattern]` | Materialized Views | List materialized views |
| `\di[+] [pattern]` | Indexes | List indexes |
| `\ds[+] [pattern]` | Sequences | List sequences |
| `\df[+] [pattern]` | Functions | List functions and procedures |
| `\sf[+] <func>` | Function | Show the full source definition of a function |
| `\sv[+] <view>` | View | Show the full definition of a view |
| `\dT[+] [pattern]` | Data Types | List data types and domains |
| `\dn[+] [pattern]` | Schemas | List schemas |
| `\db[+] [pattern]` | Tablespaces | List tablespaces |
| `\du[+] [pattern]` / `\dg[+]` | Roles | List roles (users and groups) |
| `\dp [pattern]` / `\z` | Privileges | List access privileges on tables, views, sequences |
| `\dx[+] [pattern]` | Extensions | List installed extensions |
| `\dE[+] [pattern]` | Foreign Tables | List foreign tables |
| `\des[+] [pattern]` | Foreign Servers | List foreign servers |
| `\dew[+] [pattern]` | Foreign-Data Wrappers | List foreign-data wrappers |
| `\dF[+] [pattern]` | Text Search | List text search configurations |

### Large Objects

| Command | Target | Description |
|---|---|---|
| `\lo_list` | Large Objects | List all large objects with their OIDs and comments |
| `\lo_export <loid> <file>` | Large Object | Export a large object to a local file |

### Session / Buffer / History

| Command | Target | Description |
|---|---|---|
| `\conninfo` | Connection | Show current connection (database, user, host, port) |
| `\p` | Query Buffer | Print the current query buffer |
| `\s [file]` | History | Display command history (or save to file) |
| `\set` | Variables | List all currently set psql variables |

### Execute

Commands that send a query or script to the server and display the result. The operation performed on the database depends on the SQL content, not the meta-command itself.

| Command | Target | Description |
|---|---|---|
| `\g [file\|pipe]` / `\go` | Query Buffer | Send the query buffer to the server and display results |
| `\i <file>` | Script File | Read and execute SQL commands from a file |
| `\ir <file>` | Script File | Same as `\i`; resolves the path relative to the current script |
| `\! [cmd]` | Shell | Execute a shell command and display its output |
| `\copy {table\|query} TO <file> [opts]` | Table Rows | Export query results to a local file |

## Update

Commands that modify existing session state, settings, or resources without creating or destroying them.

### Connection

| Command | Target | Description |
|---|---|---|
| `\c[onnect] [db [user [host [port]]]]` | Connection | Switch to a different database or role |
| `\password [user]` | Role Password | Change a role's password (prompts; never echoes) |

### Query Buffer

| Command | Target | Description |
|---|---|---|
| `\e [file [line]]` | Query Buffer | Open the buffer in `$EDITOR`; replace buffer with the saved result |

### Output Settings

| Command | Target | Description |
|---|---|---|
| `\a` | Alignment | Toggle between aligned and unaligned column output |
| `\H` | Format | Toggle HTML output mode |
| `\t [on\|off]` | Tuples-Only | Toggle header and footer display |
| `\x [on\|off\|auto]` | Expansion | Toggle expanded (vertical) output |
| `\pset <option> [value]` | Print Settings | Set any print option (border, format, null, etc.) |
| `\f [sep]` | Field Separator | Set the column separator for unaligned output |
| `\C [title]` | Table Caption | Set a caption string for the result table |
| `\T [attr]` | HTML Table Tag | Set attributes on the HTML `<table>` element |
| `\timing [on\|off]` | Timing | Toggle display of query execution time |
| `\o [file\|pipe]` | Output Destination | Redirect all query output to a file or pipe |

### Variables

| Command | Target | Description |
|---|---|---|
| `\set <name> <value>` | psql Variable | Create or overwrite a psql variable |
| `\setenv <name> <value>` | Env Variable | Set a shell environment variable for this session |

## Delete

Commands that remove or destroy a resource.

| Command | Target | Description |
|---|---|---|
| `\r` | Query Buffer | Reset (clear) the query buffer and cancel any pending input |
| `\unset <name>` | psql Variable | Remove a psql variable |
| `\lo_unlink <loid>` | Large Object | Delete a large object from the database by OID |
| `\q` | Session | Quit psql |
