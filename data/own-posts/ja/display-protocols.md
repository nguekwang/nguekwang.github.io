---
title: ディスプレイサーバを選ぼう！
genre: linux
---

「Linuxを入れて人生変えよう」シリーズ
X11とWaylandの二種類があります。
## 概要
X11は1984年にできた、古いものです。Waylandは2008年にできた、新しいものです。

X11は異なるマシンのアプリのGUIのを自分のマシンの画面に描画できますが、Waylandは分離されており、外部ツールを必要とします。よって、セキュリティに関しては、X11は弱く、Waylandは強いと言えます。
X11は遅く、Waylandは速いです。

### カスタマイズや使えるアプリの選択肢の多さ
X11は歴史が長く豊富な選択肢がありますが、Waylandに関してはまだ選択肢が少ないです。

### 設定のシンプルさ
X11は歴史が長い分設定方法が複雑で、Waylandは歴史が短いですがシンプルに設定することができます。

### X11 (X.Org):
- Old, complex, and feature-rich.
- Uses a client-server model where the X server handles input/output, and applications are clients.               
- Allows network transparency (run apps remotely).Poor security model (any client can snoop on or inject input into others)

### Wayland:
- Modern, simpler design.
- Compositing is built-in; no need for an external compositor like Compiz.
- No network transparency by default (but possible with tools like Waypipe).Stronger isolation (clients can’t spy on each other by design)

## Performance & Latency 
- X11:
  - Higher latency due to legacy architecture and indirect rendering.
  - More overhead, especially with modern GPUs and high-refresh-rate displays.
- Wayland:
  - Lower latency and better performance.
  - Direct communication between clients and the compositor (e.g., Mutter, KWin, Weston).

##  Compositing
- X11:
  - Optional and external (e.g., via Compton, Compiz).                                                              
  - Can be inconsistent or buggy.                                                                                   
- Wayland:
  - Mandatory and integrated.                                                                                       
  - Smoother and more consistent visual effects.                                                                    

##  5. Tool & Driver Support                                                                                      
- X11:                                                                                                              
  - Broad compatibility — works with older and current applications.                                                
  - Still required for some apps (especially legacy ones).                                                          
- Wayland:                                                                                                          
  - Growing support, but not 100%.                                                                                  
  - May need XWayland (a compatibility layer) to run X11 apps.                                                      
##  6. Configuration
- X11:
- Highly configurable via xorg.conf, xrandr, etc.
- Complex but flexible.
- Wayland:
  - Less configurable via command line.
  - Relies more on DE tools and compositor settings.
Compositing
External & optional
Built-in & mandatory

---

## GUI スタックの構成要素（補足）

# GUIについて

## 概要
```md
1. GUIアプリ
    ↓↑
2. ディスプレイサーバ
    ↓↑
3. ディスプレイハードウェア
```

## 詳細
### GUIアプリの中でUIツールキットをインポートして使う
- GUIアプリ
- UIツールキット(GTK, QT)

### ウィンドウシステム/ディスプレイサーバ、コンポジタ
Waylandではコンポジタが内蔵されている。

#### X11のプロトコルに従ったパッケージ
- GNOME
- KDE Plasma

#### Waylandのプロトコルに従ったパッケー
- Hyprland

### ディスプレイハードウェア
#### 入力機器
マウス

#### 出力機器
スクリーン

### クリップボード
バッファ
guiで担保
