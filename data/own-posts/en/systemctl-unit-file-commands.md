---
title: 'systemctl: unit file commands'
genre: linux
---

[systemctl-unit-commands.md](../systemctl-unit-commands/) の続き。

2. Unit File Commands
     list-unit-files [PATTERN...]
         List  unit files installed on the system, in combination with their enablement state
         (as reported by is-enabled). If one or more PATTERNs are specified, only unit  files
         whose  name  matches one of them are shown (patterns matching unit file system paths
         are not supported).

         Unlike list-units this command will list template units in  addition  to  explicitly
         instantiated units.

        - enableしたら、PCを起動した時に自動で起動される。
        - disableしたら、その対象から除外する。

     enable UNIT..., enable PATH...
     disable UNIT...
     reenable UNIT...
         Enable  one  or more units or unit instances.
         Create a set of symlinks, as encoded in the [Install] sections of the indicated unit files.

         Disables one or more units.
         Removes all symlinks to the unit files backing the specified units from the unit configuration directory.
           Undoes any changes made by enable or link.

         Reenable one or more units, as specified on the command line.
         This is a  combination of  disable  and  enable  and is useful to reset the symlinks a unit file is enabled with to the defaults configured in its [Install] section.

         After  the  symlinks have been created, the system manager configuration is reloaded (in a way equivalent to  daemon-reload),
         in  order  to ensure the changes are taken into account immediately. Note that this does not have the effect of also starting any of the units being enabled.
         If this is desired, combine this command with the --now switch, or  invoke  start with appropriate arguments later. Note that in case of unit instance enablement (i.e. enablement of units of the form foo@bar.service), symlinks named  the same  as  instances  are  created  in the unit configuration directory, however they point to the single template unit file they are instantiated from.

         This command expects either valid unit names (in which case various unit file directories are automatically searched for unit files with  appropriate  names),  or  absolute paths to unit files (in which case these files are read directly). If a specified unit file is located outside of the usual unit file directories, an additional
         symlink is created, linking it into the unit configuration path, thus ensuring it is
         found  when  requested  by  commands such as start. The file system where the linked
         unit files are located must be accessible when systemd is started (e.g. anything un‐
         derneath /home/ or /var/ is not allowed, unless those directories are located on the
         root file system).

         This command will print the file system operations executed. This output may be sup‐
         pressed by passing --quiet.

         Note that this operation creates only the symlinks suggested in the  [Install]  sec‐
         tion  of the unit files. While this command is the recommended way to manipulate the
         unit configuration directory, the administrator is free to make  additional  changes
         manually  by placing or removing symlinks below this directory. This is particularly
         useful to create configurations that deviate from the  suggested  default  installa‐
         tion.  In  this case, the administrator must make sure to invoke daemon-reload manu‐
         ally as necessary, in order to ensure the changes are taken into account.

         When using this operation on units without install information, a warning  about  it
         is shown.  --no-warn can be used to suppress the warning.

         Enabling  units  should not be confused with starting (activating) units, as done by
         the start command. Enabling and starting units is orthogonal: units may  be  enabled
         without  being  started and started without being enabled. Enabling simply hooks the
         unit into various suggested places (for example, so that the unit  is  automatically
         started on boot or when a particular kind of hardware is plugged in). Starting actu‐
         ally  spawns  the daemon process (in case of service units), or binds the socket (in
         case of socket units), and so on.

         Depending on whether --system, --user, --runtime, or --global is specified, this en‐
         ables the unit for the system, for the calling user only, for only this boot of  the
         system,  or  for all future logins of all users. Note that in the last case, no sys‐
         temd daemon configuration is reloaded.

         Using enable on masked units is not supported and results in an error.

         ---

          Note that this removes all symlinks to matching unit  files,
         including  manually  created symlinks, and not just those actually created by enable
         or link. Note that while disable undoes the effect of enable, the two  commands  are
         otherwise not symmetric, as disable may remove more symlinks than a prior enable in‐
         vocation of the same unit created.

         This command expects valid unit names only, it does not accept paths to unit files.

         In  addition  to  the  units specified as arguments, all units are disabled that are
         listed in the Also= setting contained in the [Install] section of any  of  the  unit
         files being operated on.

         This  command  implicitly  reloads the system manager configuration after completing
         the operation. Note that this command does not implicitly stop the  units  that  are
         being  disabled.  If  this  is  desired,  either combine this command with the --now
         switch, or invoke the stop command with appropriate arguments later.

         This command will print information about the file system  operations  (symlink  re‐
         movals) executed. This output may be suppressed by passing --quiet.

         If  a  unit  gets disabled but its triggering units are still active, a warning con‐
         taining the names of the triggering units is shown.  --no-warn can be used  to  sup‐
         press the warning.

         When  this  command  is used with --user, the units being operated on might still be
         enabled in global scope, and thus get started automatically even after a  successful
         disablement  in  user scope. In this case, a warning about it is shown, which can be
         suppressed using --no-warn.

         This command honors --system, --user, --runtime, --global and --no-warn in a similar
         way as enable.

         ---

         This  command  expects a unit name only, it does not accept paths to unit files.

         This  command  implicitly  reloads the system manager configuration after completing
         the operation. Note that this command does not implicitly restart the units that are
         being disabled. If this is desired, either  combine  this  command  with  the  --now
         switch, or invoke the try-restart command with appropriate arguments later.

     preset UNIT...
         Reset the enable/disable status of one or more unit files, as specified on the command line, to the defaults configured in the preset policy files. This has the  same effect as disable or enable, depending how the unit is listed in the preset files.

         Use  --preset-mode=  to control whether units shall be enabled and disabled, or only
         enabled, or only disabled.

         If the unit carries no install information, it will be silently ignored by this com‐
         mand.  UNIT must be the real unit name, any alias names are ignored silently.

         For more information on the preset policy format, see systemd.preset(5).

     preset-all
         Resets all installed unit files to the defaults configured in the preset policy file
         (see above).

         Use --preset-mode= to control whether units shall be enabled and disabled,  or  only
         enabled, or only disabled.

     is-enabled UNIT...
         Checks whether any of the specified unit files are enabled (as with enable). Returns
         an exit code of 0 if at least one is enabled, non-zero otherwise. Prints the current
         enable  status  (see table). To suppress this output, use --quiet. To show installa‐
         tion targets, use --full.

         Table 3.  is-enabled output
         ┌───────────────────┬─────────────────────────┬───────────┐
         │ Name              │ Description             │ Exit Code │
         ├───────────────────┼─────────────────────────┼───────────┤
         │ "enabled"         │ Enabled  via   .wants/, │           │
         ├───────────────────┤ .requires/   or  Alias= │           │
         │ "enabled-runtime" │ symlinks   (permanently │ 0         │
         │                   │ in    /etc/systemd/sys‐ │           │
         │                   │ tem/, or transiently in │           │
         │                   │ /run/systemd/system/).  │           │
         ├───────────────────┼─────────────────────────┼───────────┤
         │ "linked"          │ Made available  through │           │
         ├───────────────────┤ one or more symlinks to │           │
         │ "linked-runtime"  │ the  unit  file (perma‐ │           │
         │                   │ nently   in   /etc/sys‐ │           │
         │                   │ temd/system/  or  tran‐ │           │
         │                   │ siently  in   /run/sys‐ │ > 0       │
         │                   │ temd/system/),     even │           │
         │                   │ though  the  unit  file │           │
         │                   │ might reside outside of │           │
         │                   │ the  unit  file  search │           │
         │                   │ path.                   │           │
         ├───────────────────┼─────────────────────────┼───────────┤
         │ "alias"           │ The name  is  an  alias │ 0         │
         │                   │ (symlink   to   another │           │
         │                   │ unit file).             │           │
         ├───────────────────┼─────────────────────────┼───────────┤
         │ "masked"          │ Completely disabled, so │           │
         ├───────────────────┤ that any  start  opera‐ │           │
         │ "masked-runtime"  │ tion  on it fails (per‐ │           │
         │                   │ manently  in  /etc/sys‐ │ > 0       │
         │                   │ temd/system/  or  tran‐ │           │
         │                   │ siently  in   /run/sys‐ │           │
         │                   │ temd/systemd/).         │           │
         ├───────────────────┼─────────────────────────┼───────────┤
         │ "static"          │ The  unit  file  is not │ 0         │
         │                   │ enabled,  and  has   no │           │
         │                   │ provisions for enabling │           │
         │                   │ in  the  [Install] unit │           │
         │                   │ file section.           │           │
         ├───────────────────┼─────────────────────────┼───────────┤
         │ "indirect"        │ The unit file itself is │ 0         │
         │                   │ not enabled, but it has │           │
         │                   │ a non-empty Also=  set‐ │           │
         │                   │ ting  in  the [Install] │           │
         │                   │ unit   file    section, │           │
         │                   │ listing    other   unit │           │
         │                   │ files that might be en‐ │           │
         │                   │ abled,  or  it  has  an │           │
         │                   │ alias under a different │           │
         │                   │ name  through a symlink │           │
         │                   │ that is  not  specified │           │
         │                   │ in  Also=. For template │           │
         │                   │ unit files, an instance │           │
         │                   │ different than the  one │           │
         │                   │ specified in DefaultIn‐ │           │
         │                   │ stance= is enabled.     │           │
         ├───────────────────┼─────────────────────────┼───────────┤
         │ "disabled"        │ The  unit  file  is not │ > 0       │
         │                   │ enabled,  but  contains │           │
         │                   │ an   [Install]  section │           │
         │                   │ with  installation  in‐ │           │
         │                   │ structions.             │           │
         ├───────────────────┼─────────────────────────┼───────────┤
         │ "generated"       │ The  unit file was gen‐ │ 0         │
         │                   │ erated dynamically  via │           │
         │                   │ a  generator  tool. See │           │
         │                   │ systemd.generator(7).   │           │
         │                   │ Generated  unit   files │           │
         │                   │ may   not  be  enabled, │           │
         │                   │ they  are  enabled  im‐ │           │
         │                   │ plicitly  by their gen‐ │           │
         │                   │ erator.                 │           │
         ├───────────────────┼─────────────────────────┼───────────┤
         │ "transient"       │ The unit file has  been │ 0         │
         │                   │ created     dynamically │           │
         │                   │ with the  runtime  API. │           │
         │                   │ Transient units may not │           │
         │                   │ be enabled.             │           │
         ├───────────────────┼─────────────────────────┼───────────┤
         │ "bad"             │ The  unit  file  is in‐ │ > 0       │
         │                   │ valid or another  error │           │
         │                   │ occurred.   Note   that │           │
         │                   │ is-enabled will not ac‐ │           │
         │                   │ tually   return    this │           │
         │                   │ state, but print an er‐ │           │
         │                   │ ror   message  instead. │           │
         │                   │ However, the unit  file │           │
         │                   │ listing    printed   by │           │
         │                   │ list-unit-files   might │           │
         │                   │ show it.                │           │
         ├───────────────────┼─────────────────────────┼───────────┤
         │ "not-found"       │ The  unit file does not │ 4         │
         │                   │ exist.                  │           │
         └───────────────────┴─────────────────────────┴───────────┘

     mask UNIT... / unmask UNIT...
         Mask one or more units, as specified on the command line. This will link these  unit
         files  to  /dev/null, making it impossible to start them. This is a stronger version
         of disable, since it prohibits all kinds of activation of the  unit,  including  en‐
         ablement and manual activation. Use this option with care. This honors the --runtime
         option  to  only mask temporarily until the next reboot of the system. The --now op‐
         tion may be used to ensure that the units are also  stopped.  This  command  expects
         valid unit names only, it does not accept unit file paths.

         Note  that  this will create a symlink under the unit's name in /etc/systemd/system/
         (in case --runtime is not specified) or /run/systemd/system/ (in case  --runtime  is
         specified).  If a matching unit file already exists under these directories this op‐
         eration will hence fail. This means that the operation is primarily useful  to  mask
         units  shipped  by  the vendor (as those are shipped in /usr/lib/systemd/system/ and
         not the aforementioned two directories), but typically does not work for units  cre‐
         ated  locally (as those are typically placed precisely in the two aforementioned di‐
         rectories). Similar restrictions apply for --user mode, in which case  the  directo‐
         ries are below the user's home directory however.

         If  a unit gets masked but its triggering units are still active, a warning contain‐
         ing the names of the triggering units is shown.  --no-warn can be used  to  suppress
         the warning.

         Unmask  one or more unit files, as specified on the command line. This will undo the
         effect of mask. This command expects valid unit names only, it does not accept  unit
         file paths.

     link PATH...
         Link  a unit file that is not in the unit file search path into the unit file search
         path. This command expects an absolute path to a unit file. The effect of  this  may
         be  undone  with  disable.  The  effect  of this command is that a unit file is made
         available for commands such as start, even though it is not  installed  directly  in
         the  unit  search path. The file system where the linked unit files are located must
         be accessible when systemd is started (e.g. anything underneath /home/ or  /var/  is
         not allowed, unless those directories are located on the root file system).

     revert UNIT...
         Revert one or more unit files to their vendor versions. This command removes drop-in
         configuration  files that modify the specified units, as well as any user-configured
         unit file that overrides a matching vendor supplied unit file. Specifically,  for  a
         unit  "foo.service"  the  matching  directories "foo.service.d/" with all their con‐
         tained files are removed, both below the persistent and runtime configuration direc‐
         tories (i.e. below /etc/systemd/system and /run/systemd/system); if  the  unit  file
         has  a  vendor-supplied  version (i.e. a unit file located below /usr/) any matching
         persistent or runtime unit file that overrides it is removed, too. Note  that  if  a
         unit  file  has  no  vendor-supplied  version  (i.e. is only defined below /etc/sys‐
         temd/system or /run/systemd/system, but not in a unit file stored below /usr/), then
         it is not removed. Also, if a unit is masked, it is unmasked.

         Effectively, this command may be used to undo all changes made with systemctl  edit,
         systemctl  set-property  and systemctl mask and puts the original unit file with its
         settings back in effect.

     add-wants TARGET UNIT..., add-requires TARGET UNIT...
         Adds "Wants=" or "Requires=" dependencies, respectively, to the specified TARGET for
         one or more units.

         This command honors --system, --user, --runtime and --global in a way similar to en‐
         able.

     edit UNIT...
         Edit or replace a drop-in snippet or the main unit file, to extend or  override  the
         definition of the specified unit.

         Depending  on whether --system (the default), --user, or --global is specified, this
         command will operate on the system unit files, unit files for the calling  user,  or
         the unit files shared between all users.

         The editor (see the "Environment" section below) is invoked on temporary files which
         will  be  written  to  the real location if the editor exits successfully. After the
         editing is finished, configuration is reloaded, equivalent to  systemctl  daemon-re‐
         load  --system  or  systemctl daemon-reload --user. For edit --global, the reload is
         not performed and the edits will take effect only for subsequent logins (or after  a
         reload is requested in a different way).

         If  --full  is  specified,  a  replacement for the main unit file will be created or
         edited. Otherwise, a drop-in file will be created or edited.

         If --drop-in= is specified, the given drop-in file name will be used instead of  the
         default override.conf.

         The  unit  must exist, i.e. its main unit file must be present. If --force is speci‐
         fied, this requirement is ignored and a new unit may be created (with --full), or  a
         drop-in for a nonexistent unit may be created.

         If  --runtime  is  specified, the changes will be made temporarily in /run/ and they
         will be lost on the next reboot.

         If --stdin is specified, the new contents will be read from standard input. In  this
         mode, the old contents of the file are discarded.

         If  the  temporary  file is empty upon exit, the modification of the related unit is
         canceled.

         Note that this command cannot be used to remotely edit units  and  that  you  cannot
         temporarily edit units which are in /etc/, since they take precedence over /run/.

     get-default
         Return the default target to boot into. This returns the target unit name default.target is aliased (symlinked) to.

     set-default TARGET
         Set the default target to boot into. This sets (symlinks) the default.target alias to the given target unit.
