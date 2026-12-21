---
title: 'package.json: fields on execution'
genre: dev-tools
---

[package-json.md](../package-json/) の続き。

# Fields on execution

### `“type”`

```json
"type": "module",
```

```json
"type": "commonjs",
```

### `“scripts”`

```json
"scripts": {
	"dev": "node sample.js",
	"start": "npm run dev"
}
```

```
 scripts
     The "scripts" property is a dictionary containing script commands that
     are run at various times in the lifecycle of your package. The key is
     the lifecycle event, and the value is the command to run at that point.

     See npm help scripts to find out more about writing package scripts.
```

---

development and production environments

### `“dependencies”`

`x.y.z`

|  | Version | Change content |  | Backward compatibility |  |
| --- | --- | --- | --- | --- | --- |
| **`x`** | **Major version** | Major changes |  | not guaranteed | `y`.`z` will be reset to `0` |
| **`y`**  | **Minor version** | New function | `~`: 最新の`y` | guaranteed | `z` will be reset to `0` |
| **`z`** | **Patch version** | Bug fix | `^`: 最新の`z` |  |  |
- How to designate the version
    
    ```json
    "dependencies": {
    	"
    }
    ```
    

### `“devDependencies”`

```
   devDependencies
       If someone is planning on downloading and using your module in their
       program, then they probably don't want or need to download and build
       the external test or documentation framework that you use.

       In this case, it's best to map these additional items in a
       devDependencies object.

       These things will be installed when doing npm link or npm install from
       the root of a package, and can be managed like any other npm
       configuration param. See npm help config for more on the topic.

       For build steps that are not platform-specific, such as compiling
       CoffeeScript or other languages to JavaScript, use the prepare script
       to do this, and make the required package a devDependency.

       For example:

         {
           "name": "ethopia-waza",
           "description": "a delightfully fruity coffee varietal",
           "version": "1.2.3",
           "devDependencies": {
             "coffee-script": "~1.6.3"
           },
           "scripts": {
             "prepare": "coffee -o lib/ -c src/waza.coffee"
           },
           "main": "lib/waza.js"
         }

       The prepare script will be run before publishing, so that users can
       consume the functionality without requiring them to compile it
       themselves. In dev mode (ie, locally running npm install), it'll run
       this script as well, so that you can test it easily.

```

### `“optionalDependencies”`

```
   optionalDependencies
       If a dependency can be used, but you would like npm to proceed if it
       cannot be found or fails to install, then you may put it in the
       optionalDependencies object. This is a map of package name to version
       or URL, just like the dependencies object. The difference is that build
       failures do not cause installation to fail. Running npm install
       --omit=optional will prevent these dependencies from being installed.

       It is still your program's responsibility to handle the lack of the
       dependency. For example, something like this:

         try {
           var foo = require('foo')
           var fooVersion = require('foo/package.json').version
         } catch (er) {
           foo = null
         }
         if ( notGoodFooVersion(fooVersion) ) {
           foo = null
         }

         // .. then later in your program ..

         if (foo) {
           foo.doFooThings()
         }

       Entries in optionalDependencies will override entries of the same name
       in dependencies, so it's usually best to only put in one place.

```

### `“peerDependencies”`

```
   peerDependencies
       In some cases, you want to express the compatibility of your package
       with a host tool or library, while not necessarily doing a require of
       this host. This is usually referred to as a plugin. Notably, your
       module may be exposing a specific interface, expected and specified by
       the host documentation.

       For example:

         {
           "name": "tea-latte",
           "version": "1.3.5",
           "peerDependencies": {
             "tea": "2.x"
           }
         }

       This ensures your package tea-latte can be installed along with the
       second major version of the host package tea only. npm install tea-
       latte could possibly yield the following dependency graph:

         ├── tea-latte@1.3.5
         └── tea@2.2.0

       In npm versions 3 through 6, peerDependencies were not automatically
       installed, and would raise a warning if an invalid version of the peer
       dependency was found in the tree. As of npm v7, peerDependencies are
       installed by default.

       Trying to install another plugin with a conflicting requirement may
       cause an error if the tree cannot be resolved correctly. For this
       reason, make sure your plugin requirement is as broad as possible, and
       not to lock it down to specific patch versions.

       Assuming the host complies with semver ⟨https://semver.org/⟩, only
       changes in the host package's major version will break your plugin.
       Thus, if you've worked with every 1.x version of the host package, use
       "^1.0" or "1.x" to express this. If you depend on features introduced
       in 1.5.2, use "^1.5.2".
```

### `“peerDependenciesMeta”`

```

```

   peerDependenciesMeta
       The peerDependenciesMeta field serves to provide npm more information
       on how your peer dependencies are to be used. Specifically, it allows
       peer dependencies to be marked as optional. Npm will not automatically
       install optional peer dependencies. This allows you to integrate and
       interact with a variety of host packages without requiring all of them
       to be installed.

       For example:

         {
           "name": "tea-latte",
           "version": "1.3.5",
           "peerDependencies": {
             "tea": "2.x",
             "soy-milk": "1.2"
           },
           "peerDependenciesMeta": {
             "soy-milk": {
               "optional": true
             }
           }
         }

### `“bundleDependencies”`

