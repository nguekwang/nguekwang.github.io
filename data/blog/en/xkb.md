---
title: key bindings and key remapping
genre: linux
---

Can be managed in several ways, depending on your desktop environment, window manager, or if you're working in a barebones setup. Here's a general guide to help you get started:

1. Using setxkbmap (Temporary Changes)

For simple remapping (like swapping Caps Lock and Control):
```shell
setxkbmap -option ctrl:swapcaps
```
This change is temporary and will reset after reboot or logout.
Use setxkbmap -option to clear options.

1. Using xmodmap

xmodmap gives you more control. First, get the keycode:
```shell
xev | grep keycode
```

Then create a .Xmodmap file in your home directory:
```shell
vi ~/.Xmodmap
```
Example to remap Caps Lock to Escape:

```plain text
remove Lock = Caps_Lock
keysym Caps_Lock = Escape
```
Then apply with:
xmodmap ~/.Xmodmap
Make it persistent by adding to .xinitrc or .xprofile:
xmodmap ~/.Xmodmap &

1. Using udev/hwdb (For low-level remapping)

More complex and persistent system-wide remaps.
Find your device with:

libinput list-devices
Create or edit the hwdb file:


sudo nano /etc/udev/hwdb.d/90-custom-keyboard.hwdb
Example for swapping keys (e.g., keycode 58 to keycode 1):


evdev:input:b0003vXXXXpYYYY*
KEYBOARD_KEY_3a=esc
Then run:
sudo systemd-hwdb update
sudo udevadm trigger
⌨ Custom Key Bindings (depends on environment)
If using i3 window manager:
your config (~/.config/i3/config):


bindsym $mod+Return exec alacritty
bindsym $mod+d exec rofi -show run
Then reload i3:


Mod+Shift+R
If using GNOME:
Go to Settings > Keyboard Shortcuts, or use:


gsettings set org.gnome.settings-daemon.plugins.media-keys custom-keybindings ...
If using KDE/Plasma:
Go to System Settings > Shortcuts.


If using Xfce:
Go to Settings > Keyboard > Application Shortcuts.


 For Advanced Needs:
sxhkd – Simple hotkey daemon, popular with bspwm or standalone setups.


Config in ~/.config/sxhkd/sxhkdrc


Example:


super + Return
alacritty
interception-tools + caps2esc – For powerful remapping like Vim-style Esc from Caps Lock.


 Pro Tips
For Wayland-based sessions (e.g., Sway or GNOME Wayland), tools like xmodmap won't work.


Use keyd or interception-tools for device-level remapping.


Use showkey (TTY) or evtest to find keycodes if X tools don't work.


If you tell me your window manager or desktop environment, I can give more tailored instructions.

## Windows (AutoHotkey)

On Windows, remap Windows-key + letter chords to Right-Ctrl + letter with AutoHotkey v2:

```ahk
#Requires AutoHotkey v2.0

#HotIf true
#a::Send("{RCtrl down}a{RCtrl up}")
#b::Send("{RCtrl down}b{RCtrl up}")
; ... one line per letter a-z, same pattern ...
#L::Return  ; #L cannot be overridden in Windows
```

Each line maps `Win+<letter>` to send `RCtrl+<letter>` instead — useful for reusing Ctrl-based chords (e.g. editor/terminal bindings) on a Windows machine without hitting OS-reserved `Win+<letter>` shortcuts. `Win+L` is skipped since Windows won't let it be overridden (locks the screen).
# xkb

XKB layouts refer to keyboard layouts managed by the X Keyboard
Extension (XKB) in X11, the windowing system used by many Unix-like
operating systems (like Linux and BSD). XKB handles how key presses
on a keyboard are interpreted and allows for complex configuration
of keyboard behavior.


 What is XKB?
XKB (X Keyboard Extension) is an extension to the X11 protocol that
provides enhanced control over keyboard behavior, including:


Key remapping (changing what each key does)


Multiple layouts and switching between them (e.g., QWERTY, AZERTY,
Dvorak)


Modifier keys and advanced combinations (Ctrl, Alt, Shift, etc.)


Key repeat behavior


LED indicator control


 What is an XKB Layout?
An XKB layout is essentially a map that defines what each key does
for a given language or input style. For example:


us -> US QWERTY layout


de -> German layout


ru -> Russian Cyrillic layout


dvorak -> Dvorak English layout


us(intl) -> US International (for typing accented characters)


These layouts are defined in XKB configuration files, typically
located at:


bash
Copy code
/usr/share/X11/xkb/
 Key Components of XKB
XKB configurations are split into several components:


Keycodes – mapping between physical keys and symbolic key names


Symbols – mapping of symbolic key names to character output (layout)


Types – defines how modifier keys affect key behavior


Compat – compatibility rules for legacy behavior


Geometry – physical layout of the keyboard (used for visualization)


 Switching XKB Layouts
You can switch layouts dynamically using tools like:


setxkbmap
Example: setxkbmap us,ru -option grp:alt_shift_toggle


Desktop settings in GNOME/KDE


Config files like /etc/X11/xorg.conf or .xinitrc


 Why Use XKB?
