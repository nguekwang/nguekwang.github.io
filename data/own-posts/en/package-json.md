---
title: package.json
genre: dev-tools
---

I also want to know about initial value

```json
{
	"name": "Yu Nai's sample project",
	"author": "Yu Nai",
~~~~	"version": "0.0.1",
	"description": "This is sample project.",
	"type": "module",
	"main": "src/main.js",
	"repository": {
		"type": "git",
		"url": "https://github.com/..."
	},
	"private": true,
	"scripts": {
		"dev": "node main.js"
		"start": "npm run dev"
	},
	"dependencies": {
		"vue": "^2.5.2"
	},
	"devDependencies": {
		"webpack-merge": "^4.1.0"
	},
	"optionalDependencies": {
		"sharp": "0.26.3"
	},
	"engines": {
		"node": ">= 6.0.0",
		"npm": ">= 3.0.0"
	},
	"browserslist": {
		"> 1%",
		"last 2versions",
		"not ie <= 8"
	}
}
```

# Fields on publication

### `“name”`

```
   name
       If you plan to publish your package, the most important things in your
       package.json are the name and version fields as they will be required.
       The name and version together form an identifier that is assumed to be
       completely unique. Changes to the package should come along with
       changes to the version. If you don't plan to publish your package, the
       name and version fields are optional.

       The name is what your thing is called.

       Some rules:

       •   The name must be less than or equal to 214 characters. This
           includes the scope for scoped packages.

       •   The names of scoped packages can begin with a dot or an underscore.
           This is not permitted without a scope.

       •   New packages must not have uppercase letters in the name.

       •   The name ends up being part of a URL, an argument on the command
           line, and a folder name. Therefore, the name can't contain any non-
           URL-safe characters.

       Some tips:

       •   Don't use the same name as a core Node module.

       •   Don't put "js" or "node" in the name. It's assumed that it's js,
           since you're writing a package.json file, and you can specify the
           engine using the "engines (engines)" field. (See below.)

       •   The name will probably be passed as an argument to require(), so it
           should be something short, but also reasonably descriptive.

       •   You may want to check the npm registry to see if there's something
           by that name already, before you get too attached to it.
           ⟨https://www.npmjs.com/⟩

       A name can be optionally prefixed by a scope, e.g. @myorg/mypackage.
       See npm help scope for more detail.
```

```json
"name": "Yu Nai's sample project",
```

### `“author”`

```json
"author": "Barney Rubble <b@rubble.com> (http://barnyrubble.tumblr.com/)",
```

### `“verson”`

```json
"version": "x.y.z",
```

```
version
       If you plan to publish your package, the most important things in your
       package.json are the name and version fields as they will be required.
       The name and version together form an identifier that is assumed to be
       completely unique. Changes to the package should come along with
       changes to the version. If you don't plan to publish your package, the
       name and version fields are optional.

       Version must be parseable by node-semver ⟨https://github.com/npm/node-
       semver⟩, which is bundled with npm as a dependency. (npm install semver
       to use it yourself.)
```

### `“description”`

```json
"description": "..."
```

```
description
       Put a description in it. It's a string. This helps people discover your
       package, as it's listed in npm search.
```

### `“repository”`

```
keywords
       Put keywords in it. It's an array of strings. This helps people
       discover your package as it's listed in npm search.
```

### `“homepage”`

```
homepage
       The URL to the project homepage.

       Example:

         "homepage": "https://github.com/owner/project#readme"
```

### `“bugs”`

```
   bugs
       The URL to your project's issue tracker and / or the email address to
       which issues should be reported. These are helpful for people who
       encounter issues with your package.

       It should look like this:

         {
           "bugs": {
             "url": "https://github.com/owner/project/issues",
             "email": "project@hostname.com"
           }
         }

       You can specify either one or both values. If you want to provide only
       a URL, you can specify the value for "bugs" as a simple string instead
       of an object.

       If a URL is provided, it will be used by the npm bugs command.
```

### `“license”`