```
   bundleDependencies
       This defines an array of package names that will be bundled when
       publishing the package.

       In cases where you need to preserve npm packages locally or have them
       available through a single file download, you can bundle the packages
       in a tarball file by specifying the package names in the
       bundleDependencies array and executing npm pack.

       For example:

       If we define a package.json like this:

         {
           "name": "awesome-web-framework",
           "version": "1.0.0",
           "bundleDependencies": [
             "renderized",
             "super-streams"
           ]
         }

       we can obtain awesome-web-framework-1.0.0.tgz file by running npm pack.
       This file contains the dependencies renderized and super-streams which
       can be installed in a new project by executing npm install awesome-web-
       framework-1.0.0.tgz. Note that the package names do not include any
       versions, as that information is specified in dependencies.

       If this is spelled "bundledDependencies", then that is also honored.

       Alternatively, "bundleDependencies" can be defined as a boolean value.
       A value of true will bundle all dependencies, a value of false will
       bundle none.
```

### `“workspaces”`

```
   workspaces
       The optional workspaces field is an array of file patterns that
       describes locations within the local file system that the install
       client should look up to find each npm help workspace that needs to be
       symlinked to the top level node_modules folder.

       It can describe either the direct paths of the folders to be used as
       workspaces or it can define globs that will resolve to these same
       folders.

       In the following example, all folders located inside the folder
       ./packages will be treated as workspaces as long as they have valid
       package.json files inside them:

         {
           "name": "workspace-example",
           "workspaces": [
             "./packages/*"
           ]
         }

       See npm help workspaces for more examples.
```

---

### `“engines”`

```
   engines
       You can specify the version of node that your stuff works on:

         {
           "engines": {
             "node": ">=0.10.3 <15"
           }
         }

       And, like with dependencies, if you don't specify the version (or if
       you specify "*" as the version), then any version of node will do.

       You can also use the "engines" field to specify which versions of npm
       are capable of properly installing your program. For example:

         {
           "engines": {
             "npm": "~1.0.20"
           }
         }

       Unless the user has set the engine-strict config ⟨/using-
       npm/config#engine-strict⟩ flag, this field is advisory only and will
       only produce warnings when your package is installed as a dependency.

```

### `“override”`

```
   overrides
       If you need to make specific changes to dependencies of your
       dependencies, for example replacing the version of a dependency with a
       known security issue, replacing an existing dependency with a fork, or
       making sure that the same version of a package is used everywhere, then
       you may add an override.

       Overrides provide a way to replace a package in your dependency tree
       with another version, or another package entirely. These changes can be
       scoped as specific or as vague as desired.

       Overrides are only considered in the root package.json file for a
       project. Overrides in installed dependencies (including npm help
       workspaces) are not considered in dependency tree resolution. Published
       packages may dictate their resolutions by pinning dependencies or using
       an npm-shrinkwrap.json ⟨/configuring-npm/npm-shrinkwrap-json⟩ file.

       To make sure the package foo is always installed as version 1.0.0 no
       matter what version your dependencies rely on:

         {
           "overrides": {
             "foo": "1.0.0"
           }
         }

       The above is a short hand notation, the full object form can be used to
       allow overriding a package itself as well as a child of the package.
       This will cause foo to always be 1.0.0 while also making bar at any
       depth beyond foo also 1.0.0:

         {
           "overrides": {
             "foo": {
               ".": "1.0.0",
               "bar": "1.0.0"
             }
           }
         }

       To only override foo to be 1.0.0 when it's a child (or grandchild, or
       great grandchild, etc) of the package bar:

         {
           "overrides": {
             "bar": {
               "foo": "1.0.0"
             }
           }
         }

       Keys can be nested to any arbitrary length. To override foo only when
       it's a child of bar and only when bar is a child of baz:

         {
           "overrides": {
             "baz": {
               "bar": {
                 "foo": "1.0.0"
               }
             }
           }
         }

       The key of an override can also include a version, or range of
       versions. To override foo to 1.0.0, but only when it's a child of
       bar@2.0.0:

         {
           "overrides": {
             "bar@2.0.0": {
               "foo": "1.0.0"
             }
           }
         }

       You may not set an override for a package that you directly depend on
       unless both the dependency and the override itself share the exact same
       spec. To make this limitation easier to deal with, overrides may also
       be defined as a reference to a spec for a direct dependency by
       prefixing the name of the package you wish the version to match with a
       $.

         {
           "dependencies": {
             "foo": "^1.0.0"
           },
           "overrides": {
             // BAD, will throw an EOVERRIDE error
             // "foo": "^2.0.0"
             // GOOD, specs match so override is allowed
             // "foo": "^1.0.0"
             // BEST, the override is defined as a reference to the dependency
             "foo": "$foo",
             // the referenced package does not need to match the overridden one
             "bar": "$foo"
           }
         }
```

### `“browserslist”`

Mainly used when it builds production code.

- Module bandler
    
    [Browserslist](https://github.com/browserslist)
    
    - Webpack
        
        サポート対象のブラウザの設定があればそのブラウザで動作するように後方互換のコードを自動的に注入。CSSのコードに後方互換を持たせるAutoprefixerなどもこの設定。
        
- Examples of `package.json`
    
    [https://github.com/makeplane/plane/blob/preview/package.json](https://github.com/makeplane/plane/blob/preview/package.json)
    
    [https://github.com/jitsi/jitsi-meet/blob/master/package.json](https://github.com/jitsi/jitsi-meet/blob/master/package.json)
    
    [https://github.com/AppFlowy-IO/AppFlowy-Website/blob/main/package.json](https://github.com/AppFlowy-IO/AppFlowy-Website/blob/main/package.json)
    
- [package.json](https://docs.npmjs.com/cli/v10/configuring-npm/package-json)