Full control over keyboard layouts and behavior


Supports multiple languages and custom configurations


Essential for users with specific typing needs, languages, or
accessibility concerns


Let me know if you'd like help customizing or creating an XKB
layout!




# 修飾キー

## 1 Pre-Computer Origins: The Shift Key                                                                        
  • 1878: Remington No. 2 typewriter introduces the Shift key to toggle between lowercase and uppercase letters using 
  a shifted typebar mechanism.                                                                                        
  • Purpose: Literal mechanical shift of letter arms — hence the name.                                                
##  2. Early Computer Terminals (1960s–1970s)
###  Control (Ctrl)
- Origin: Teletype machines (TTY).
- Used to send control characters (e.g.  Ctrl+C  = interrupt,  Ctrl+G  = bell).                                     
  • Dropped 2 high bits of ASCII to generate codes (e.g.,  A  = 65 ->  Ctrl+A  = 1).                                                                                                                    
###  Meta
- Introduced on Lisp Machines at MIT in the 1970s.
- Preceded Alt and Super.                                                                                           
Originally set the 8th bit of the character:  Meta-A  =  0x81  (instead of  0x41  for  A ).
Used in Emacs and MIT environments.

##  3. Alt and Super (1980s–1990s)
###  Alt (Alternate)                                                                                              
- Introduced by IBM on the PC/AT keyboard (1984).
- Used to access alternative functions (like menu navigation).
- Became essential in GUI operating systems (e.g.,  Alt+Tab ,  Alt+F4  in Windows).                                                                                                                      
###  Super
- Originated from Sun Microsystems keyboards and Symbolics Lisp Machines.
- Assigned to what is now the Windows key.
- Linux later adopted it as the "Super" key to avoid calling it "Windows".

##  4. Apple Enters (1980s–2000s)
   Key                                  │ Introduced                          │ Purpose                               
  ──────────────────────────────────────┼─────────────────────────────────────┼─────────────────────────────────────  
   Command (⌘)                          │ 1984                                │ Mac-only key for OS commands          
   Option (⌥)                           │ 1984                                │ Acts like Alt + symbol entry          
   Control (^)                          │ 1984                                │ Used more for text nav (Unix-style)   
                                                                                                                      
- Command replaced Control for most shortcuts to avoid conflicting with Unix terminal behavior.

##  5. Modern Modifiers (2000s–Today)                                                                                                                      
   Name                      │ OS/Platform               │ Keycap Symbols           │ Common Use                      
  ───────────────────────────┼───────────────────────────┼──────────────────────────┼───────────────────────────────  
   Shift                     │ All                       │ <-                        │ Capitalize / modify input       
   Ctrl                      │ Unix, Windows             │ ^                        │ Terminal, OS shortcuts          
   Alt                       │ Windows/Linux             │ ⎇                        │ Menus, modifiers                
   Meta                      │ Emacs, Lisp legacy        │ (no standard symbol)     │ Still active in some contexts   
   Super                     │ Linux                     │ ⊞ / ⌘ /                │ Window manager shortcuts        
   Command                   │ macOS                     │ ⌘                        │ Primary shortcut key on macOS   
   Option                    │ macOS                     │ ⌥                        │ Alternative input / modifier    
    1878: Shift (Remington No. 2)
    1960s: Control (Teletype)
    1970s: Meta (Lisp Machines)
    1984: Alt (IBM PC/AT), Command & Option (Mac)
    1990s: Super (Sun/Windows)
    Today: Mix of all, standardized in OS-specific ways

##  Legacy Lives On
Emacs and X11 still support Meta, Super, Hyper.
- Modern Linux users often remap keys like Caps Lock to Ctrl, or Space to Meta/Super using tools like Karabiner, interception-tools, or xmodmap.
- Modifier keys are still essential in accessibility, productivity tools, and game input systems.                   
- A specific historical dig on the Emacs key ecosystem (Meta, Ctrl, Hyper)                                          