```
   license
       You should specify a license for your package so that people know how
       they are permitted to use it, and any restrictions you're placing on
       it.

       If you're using a common license such as BSD-2-Clause or MIT, add a
       current SPDX license identifier for the license you're using, like
       this:

         {
           "license" : "BSD-3-Clause"
         }

       You can check the full list of SPDX license IDs
       ⟨https://spdx.org/licenses/⟩. Ideally you should pick one that is OSI
       ⟨https://opensource.org/licenses/⟩ approved.

       If your package is licensed under multiple common licenses, use an SPDX
       license expression syntax version 2.0 string
       ⟨https://spdx.dev/specifications/⟩, like this:

         {
           "license" : "(ISC OR GPL-3.0)"
         }

       If you are using a license that hasn't been assigned an SPDX
       identifier, or if you are using a custom license, use a string value
       like this one:

         {
           "license" : "SEE LICENSE IN <filename>"
         }

       Then include a file named <filename> at the top level of the package.

       Some old packages used license objects or a "licenses" property
       containing an array of license objects:

         // Not valid metadata
         {
           "license" : {
             "type" : "ISC",
             "url" : "https://opensource.org/licenses/ISC"
           }
         }

         // Not valid metadata
         {
           "licenses" : [
             {
               "type": "MIT",
               "url": "https://www.opensource.org/licenses/mit-license.php"
             },
             {
               "type": "Apache-2.0",
               "url": "https://opensource.org/licenses/apache2.0.php"
             }
           ]
         }

       Those styles are now deprecated. Instead, use SPDX expressions, like
       this:

         {
           "license": "ISC"
         }

         {
           "license": "(MIT OR Apache-2.0)"
         }

       Finally, if you do not wish to grant others the right to use a private
       or unpublished package under any terms:

         {
           "license": "UNLICENSED"
         }

       Consider also setting "private": true to prevent accidental
       publication.

   people fields: author, contributors
       The "author" is one person. "contributors" is an array of people. A
       "person" is an object with a "name" field and optionally "url" and
       "email", like this:

         {
           "name" : "Barney Rubble",
           "email" : "b@rubble.com",
           "url" : "http://barnyrubble.tumblr.com/"
         }

       Or you can shorten that all into a single string, and npm will parse it
       for you:

         {
           "author": "Barney Rubble <b@rubble.com> (http://barnyrubble.tumblr.com/)"
         }

       Both email and url are optional either way.

       npm also sets a top-level "maintainers" field with your npm user info.
```

### `“files”`

```
   files
       The optional files field is an array of file patterns that describes
       the entries to be included when your package is installed as a
       dependency. File patterns follow a similar syntax to .gitignore, but
       reversed: including a file, directory, or glob pattern (*, **/*, and
       such) will make it so that file is included in the tarball when it's
       packed. Omitting the field will make it default to ["*"], which means
       it will include all files.

       Some special files and directories are also included or excluded
       regardless of whether they exist in the files array (see below).

       You can also provide a .npmignore file in the root of your package or
       in subdirectories, which will keep files from being included. At the
       root of your package it will not override the "files" field, but in
       subdirectories it will. The .npmignore file works just like a
       .gitignore. If there is a .gitignore file, and .npmignore is missing,
       .gitignore's contents will be used instead.

       Certain files are always included, regardless of settings:

       •   package.json

       •   README

       •   LICENSE / LICENCE

       •   The file in the "main" field

       •   The file(s) in the "bin" field

       README & LICENSE can have any case and extension.

       Some files are always ignored by default:

       •   *.orig

       •   .*.swp

       •   .DS_Store

       •   ._*

       •   .git

       •   .hg

       •   .lock-wscript

       •   .npmrc

       •   .svn

       •   .wafpickle-N

       •   CVS

       •   config.gypi

       •   node_modules

       •   npm-debug.log

       •   package-lock.json (use npm-shrinkwrap.json ⟨/configuring-npm/npm-
           shrinkwrap-json⟩ if you wish it to be published)

       •   pnpm-lock.yaml

       •   yarn.lock

       Most of these ignored files can be included specifically if included in
       the files globs. Exceptions to this are:

       •   .git

       •   .npmrc

       •   node_modules

       •   package-lock.json

       •   pnpm-lock.yaml

       •   yarn.lock

       These can not be included.
```

