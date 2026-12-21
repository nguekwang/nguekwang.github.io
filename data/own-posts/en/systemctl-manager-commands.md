---
title: 'systemctl: machine, job, environment and manager state commands'
genre: linux
---

[systemctl-unit-file-commands.md](../systemctl-unit-file-commands/) の続き。

## 3 Machine Commands
     list-machines [PATTERN...]
         List the host and all running local containers with their state. If one or more PAT‐
         TERNs are specified, only containers matching one of them are shown.

## 4 Job Commands
     list-jobs [PATTERN...]
         List jobs that are in progress. If one or more PATTERNs are specified, only jobs for
         units matching one of them are shown.

         When  combined  with  --after  or --before the list is augmented with information on
         which other job each job is waiting for, and which other jobs are  waiting  for  it,
         see above.

     cancel [JOB...]
         Cancel  one  or more jobs specified on the command line by their numeric job IDs. If
         no job ID is specified, cancel all pending jobs.


## 5 Environment Commands
     systemd supports an environment block that is passed to processes  the  manager  spawns.
     The names of the variables can contain ASCII letters, digits, and the underscore charac‐
     ter.  Variable  names  cannot  be  empty or start with a digit. In variable values, most
     characters are allowed, but the whole sequence must be valid UTF-8. (Note  that  control
     characters  like newline (NL), tab (TAB), or the escape character (ESC), are valid ASCII
     and thus valid UTF-8).  The  total  length  of  the  environment  block  is  limited  to
     _SC_ARG_MAX value defined by sysconf(3).

     show-environment
         Dump  the  systemd  manager environment block. This is the environment block that is
         passed to all processes the manager spawns. The environment block will be dumped  in
         straightforward  form  suitable for sourcing into most shells. If no special charac‐
         ters or whitespace is present in the variable values, no escaping is performed,  and
         the  assignments  have  the form "VARIABLE=value". If whitespace or characters which
         have special meaning to the shell are present, dollar-single-quote escaping is used,
         and assignments have the form "VARIABLE=$'value'". This syntax is known to  be  sup‐
         ported  by  bash(1),  zsh(1),  ksh(1),  and  busybox(1)'s ash(1), but not dash(1) or
         fish(1).

         Note that this shows the effective block, i.e. the combination of environment  vari‐
         ables  configured  via configuration files, environment generators and via IPC (i.e.
         via the set-environment described below). At the moment a  unit  process  is  forked
         off, this combined environment block will be further combined with per-unit environ‐
         ment variables, which are not visible in this command.

     set-environment VARIABLE=VALUE...
         Set  one  or more service manager environment variables, as specified on the command
         line. This command will fail if variable names and values  do  not  conform  to  the
         rules listed above.

         Note  that this operates on an environment block separate from the environment block
         configured from service manager configuration and environment generators. Whenever a
         process is invoked the two blocks are combined (also incorporating  any  per-service
         environment  variables),  and  passed to it. The show-environment verb will show the
         combination of the blocks, see above.

     unset-environment VARIABLE...
         Unset one or more systemd manager environment variables. If only a variable name  is
         specified, it will be removed regardless of its value. If a variable and a value are
         specified, the variable is only removed if it has the specified value.

         Note  that this operates on an environment block separate from the environment block
         configured from service manager configuration and environment generators. Whenever a
         process is invoked the two blocks are combined (also incorporating  any  per-service
         environment  variables),  and  passed to it. The show-environment verb will show the
         combination of the blocks, see above. Note that this means this  command  cannot  be
         used  to  unset  environment  variables defined in the service manager configuration
         files or via generators.

     import-environment VARIABLE...
         Import all, one or more environment variables set on the  client  into  the  systemd
         manager  environment  block.  If  a  list  of  environment variable names is passed,
         client-side values are then imported into the manager's environment  block.  If  any
         names  are  not valid environment variable names or have invalid values according to
         the rules described above, an error is raised. If no arguments are passed,  the  en‐
         tire environment block inherited by the systemctl process is imported. In this mode,
         any inherited invalid environment variables are quietly ignored.

         Importing  of the full inherited environment block (calling this command without any
         arguments) is deprecated. A shell will set dozens of variables which only make sense
         locally and are only meant for processes which are descendants of  the  shell.  Such
         variables in the global environment block are confusing to other processes.