OKMacのキーボード配列は無駄のカタマリ！自分好みの配列に変えちゃおう Macキーボード配列には、スティーブジョブズが仕掛けたワナがいっぱい！この読んでる皆さんの多くは、学業や仕事でパソコンを多用すると思います。しかし、そのパソコンにもし、生産性を下げるワナが仕掛けてあったら…？日々自分が知らないところで、どんどん生産性が下がっていたら…？そう思うと、恐怖で眠れませんよね…。残念ながら、皆さんのMacのキーボードには、そのようなワナが沢山仕掛けてあります。ミントオセンキーをなくせ！皆さんは、ミントオセンキーをご存知ですか。漢字で書くと「見んと押せん」キー、つまり「見ないと押せないキー」です。これは僕の造語で恐縮なのですが、要はホームポジションを崩し、一旦手元をチラ見しないと押せないキーのことです。ミントオセンキーには以下のようなものがあります。ESC(エスケープ)キー 矢印キー(<-(以上)->(以下)) 英語(US)配列の[`~キー(エンジニアは頻繁に使います) 見ての通り、非常によく使うキーが並んでいます。これは、スティーブ・ジョブズがMacBookやMagicKeyboardに仕掛けたワナ以外の何物でもありません。大丈夫。Macのキー配列は変えられるMacのキー配列を変えられる唯一のソフト、Karabiner(カラビナー)。下記のリンクからダウンロードできます。httpskarabinerelements.pqrs.orghttpskarabinerelements.pqrs.orgダウンロードしたら、以下の手順でアプリを開きます。⌘+Space(Spotlightサーチ)を押す．Karabinerと打つEnterキーを押すKarabinerまで打つと、KarabinerElementsとサジェストされるはず 設定は超簡単！KarabinerElementsの最初の画面アプリを開いたら、左のツールバーをご覧ください。ボタン沢山ありますね💦実はこのアプリ、本当に様々なことができます。KarabinerElementsのツールバー 一旦今日使うのは以下の2つのみです。上のSimpleModificationsはある1つのキーを別の他のキーに割り当てる設定をする場所です。下のComplexModificationsは複数のキーを同時に、押した書類を別の1つのキーに割り当てる設定をする場所です。最新のアプリやツールではミントオセンキーをショートカットキーから外す動きが起きている ショートカットキーに詳しい人は、ブラウザで前のページに戻る時あるとキーを押す習慣があると思います。しかし最近のツール、例えばNotionやArcブラウザでは`⌘+{`&nbsp;がデフォルトのページバックキーです。このように”ミントオセンキー”は生産性向上の現場から次第に駆逐されていると僕は考えています。ぜひ本稿で紹介したキーボード配列に変更し、更なる最適化ライフをお楽しみ下さい！！

## キーバインド一覧

生成日時: 2026-10-03 23:13

`.claude/skills/document-keybindings/scripts/extract-keybindings.py` が各設定ファイルから決定的に抽出した結果。設定ファイルを変更したら、このスクリプトを再実行して更新する(手動で編集しない)。

## Hyprland (ウィンドウマネージャ)

出典: `user/hypr/hyprland.lua`

| キー | 動作 |
| --- | --- |
| SUPER + 1 | Screenshot area |
| SUPER + 2 | Screenshot full screen |
| SUPER + 3 | Record area |
| SUPER + 4 | Record full screen |
| SUPER + 5 | Stop recording |
| SUPER + f | Brightness up |
| SUPER + b | Brightness down |
| SUPER + n | Volume down |
| SUPER + p | Volume up |
| SUPER + SHIFT + h | Move window left |
| SUPER + SHIFT + j | Move window down |
| SUPER + SHIFT + k | Move window up |
| SUPER + SHIFT + l | Move window right |
| SUPER + h | Focus left |
| SUPER + j | Focus down |
| SUPER + k | Focus up |
| SUPER + l | Focus right |
| SUPER + , | Toggle qutebrowser overlay |
| SUPER + SHIFT + ; | Browser (qutebrowser) |
| SUPER + Enter | Terminal |
| SUPER + m | Full screen |
| SUPER + q | Close window |

## foot (ターミナル)

出典: `user/hypr/foot.ini`

| キー | 動作 |
| --- | --- |
| Control+Shift+k | スクロールバックを1行上へ |
| Control+Shift+j | スクロールバックを1行下へ |
| Control+Shift+Page_Up | スクロールバックを1ページ上へ |
| Control+Shift+Page_Down | スクロールバックを1ページ下へ |

## qutebrowser (ブラウザ、Meta = Superキー)

出典: `user/browsers/qutebrowser.py`

| キー | コマンド | モード |
| --- | --- | --- |
| <alt-d> | download-clear | normal |
| <Ctrl-b> | config-cycle tabs.show always never | normal |
| <Ctrl-g> | mode-leave | passthrough |
| <Meta-j> | tab-next | normal |
| <Meta-k> | tab-prev | normal |
| <Meta-c> | fake-key <Ctrl-c> | normal / insert / caret |
| <Meta-v> | fake-key <Ctrl-v> | normal / insert / caret |
| j | scroll down | normal |
| k | scroll up | normal |
| h | scroll left | normal |
| l | scroll right | normal |

## Neovim (エディタ、<D-x> = Superキー)

出典: `user/nvim/init.lua`

| モード | キー | 動作 |
| --- | --- | --- |
| ノーマル | <D-\\> | Toggle terminal |
| ターミナル | <Esc> | `<C-\><C-n>` |
| ノーマル | <D-h> | `<C-w>h` |
| ノーマル | <D-j> | `<C-w>j` |
| ノーマル | <D-k> | `<C-w>k` |
| ノーマル | <D-l> | `<C-w>l` |
| ターミナル | <D-h> | `<C-\><C-n><C-w>h` |
| ターミナル | <D-j> | `<C-\><C-n><C-w>j` |
| ターミナル | <D-k> | `<C-\><C-n><C-w>k` |
| ターミナル | <D-l> | `<C-\><C-n><C-w>l` |
| ノーマル | <S-h> | `:BufferLineCyclePrev<CR>` |
| ノーマル | <S-l> | `:BufferLineCycleNext<CR>` |
