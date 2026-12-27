---
title: Virtualization(Virtual Machine)
genre: computers
---

# Goal

* 今のOSや環境を壊さずに別の実行環境を用意すること
* リソースを効率的に使うこと
* 環境を分離すること
* 柔軟に運用すること

# History



ホストOS上で独立したプロセスとして実行されるアプリケーション環境。OSの基本コマンドやアプリケーションの実行バイナリやライブラリなど実行環境全体をパッケージ化する。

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
- ここでのプロセッサー数とは何？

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

# Virtualization of OS
>  virtualization of OS: use of SW to build a virtual layer over the HW so that the sys-HW work more effectively
hyper-V
WSL, WSL2
virtual box
Host-OS: physical
Guest-OS: virtual
Container-like virtualenv
Docker makes use of kernel of host-OS and pretend if there were physical OS
1. 環境が原因のエラーが消える。
2. OSの指定・ミドルウェアのインストール環境設定がコード化されているので、再利用・バージョン管理・配布が用意。Docker file(light) Infrastructure as Code
3. AWS GCB Azue kubernetesを使うとより便利
4. Docker Hubで公開されたイメージを利用する
