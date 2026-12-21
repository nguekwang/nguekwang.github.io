---
title: npm help config
genre: dev-tools
---

- `npm help config`
    
    ```bash
    Unknown locale, assuming C
    NPM-CONFIG(1)                                                    NPM-CONFIG(1)
    
    NAME
           npm-config - Manage the npm configuration files
    
       Synopsis
             npm config set <key>=<value> [<key>=<value> ...]
             npm config get [<key> [<key> ...]]
             npm config delete <key> [<key> ...]
             npm config list [--json]
             npm config edit
             npm config fix
    
             alias: c
    
           Note: This command is unaware of workspaces.
    
       Description
           npm gets its config settings from the command line, environment
           variables, npmrc files, and in some cases, the package.json file.
    
           See npm help npmrc for more information about the npmrc files.
    
           See npm help config for a more thorough explanation of the mechanisms
           involved, and a full list of config options available.
    
           The npm config command can be used to update and edit the contents of
           the user and global npmrc files.
    
       Sub-commands
           Config supports the following sub-commands:
    
       set
             npm config set key=value [key=value...]
             npm set key=value [key=value...]
    
           Sets each of the config keys to the value provided. Modifies the user
           configuration file unless location⟨/commands/npm-config#location⟩ is
           passed.
    
           If value is omitted, the key will be removed from your config file
           entirely.
    
           Note: for backwards compatibility, npm config set key value is
           supported as an alias for npm config set key=value.
    
       get
             npm config get [key ...]
             npm get [key ...]
    
           Echo the config value(s) to stdout.
    
           If multiple keys are provided, then the values will be prefixed with
           the key names.
    
           If no keys are provided, then this command behaves the same as npm
           config list.
    
       list
             npm config list
    
           Show all the config settings. Use -l to also show defaults. Use --json
           to show the settings in json format.
    
       delete
             npm config delete key [key ...]
    
           Deletes the specified keys from all configuration files.
    
       edit
             npm config edit
    
           Opens the config file in an editor. Use the --global flag to edit the
           global config.
    
       fix
             npm config fix
    
           Attempts to repair invalid configuration items. Usually this means
           attaching authentication config (i.e. _auth, _authToken) to the
           configured registry.
    
       Configuration
       json
    
           •   Default: false
    
           •   Type: Boolean
    
           Whether or not to output JSON data, rather than the normal output.
    
           •   In npm pkg set it enables parsing set values with JSON.parse()
               before saving them to your package.json.
    
           Not supported by all npm commands.
    
       global
    
           •   Default: false
    
           •   Type: Boolean
    
           Operates in "global" mode, so that packages are installed into the
           prefix folder instead of the current working directory. See npm help
           folders for more on the differences in behavior.
    
           •   packages are installed into the {prefix}/lib/node_modules folder,
               instead of the current working directory.
    
           •   bin files are linked to {prefix}/bin
    
           •   man pages are linked to {prefix}/share/man
    
       editor
    
           •   Default: The EDITOR or VISUAL environment variables, or
               '%SYSTEMROOT%\notepad.exe' on Windows, or 'vi' on Unix systems
    
           •   Type: String
    
           The command to run for npm edit and npm config edit.
    
       location
    
           •   Default: "user" unless --global is passed, which will also set this
               value to "global"
    
           •   Type: "global", "user", or "project"
    
           When passed to npm config this refers to which config file to use.
    
           When set to "global" mode, packages are installed into the prefix
           folder instead of the current working directory. See npm help folders
           for more on the differences in behavior.
    
           •   packages are installed into the {prefix}/lib/node_modules folder,
               instead of the current working directory.
    
           •   bin files are linked to {prefix}/bin
    
           •   man pages are linked to {prefix}/share/man
    
       long
    
           •   Default: false
    
           •   Type: Boolean
    
           Show extended information in ls, search, and help-search.
    
       See Also
    
           •   npm help folders
    
           •   npm help config
    
           •   package.json ⟨/configuring-npm/package-json⟩
    
           •   npm help npmrc
    
           •   npm help npm
    
    NPM@10.8.2                         July 2024                     NPM-CONFIG(1)
    ```
    
- `npm help 7 config`
    
    ```bash
    npm help config > config_help.txt
    ```
    
    出力は上の `npm help config` と同じ内容(重ね打ちの太字・下線の表示だけが異なる)のため省略。
    
- All commands
    
    ```
    npm --help
    npm <command>
    
    Usage:
    
    npm install        install all the dependencies in your project
    npm install <foo>  add the <foo> dependency to your project
    npm test           run this project's tests
    npm run <foo>      run the script named <foo>
    npm <command> -h   quick help on <command>
    npm -l             display usage info for all commands
    npm help <term>    search for help on <term>
    npm help npm       more involved overview
    
    All commands:
    
        access, adduser, audit, bugs, cache, ci, completion,
        config, dedupe, deprecate, diff, dist-tag, docs, doctor,
        edit, exec, explain, explore, find-dupes, fund, get, help,
        help-search, hook, init, install, install-ci-test,
        install-test, link, ll, login, logout, ls, org, outdated,
        owner, pack, ping, pkg, prefix, profile, prune, publish,
        query, rebuild, repo, restart, root, run-script, sbom,
        search, set, shrinkwrap, star, stars, start, stop, team,
        test, token, uninstall, unpublish, unstar, update, version,
        view, whoami
    
    Specify configs in the ini-formatted file:
        /Users/yunaimatsu/.npmrc
    or on the command line via: npm <command> --key=value
    
    More configuration info: npm help config
    Configuration fields: npm help 7 config
    
    npm@10.8.2 /usr/local/lib/node_modules/npm
    ```