## 6 Manager State Commands
     daemon-reload
         Reload  the  systemd manager configuration. This will rerun all generators (see sys‐
         temd.generator(7)), reload all unit files, and recreate the entire dependency  tree.
         While  the  daemon  is being reloaded, all sockets systemd listens on behalf of user
         configuration will stay accessible.

         This command should not be confused with the reload command.

     daemon-reexec
         Reexecute the systemd manager. This will serialize the manager state, reexecute  the
         process  and  deserialize  the state again. This command is of little use except for
         debugging and package upgrades. Sometimes, it might be  helpful  as  a  heavy-weight
         daemon-reload.  While  the daemon is being reexecuted, all sockets systemd listening
         on behalf of user configuration will stay accessible.

     log-level [LEVEL]
         If no argument is given, print the current log level of the manager. If an  optional
         argument  LEVEL  is  provided, then the command changes the current log level of the
         manager to LEVEL (accepts the same values as --log-level= described in systemd(1)).

     log-target [TARGET]
         If no argument is given, print the current log target of the manager. If an optional
         argument TARGET is provided, then the command changes the current log target of  the
         manager  to  TARGET  (accepts  the  same  values as --log-target=, described in sys‐
         temd(1)).

     service-watchdogs [yes|no]
         If no argument is given, print the current state of service runtime watchdogs of the
         manager. If an optional boolean argument is provided, then globally enables or  dis‐
         ables  the service runtime watchdogs (WatchdogSec=) and emergency actions (e.g.  On‐
         Failure= or StartLimitAction=); see systemd.service(5). The hardware watchdog is not
         affected by this setting.