### `“browser”`

```
browser
       If your module is meant to be used client-side the browser field should
       be used instead of the main field. This is helpful to hint users that
       it might rely on primitives that aren't available in Node.js modules.
       (e.g. window)
```

### `“config”`

```
   config
       A "config" object can be used to set configuration parameters used in
       package scripts that persist across upgrades. For instance, if a
       package had the following:

         {
           "name": "foo",
           "config": {
             "port": "8080"
           }
         }

       It could also have a "start" command that referenced the
       npm_package_config_port environment variable.

```

### `“publicConfig”`

```
   publishConfig
       This is a set of config values that will be used at publish-time. It's
       especially handy if you want to set the tag, registry or access, so
       that you can ensure that a given package is not tagged with "latest",
       published to the global public registry or that a scoped module is
       private by default.

       See npm help config to see the list of config options that can be
       overridden.
```

### `“main”`

```
main
       The main field is a module ID that is the primary entry point to your
       program. That is, if your package is named foo, and a user installs it,
       and then does require("foo"), then your main module's exports object
       will be returned.

       This should be a module relative to the root of your package folder.

       For most modules, it makes the most sense to have a main script and
       often not much else.

       If main is not set, it defaults to index.js in the package's root
       folder.
```

### `“bin”`

```
bin
       A lot of packages have one or more executable files that they'd like to
       install into the PATH. npm makes this pretty easy (in fact, it uses
       this feature to install the "npm" executable.)

       To use this, supply a bin field in your package.json which is a map of
       command name to local file name. When this package is installed
       globally, that file will be either linked inside the global bins
       directory or a cmd (Windows Command File) will be created which
       executes the specified file in the bin field, so it is available to run
       by name or name.cmd (on Windows PowerShell). When this package is
       installed as a dependency in another package, the file will be linked
       where it will be available to that package either directly by npm exec
       or by name in other scripts when invoking them via npm run-script.

       For example, myapp could have this:

         {
           "bin": {
             "myapp": "bin/cli.js"
           }
         }

       So, when you install myapp, in case of unix-like OS it'll create a
       symlink from the cli.js script to /usr/local/bin/myapp and in case of
       windows it will create a cmd file usually at
       C:\Users\{Username}\AppData\Roaming\npm\myapp.cmd which runs the cli.js
       script.

       If you have a single executable, and its name should be the name of the
       package, then you can just supply it as a string. For example:

         {
           "name": "my-program",
           "version": "1.2.5",
           "bin": "path/to/program"
         }

       would be the same as this:

         {
           "name": "my-program",
           "version": "1.2.5",
           "bin": {
             "my-program": "path/to/program"
           }
         }

       Please make sure that your file(s) referenced in bin starts with
       #!/usr/bin/env node, otherwise the scripts are started without the node
       executable!

       Note that you can also set the executable files using directories.bin
       (directories.bin).

       See folders ⟨/configuring-npm/folders#executables⟩ for more info on
       executables.
```

### `“funding”`

```
funding
       You can specify an object containing a URL that provides up-to-date
       information about ways to help fund development of your package, a
       string URL, or an array of objects and string URLs:

         {
           "funding": {
             "type" : "individual",
             "url" : "http://example.com/donate"
           }
         }

         {
           "funding": {
             "type" : "patreon",
             "url" : "https://www.patreon.com/my-account"
           }
         }

         {
           "funding": "http://example.com/donate"
         }

         {
           "funding": [
             {
               "type" : "individual",
               "url" : "http://example.com/donate"
             },
             "http://example.com/donateAlso",
             {
               "type" : "patreon",
               "url" : "https://www.patreon.com/my-account"
             }
           ]
         }

       Users can use the npm fund subcommand to list the funding URLs of all
       dependencies of their project, direct and indirect. A shortcut to visit
       each funding URL is also available when providing the project name such
       as: npm fund <projectname> (when there are multiple URLs, the first one
       will be visited)
```

