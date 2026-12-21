---
title: htoprc
genre: linux
---

# `htoprc` file structure


## Level 1: Top-Level Categories


```shell
htoprc Configuration
  ├── 1. Meta Information
  ├── 2. Process Display Settings
  ├── 3. Visual Display Settings
  ├── 4. Performance & Update Settings
  ├── 5. Layout Configuration
  └── 6. Screen-Specific Settings
```


## Level 2: Detailed Hierarchy

1. Meta Information

```shell
Meta Information
  ├── 1.1 Version Information
  │   ├── htop_version (3.4.1-3.4.1)
  │   └── config_reader_min_version (3)
```

1. Process Display Settings

```shell
Process Display Settings
  ├── 2.1 Process Filtering
  │   ├── hide_kernel_threads (1)
  │   ├── hide_userland_threads (0)
  │   ├── hide_running_in_container (0)
  │   └── shadow_other_users (0)
  │
  ├── 2.2 Process Information Display
  │   ├── show_thread_names (0)
  │   ├── show_program_path (1)
  │   ├── find_comm_in_cmdline (1)
  │   ├── strip_exe_from_cmdline (1)
  │   ├── show_merged_command (0)
  │   └── update_process_names (0)
  │
  └── 2.3 Process Sorting & Organization
      ├── tree_view (0)
      ├── sort_key (0)
      ├── tree_sort_key (0)
      ├── sort_direction (1)
      ├── tree_sort_direction (1)
      ├── tree_view_always_by_pid (0)
      └── all_branches_collapsed (0)
```


## 3 Visual Display Settings


```shell
Visual Display Settings
  ├── 3.1 Highlighting Options
  │   ├── highlight_base_name (0)
  │   ├── highlight_deleted_exe (1)
  │   ├── highlight_megabytes (1)
  │   ├── highlight_threads (1)
  │   ├── highlight_changes (0)
  │   └── highlight_changes_delay_secs (5)
  │
  ├── 3.2 Color & Theme
  │   ├── color_scheme (0)
  │   └── shadow_distribution_path_prefix (0)
  │
  ├── 3.3 UI Components
  │   ├── enable_mouse (1)
  │   ├── hide_function_bar (0)
  │   ├── header_margin (1)
  │   └── screen_tabs (1)
  │
  └── 3.4 CPU Display Options
      ├── detailed_cpu_time (0)
      ├── cpu_count_from_one (0)
      ├── show_cpu_usage (1)
      ├── show_cpu_frequency (0)
      └── show_cpu_temperature (0)
      └── degree_fahrenheit (0)
```


```shell
4. Performance & Update Settings

  Performance & Update Settings
  ├── 4.1 Refresh Rate
  │   └── delay (15)  [in tenths of seconds = 1.5s]
  │
  └── 4.2 Resource Accounting
      ├── show_cached_memory (1)
      └── account_guest_in_cpu_meter (0)
```

1. Layout Configuration

```shell
Layout Configuration
  ├── 5.1 Header Structure
  │   └── header_layout (two_50_50)
  │
  ├── 5.2 Column 0 (Left) Configuration
  │   ├── column_meters_0 (LeftCPUs Memory Swap)
  │   └── column_meter_modes_0 (1 1 1)
  │
  ├── 5.3 Column 1 (Right) Configuration
  │   ├── column_meters_1 (RightCPUs Tasks LoadAverage Uptime)
  │   └── column_meter_modes_1 (1 2 2 2)
  │
  └── 5.4 Process Columns
      └── fields (0 48 17 18 38 39 40 2 46 47 49 1)
```

1. Screen-Specific Settings

```shell
Screen-Specific Settings
  ├── 6.1 Main Screen
  │   ├── screen:Main (PID USER PRIORITY NICE M_VIRT M_RESIDENT M_SHARE STATE PERCENT_CPU
  PERCENT_MEM TIME Command)
  │   ├── .sort_key (PID)
  │   ├── .tree_sort_key (PID)
  │   ├── .tree_view_always_by_pid (0)
  │   ├── .tree_view (0)
  │   ├── .sort_direction (1)
  │   ├── .tree_sort_direction (1)
  │   └── .all_branches_collapsed (0)
  │
  └── 6.2 I/O Screen
      ├── screen:I/O (PID USER IO_PRIORITY IO_RATE IO_READ_RATE IO_WRITE_RATE
  PERCENT_SWAP_DELAY PERCENT_IO_DELAY Command)
      ├── .sort_key (IO_RATE)
      ├── .tree_sort_key (PID)
      ├── .tree_view_always_by_pid (0)
      ├── .tree_view (0)
      ├── .sort_direction (-1)
      ├── .tree_sort_direction (1)
      └── .all_branches_collapsed (0)
```