7. System Commands
     is-system-running
         Checks whether the system is operational. This returns success (exit  code  0)  when
         the system is fully up and running, specifically not in startup, shutdown or mainte‐
         nance  mode,  and  with no failed services. Failure is returned otherwise (exit code
         non-zero). In addition, the current state is printed in a short string  to  standard
         output, see the table below. Use --quiet to suppress this output.

         Use  --wait  to wait until the boot process is completed before printing the current
         state and returning the appropriate error status. If --wait is in use,  states  ini‐
         tializing  or  starting will not be reported, instead the command will block until a
         later state (such as running or degraded) is reached.

         Table 4. is-system-running output
         ┌──────────────┬─────────────────────────┬───────────┐
         │ Name         │ Description             │ Exit Code │
         ├──────────────┼─────────────────────────┼───────────┤
         │ initializing │ Early  bootup,   before │ > 0       │
         │              │ basic.target is reached │           │
         │              │ or    the   maintenance │           │
         │              │ state entered.          │           │
         ├──────────────┼─────────────────────────┼───────────┤
         │ starting     │ Late bootup, before the │ > 0       │
         │              │ job queue becomes  idle │           │
         │              │ for  the first time, or │           │
         │              │ one of the rescue  tar‐ │           │
         │              │ gets are reached.       │           │
         ├──────────────┼─────────────────────────┼───────────┤
         │ running      │ The system is fully op‐ │ 0         │
         │              │ erational.              │           │
         ├──────────────┼─────────────────────────┼───────────┤
         │ degraded     │ The  system  is  opera‐ │ > 0       │
         │              │ tional but one or  more │           │
         │              │ units failed.           │           │
         ├──────────────┼─────────────────────────┼───────────┤
         │ maintenance  │ The rescue or emergency │ > 0       │
         │              │ target is active.       │           │
         ├──────────────┼─────────────────────────┼───────────┤
         │ stopping     │ The manager is shutting │ > 0       │
         │              │ down.                   │           │
         ├──────────────┼─────────────────────────┼───────────┤
         │ offline      │ The manager is not run‐ │ > 0       │
         │              │ ning.     Specifically, │           │
         │              │ this is the operational │           │
         │              │ state if an  incompati‐ │           │
         │              │ ble  program is running │           │
         │              │ as system manager  (PID │           │
         │              │ 1).                     │           │
         ├──────────────┼─────────────────────────┼───────────┤
         │ unknown      │ The  operational  state │ > 0       │
         │              │ could  not  be   deter‐ │           │
         │              │ mined,  due  to lack of │           │
         │              │ resources  or   another │           │
         │              │ error cause.            │           │
         └──────────────┴─────────────────────────┴───────────┘

     default
         Enter default mode. This is equivalent to systemctl isolate default.target. This op‐
         eration is blocking by default, use --no-block to request asynchronous behavior.

     rescue
         Enter rescue mode. This is equivalent to systemctl isolate rescue.target. This oper‐
         ation is blocking by default, use --no-block to request asynchronous behavior.

     emergency
         Enter emergency mode. This is equivalent to systemctl isolate emergency.target. This
         operation is blocking by default, use --no-block to request asynchronous behavior.

     halt
         Shut  down  and  halt  the  system.  This  is  mostly  equivalent to systemctl start
         halt.target --job-mode=replace-irreversibly --no-block, but also prints a wall  mes‐
         sage to all users. This command is asynchronous; it will return after the halt oper‐
         ation is enqueued, without waiting for it to complete. Note that this operation will
         simply  halt the OS kernel after shutting down, leaving the hardware powered on. Use
         systemctl poweroff for powering off the system (see below).

         If combined with --force, shutdown of all running services is skipped,  however  all
         processes  are killed and all file systems are unmounted or mounted read-only, imme‐
         diately followed by the system halt. If --force is specified twice, the operation is
         immediately executed without terminating any processes or unmounting any  file  sys‐
         tems.  This  may  result in data loss. Note that when --force is specified twice the
         halt operation is executed by systemctl itself, and the system manager is  not  con‐
         tacted.  This  means  the  command  should  succeed even when the system manager has
         crashed.

         If combined with --when=, shutdown will be scheduled after the given timestamp.  And
         --when=cancel will cancel the shutdown.

     poweroff
         Shut  down  and  power-off  the system. This is mostly equivalent to systemctl start
         poweroff.target --job-mode=replace-irreversibly --no-block, but also prints  a  wall
         message  to  all  users.  This  command  is  asynchronous;  it will return after the
         power-off operation is enqueued, without waiting for it to complete.

         This command honors --force and --when= in a similar way as halt.

     reboot
         Shut down and reboot the system.

         This command is mostly equivalent to systemctl  start  reboot.target  --job-mode=re‐
         place-irreversibly  --no-block,  but  also  prints a wall message to all users. This
         command is asynchronous; it will return after  the  reboot  operation  is  enqueued,
         without waiting for it to complete.

         If  the  switch --reboot-argument= is given, it will be passed as the optional argu‐
         ment to the reboot(2) system call.

         Options --boot-loader-entry=, --boot-loader-menu=, and --firmware-setup can be  used
         to select what to do after the reboot. See the descriptions of those options for de‐
         tails.

         This command honors --force and --when= in a similar way as halt.

         If  a new kernel has been loaded via kexec --load, a kexec will be performed instead
         of a reboot, unless "SYSTEMCTL_SKIP_AUTO_KEXEC=1" has been set. If a new  root  file
         system  has been set up on "/run/nextroot/", a soft-reboot will be performed instead
         of a reboot, unless "SYSTEMCTL_SKIP_AUTO_SOFT_REBOOT=1" has been set.

     kexec
         Shut down and reboot the system via kexec. This command will load a kexec kernel  if
         one  was  not loaded yet or fail. A kernel may be loaded earlier by a separate step,
         this is particularly useful if a custom initrd or additional kernel command line op‐
         tions are desired. The --force can be used to continue without a kexec kernel,  i.e.
         to  perform  a normal reboot. The final reboot step is equivalent to systemctl start
         kexec.target --job-mode=replace-irreversibly --no-block.

         To load a kernel, an enumeration is performed following the UAPI.1 Boot Loader Spec‐
         ification[1], and the default boot entry is loaded. For this step  to  succeed,  the
         system  must  be using UEFI and the boot loader entries must be configured appropri‐
         ately.  bootctl list may be used to list boot entries, see bootctl(1).

         This command is asynchronous; it will return after the reboot operation is enqueued,
         without waiting for it to complete.

         This command honors --force and --when= similarly to halt.

         If a new kernel has been loaded via kexec --load, a kexec will be performed when re‐
         boot is invoked, unless "SYSTEMCTL_SKIP_AUTO_KEXEC=1" has been set.

     soft-reboot
         Shut down and reboot userspace. This  is  equivalent  to  systemctl  start  soft-re‐
         boot.target  --job-mode=replace-irreversibly  --no-block.  This command is asynchro‐
         nous; it will return after the reboot operation is enqueued, without waiting for  it
         to complete.

         This command honors --force and --when= in a similar way as halt.

         This operation only reboots userspace, leaving the kernel running. See systemd-soft-
         reboot.service(8) for details.

         If a new root file system has been set up on "/run/nextroot/", a soft-reboot will be
         performed  when  reboot  is  invoked, unless "SYSTEMCTL_SKIP_AUTO_SOFT_REBOOT=1" has
         been set.

     exit [EXIT_CODE]
         Ask the service manager to quit. This is only supported for  user  service  managers
         (i.e.  in  conjunction with the --user option) or in containers and is equivalent to
         poweroff otherwise. This command is asynchronous; it will return after the exit  op‐
         eration is enqueued, without waiting for it to complete.

         The service manager will exit with the specified exit code, if EXIT_CODE is passed.

     switch-root [ROOT [INIT]]
         Switches to a different root directory and executes a new system manager process be‐
         low  it.  This  is intended for use in the initrd, and will transition from the ini‐
         trd's system manager process (a.k.a. "init" process, PID 1) to the main system  man‐
         ager process which is loaded from the actual host root files system. This call takes
         two  arguments: the directory that is to become the new root directory, and the path
         to the new system manager binary below it to execute as PID 1. If both  are  omitted
         or  the former is an empty string it defaults to /sysroot/. If the latter is omitted
         or is an empty string, a systemd binary will automatically be searched for and  used
         as service manager. If the system manager path is omitted, equal to the empty string
         or  identical  to  the  path to the systemd binary, the state of the initrd's system
         manager process is passed to the main system manager, which allows later  introspec‐
         tion of the state of the services involved in the initrd boot phase.

     sleep
         Put  the  system  to  sleep,  through  suspend,  hibernate,  hybrid-sleep,  or  sus‐
         pend-then-hibernate. The sleep operation to use is automatically  selected  by  sys‐
         temd-logind.service(8).  By  default, suspend-then-hibernate is used, and falls back
         to suspend and then hibernate if not supported. Refer to SleepOperation= setting  in
         logind.conf(5) for more details. This command is asynchronous, and will return after
         the  sleep operation is successfully enqueued. It will not wait for the sleep/resume
         cycle to complete.

     suspend
         Suspend the system. This will trigger activation of the  special  target  unit  sus‐
         pend.target.  This command is asynchronous, and will return after the suspend opera‐
         tion is successfully enqueued. It will not wait for the suspend/resume cycle to com‐
         plete.

         If --force is specified, and systemd-logind returned error for  the  operation,  the
         error  will be ignored and the operation will be tried again directly through start‐
         ing the target unit.

     hibernate
         Hibernate the system. This will trigger activation of the special target unit hiber‐
         nate.target. This command is asynchronous, and will return after the hibernation op‐
         eration is successfully enqueued. It will not wait for the hibernate/thaw  cycle  to
         complete.

         This command honors --force in the same way as suspend.

     hybrid-sleep
         Hibernate and suspend the system. This will trigger activation of the special target
         unit  hybrid-sleep.target.  This  command is asynchronous, and will return after the
         hybrid  sleep  operation  is  successfully  enqueued.  It  will  not  wait  for  the
         sleep/wake-up cycle to complete.

         This command honors --force in the same way as suspend.

     suspend-then-hibernate
         Suspend the system and hibernate it when the battery is low, or when the delay spec‐
         ified  in  systemd-sleep.conf  elapsed.  This will trigger activation of the special
         target unit suspend-then-hibernate.target. This command is  asynchronous,  and  will
         return  after  the hybrid sleep operation is successfully enqueued. It will not wait
         for the sleep/wake-up or hibernate/thaw cycle to complete.

         This command honors --force in the same way as suspend.

