---
title: vm
genre: computers
---

## docker
## docker_hub
# DockerHubを開く
DockerHubを開いていないと、Dockerデーモンというソフトが実行されません。Dockerデーモンが動作することで、Terminal上で`docker`コマンドを使うことができます。
## overview
1. **image**(設計書)
2. **container**(実際に作られたもの/作っては削除する)
3. **compose**(containerが複数で一つの機能を果たすもの)
4. **network**:コンテナ同士を繋ぐもの
5. **volume**: containerが使う外部のデータやモジュール(データ保管庫)

# Dockerfileを書く


`docker build -t IMAGE-NAME:TAG -f MYDOCKERFILE PATH/to/Dockerfile`
**image**
`docker iamgpe|container`


# Dockerfile


## `FROM`


image


## `WORKDIR`


/


# image


```bash
docker image ls
docker image build # Type1: make iamge by myself
docker image pull # Type2: use image downloaded from DockerHub
docker image rm

docker image push # upload the local image to DockerHub
```


```bash
# during iamge being run
exit
```


# container


```bash
docker container run <image-name> # Run instance of image
docker container stop <container-name> # Stop the instance running
docker container start <container-name> # Restart the interrupted instance
docker container rm <container-name> # Stop the 
docker container kill <container-name> # Kill forcefully the container process
```


## compose


```bash
docker compose up # same with `docker container run`
docker compose run # 
docker compose stop # same with `docker container stop`
docker compose start # same with container
docker compose down
```


```yaml
version: '3.8'

services:
	web: nginx:latest
		container_name: web_server
			- "8080.80"
		volumes:
			- ./html:/usr/share/nginx/html
		networks:
			- app_network
	db:
		image: mysql:5.7
		container_name: mysql_db
		environment:
			MYSQL_ROOT_PASSWORD: example
			MYSQL_DATABASE: my_database
volumes:
	- mysql_data:/var/lib/mysql
networks:
	- app_network
```


# vm

- ここでのプロセッサー数とは何？EFIとは何？

    `![Untitled](/b/cs/hardware-vm.png)`


    EFI stands for **Extensible Firmware Interface**. It is a type of firmware interface for computers, designed as a replacement for the older BIOS (Basic Input/Output System). EFI was developed by Intel and later evolved into the Unified Extensible Firmware Interface (UEFI), which is now widely used in modern computers.


    EFI/UEFI provides a more flexible and powerful environment for booting an operating system, supporting larger hard drives, faster boot times, and a more user-friendly interface compared to traditional BIOS. It also includes additional security features, such as Secure Boot.


    A **firmware interface** is a layer of software that sits between the computer's hardware (such as the CPU, memory, and storage devices) and the operating system (OS). It provides the necessary code and routines to initialize and control the hardware components when the computer is powered on and before the operating system loads. The firmware interface also provides a platform for the OS to interact with the hardware.


    There are two main types of firmware interfaces commonly used in computers:

    1. **BIOS (Basic Input/Output System):** The traditional firmware interface found in older computers. BIOS initializes the hardware and loads the bootloader or operating system from the storage device.
    2. **UEFI (Unified Extensible Firmware Interface):** The modern replacement for BIOS, offering a more advanced and flexible interface. UEFI supports larger storage devices, faster boot times, a graphical user interface, and additional features like Secure Boot, which helps protect the system from malware.

    The firmware interface is crucial because it allows the computer to start up, configure hardware settings, and load the operating system.

# vm_history


## layout: '@layout/Layout.astro'


ホストOS上で独立したプロセスとして実行されるアプリケーション環境。OSの基本コマンドやアプリケーションの実行バイナリやライブラリなど実行環境全体をパッケージ化する。







`![2b18e669fe41-20240514.png](https://storage.googleapis.com/zenn-user-upload/2b18e669fe41-20240514.png)`


`![ef895bd46788-20240514.png](https://storage.googleapis.com/zenn-user-upload/ef895bd46788-20240514.png)`


`![8e7da323b5c8-20240514.png](https://storage.googleapis.com/zenn-user-upload/8e7da323b5c8-20240514.png)`


`![85b12aa8591b-20240514.png](https://storage.googleapis.com/zenn-user-upload/85b12aa8591b-20240514.png)`


`![87bec6388b20-20240514.png](https://storage.googleapis.com/zenn-user-upload/87bec6388b20-20240514.png)`


### メリット


### ソフトウェア開発の面から

- ハードウェア環境の確保や開発環境のインストールのような非本質的な作業が不要になる。
- アプリケーション単位で分離して開発できる。
- 開発環境の作成・廃棄を容易に行える

### 運用管理の面から

- IaaS, PaaSが進む
- DevOps, Immutable Infrastructureの実現

->ハード面を気にせず、開発・運用ができる


### デメリット

virtual box つかうことがあるかもじゃけ、しっておいて。

# Virtualization of OS

<aside>
 virtualization of OS: use of SW to build a virtual layer over the HW so that the sys-HW work more effectively

</aside>


hyper-V


WSL2


WSL


virtual box


Host-OS: physical
Guest-OS: virtual


Container-like virtualenv


Docker makes use of kernel of host-OS and pretend if there were physical OS

1. 環境が原因のエラーが消える。
2. OSの指定・ミドルウェアのインストール環境設定がコード化されているので、再利用・バージョン管理・配布が用意。Docker file(light) Infrastructure as Code
3. AWS GCB Azue kubernetesを使うとより便利
4. Docker Hubで公開されたイメージを利用する