### `“man”`

```
   man
       Specify either a single file or an array of filenames to put in place
       for the man program to find.

       If only a single file is provided, then it's installed such that it is
       the result from man <pkgname>, regardless of its actual filename. For
       example:

         {
           "name": "foo",
           "version": "1.2.3",
           "description": "A packaged foo fooer for fooing foos",
           "main": "foo.js",
           "man": "./man/doc.1"
         }

       would link the ./man/doc.1 file in such that it is the target for man
       foo

       If the filename doesn't start with the package name, then it's
       prefixed. So, this:

         {
           "name": "foo",
           "version": "1.2.3",
           "description": "A packaged foo fooer for fooing foos",
           "main": "foo.js",
           "man": [
             "./man/foo.1",
             "./man/bar.1"
           ]
         }

       will create files to do man foo and man foo-bar.

       Man files must end with a number, and optionally a .gz suffix if they
       are compressed. The number dictates which man section the file is
       installed into.

         {
           "name": "foo",
           "version": "1.2.3",
           "description": "A packaged foo fooer for fooing foos",
           "main": "foo.js",
           "man": [
             "./man/foo.1",
             "./man/foo.2"
           ]
         }

       will create entries for man foo and man 2 foo

```

### `“directories”`

### `“directories.bin”`

### `“directories.man”`

```
   directories
       The CommonJS Packages ⟨http://wiki.commonjs.org/wiki/Packages/1.0⟩ spec
       details a few ways that you can indicate the structure of your package
       using a directories object. If you look at npm's package.json
       ⟨https://registry.npmjs.org/npm/latest⟩, you'll see that it has
       directories for doc, lib, and man.

       In the future, this information may be used in other creative ways.

   directories.bin
       If you specify a bin directory in directories.bin, all the files in
       that folder will be added.

       Because of the way the bin directive works, specifying both a bin path
       and setting directories.bin is an error. If you want to specify
       individual files, use bin, and for all the files in an existing bin
       directory, use directories.bin.

   directories.man
       A folder that is full of man pages. Sugar to generate a "man" array by
       walking the folder.
```

### `“repogitory”`

```
repository
   Specify the place where your code lives. This is helpful for people who
   want to contribute. If the git repo is on GitHub, then the npm repo
   command will be able to find you.

   Do it like this:

     {
       "repository": {
         "type": "git",
         "url": "git+https://github.com/npm/cli.git"
       }
     }

   The URL should be a publicly available (perhaps read-only) URL that can
   be handed directly to a VCS program without any modification. It should
   not be a URL to an html project page that you put in your browser. It's
   for computers.

   For GitHub, GitHub gist, Bitbucket, or GitLab repositories you can use
   the same shortcut syntax you use for npm install:

     {
       "repository": "npm/npm",

       "repository": "github:user/repo",

       "repository": "gist:11081aaa281",

       "repository": "bitbucket:user/repo",

       "repository": "gitlab:user/repo"
     }

   If the package.json for your package is not in the root directory (for
   example if it is part of a monorepo), you can specify the directory in
   which it lives:

     {
       "repository": {
         "type": "git",
         "url": "git+https://github.com/npm/cli.git",
         "directory": "workspaces/libnpmpublish"
       }
     }

```

```json
"repository": {
	"type": "[hg|svn|git]",
	"url": "https://..."
},
```

- Version control system other than git
    1. **Mercurial (hg)**:
        
        ```json
        "repository": {
          "type": "hg",
          "url": "https://example.com/repo"
        }
        
        ```
        
    2. **Subversion (svn)**:
        
        ```json
        "repository": {
          "type": "svn",
          "url": "https://example.com/repo"
        }
        
        ```
        
    3. **GitHub** (specific URL format):
        
        ```json
        "repository": {
          "type": "git",
          "url": "git@github.com:username/repo.git"
        }
        
        ```
        
    4. **Bitbucket** (also using git):
        
        ```json
        "repository": {
          "type": "git",
          "url": "https://username@bitbucket.org/username/repo.git"
        }
        
        ```
        
    5. **GitLab** (using git):
        
        ```json
        "repository": {
          "type": "git",
          "url": "https://gitlab.com/username/repo.git"
        }
        
        ```
        