8. Parameter Syntax
     Unit commands listed above take either a single unit name (designated as UNIT), or  mul‐
     tiple  unit  specifications (designated as PATTERN...). In the first case, the unit name
     with or without a suffix must be given. If the suffix is not  specified  (unit  name  is
     "abbreviated"),  systemctl  will  append a suitable suffix, ".service" by default, and a
     type-specific suffix in case of commands which operate only on specific unit types.  For
     example,

         # systemctl start sshd

     and

         # systemctl start sshd.service

     are equivalent, as are

         # systemctl isolate default

     and

         # systemctl isolate default.target

     Note  that  (absolute)  paths to device nodes are automatically converted to device unit
     names, and other (absolute) paths to mount unit names.

         # systemctl status /dev/sda
         # systemctl status /home

     are equivalent to:

         # systemctl status dev-sda.device
         # systemctl status home.mount

     In the second case, shell-style globs will be matched against the primary names  of  all
     units currently in memory; literal unit names, with or without a suffix, will be treated
     as  in  the  first  case. This means that literal unit names always refer to exactly one
     unit, but globs may match zero units and this is not considered an error.

     Glob patterns use fnmatch(3), so normal shell-style globbing rules are  used,  and  "*",
     "?",  "[]"  may  be used. See glob(7) for more details. The patterns are matched against
     the primary names of units currently in memory, and patterns which do not match anything
     are silently skipped. For example:

         # systemctl stop "sshd@*.service"

     will stop all sshd@.service instances. Note that alias names of units,  and  units  that
     are not in memory are not considered for glob expansion.

     For unit file commands, the specified UNIT should be the name of the unit file (possibly
     abbreviated, see above), or the absolute path to the unit file:

         # systemctl enable foo.service

     or

         # systemctl link /path/to/foo.service

### 対象の確認
```sh
systemctl list-units --state=
systemctl list-unit-files --state=
```