```json
PACKAGE.JSON(5)                                                PACKAGE.JSON(5)

NAME
       package.json - Specifics of npm's package.json handling

   Description
       This document is all you need to know about what's required in your
       package.json file. It must be actual JSON, not just a JavaScript object
       literal.

       A lot of the behavior described in this document is affected by the
       config settings described in npm help config.

   DEFAULT VALUES
       npm will default some values based on package contents.

       •   "scripts": {"start": "node server.js"}

       If there is a server.js file in the root of your package, then npm will
       default the start command to node server.js.

       •   "scripts":{"install": "node-gyp rebuild"}

       If there is a binding.gyp file in the root of your package and you have
       not defined an install or preinstall script, npm will default the
       install command to compile using node-gyp.

       •   "contributors": [...]

       If there is an AUTHORS file in the root of your package, npm will treat
       each line as a Name <email> (url) format, where email and url are
       optional. Lines which start with a # or are blank, will be ignored.

   SEE ALSO

       •   semver ⟨https://github.com/npm/node-semver#versions⟩

       •   npm help workspaces

       •   npm help init

       •   npm help version

       •   npm help config

       •   npm help help

       •   npm help install

       •   npm help publish

       •   npm help uninstall

NPM@10.8.2                         July 2024                   PACKAGE.JSON(5)
```

### `“private”`

```
private
   If you set "private": true in your package.json, then npm will refuse
   to publish it.

   This is a way to prevent accidental publication of private
   repositories. If you would like to ensure that a given package is only
   ever published to a specific registry (for example, an internal
   registry), then use the publishConfig dictionary described below to
   override the registry config param at publish-time.
```

```json
"private": [true|false],
```

### `“main”`

```json
"main": "src/main.js",
```

外部からパッケージを使う時のエントリーポイント。パッケージが読み込まれた時、このファイルをまず最初に実行する。

### `“dependencies”`

```json
"dependencies": {
	"myDependency": "x.y.z",
}
```

```
   dependencies
       Dependencies are specified in a simple object that maps a package name
       to a version range. The version range is a string which has one or more
       space-separated descriptors. Dependencies can also be identified with a
       tarball or git URL.

       Please do not put test harnesses or transpilers or other "development"
       time tools in your dependencies object. See devDependencies, below.

       See semver ⟨https://github.com/npm/node-semver#versions⟩ for more
       details about specifying version ranges.

       •   version Must match version exactly

       •   >version Must be greater than version

       •   >=version etc

       •   <version

       •   <=version

       •   ~version "Approximately equivalent to version" See semver
           ⟨https://github.com/npm/node-semver#versions⟩

       •   ^version "Compatible with version" See semver
           ⟨https://github.com/npm/node-semver#versions⟩

       •   1.2.x 1.2.0, 1.2.1, etc., but not 1.3.0

       •   http://... See 'URLs as Dependencies' below

       •   * Matches any version

       •   "" (just an empty string) Same as *

       •   version1 - version2 Same as >=version1 <=version2.

       •   range1 || range2 Passes if either range1 or range2 are satisfied.

       •   git... See 'Git URLs as Dependencies' below

       •   user/repo See 'GitHub URLs' below

       •   tag A specific version tagged and published as tag See npm help
           dist-tag

       •   path/path/path See Local Paths (Local Paths) below

       For example, these are all valid:

         {
           "dependencies": {
             "foo": "1.0.0 - 2.9999.9999",
             "bar": ">=1.0.2 <2.1.2",
             "baz": ">1.0.2 <=2.3.4",
             "boo": "2.0.1",
             "qux": "<1.0.0 || >=2.3.1 <2.4.5 || >=2.5.2 <3.0.0",
             "asd": "http://asdf.com/asdf.tar.gz",
             "til": "~1.2",
             "elf": "~1.2.3",
             "two": "2.x",
             "thr": "3.3.x",
             "lat": "latest",
             "dyl": "file:../dyl"
           }
         }

   URLs as Dependencies
       You may specify a tarball URL in place of a version range.

       This tarball will be downloaded and installed locally to your package
       at install time.

   Git URLs as Dependencies
       Git URLs are of the form:

         <protocol>://[<user>[:<password>]@]<hostname>[:<port>][:][/]<path>[#<commit-ish> | #semver:<semver>]

       <protocol> is one of git, git+ssh, git+http, git+https, or git+file.

       If #<commit-ish> is provided, it will be used to clone exactly that
       commit. If the commit-ish has the format #semver:<semver>, <semver> can
       be any valid semver range or exact version, and npm will look for any
       tags or refs matching that range in the remote repository, much as it
       would for a registry dependency. If neither #<commit-ish> or
       #semver:<semver> is specified, then the default branch is used.

       Examples:

         git+ssh://git@github.com:npm/cli.git#v1.0.27
         git+ssh://git@github.com:npm/cli#semver:^5.0
         git+https://isaacs@github.com/npm/cli.git
         git://github.com/npm/cli.git#v1.0.27

       When installing from a git repository, the presence of certain fields
       in the package.json will cause npm to believe it needs to perform a
       build. To do so your repository will be cloned into a temporary
       directory, all of its deps installed, relevant scripts run, and the
       resulting directory packed and installed.

       This flow will occur if your git dependency uses workspaces, or if any
       of the following scripts are present:

       •   build

       •   prepare

       •   prepack

       •   preinstall

       •   install

       •   postinstall

       If your git repository includes pre-built artifacts, you will likely
       want to make sure that none of the above scripts are defined, or your
       dependency will be rebuilt for every installation.

   GitHub URLs
       As of version 1.1.65, you can refer to GitHub URLs as just "foo":
       "user/foo-project". Just as with git URLs, a commit-ish suffix can be
       included. For example:

         {
           "name": "foo",
           "version": "0.0.0",
           "dependencies": {
             "express": "expressjs/express",
             "mocha": "mochajs/mocha#4727d357ea",
             "module": "user/repo#feature\/branch"
           }
         }

   Local Paths
       As of version 2.0.0 you can provide a path to a local directory that
       contains a package. Local paths can be saved using npm install -S or
       npm install --save, using any of these forms:

         ~/foo/bar
         /foo/bar

       in which case they will be normalized to a relative path and added to
       your package.json. For example:

         {
           "name": "baz",
           "dependencies": {
             "bar": "file:../foo/bar"
           }
         }

       This feature is helpful for local offline development and creating
       tests that require npm installing where you don't want to hit an
       external server, but should not be used when publishing your package to
       the public registry.

       note: Packages linked by local path will not have their own
       dependencies installed when npm install is ran in this case. You must
       run npm install from inside the local path itself.
```

### `"devDependencies"`

```json
"devDependencies": {
	"webpack-merge": "^4.1.0"
},
```

パッケージ開発に必要な依存パッケージを記述する。

### `“os”`

```
   os
       You can specify which operating systems your module will run on:

         {
           "os": [
             "darwin",
             "linux"
           ]
         }

       You can also block instead of allowing operating systems, just prepend
       the blocked os with a '!':

         {
           "os": [
             "!win32"
           ]
         }

       The host operating system is determined by process.platform

       It is allowed to both block and allow an item, although there isn't any
       good reason to do this.
```

### `“cpu”`

```
   cpu
       If your code only runs on certain cpu architectures, you can specify
       which ones.

         {
           "cpu": [
             "x64",
             "ia32"
           ]
         }

       Like the os option, you can also block architectures:

         {
           "cpu": [
             "!arm",
             "!mips"
           ]
         }

       The host architecture is determined by process.arch
```

# Fields on execution

実行時に使うフィールド(type, scripts, dependencies, devDependencies, optionalDependencies, peerDependencies, peerDependenciesMeta, bundleDependencies, workspaces, engines, override, browserslist)は [package-json-execution.md](../package-json-execution/) を参照。
