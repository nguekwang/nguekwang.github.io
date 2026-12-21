---
title: QUIC(+UDP)
genre: computers
---

**q**uick **U**DP **i**nternet **c**onnections

UDP(port_numberでapplication識別、checksumでデータ破損チェック)+QUICで1つのtransport protocolの役割果たす。

- verification, encryption
    
    TCPより堅牢。
    
- low-latency_connection management
    
    TCP上で暗号化したHTTPを使う場合、TCPのconnection_managementをTLSのhandshakeが別々に必要だった。QUICではこの2つを同時に行う。
    
- multiplexing
    
    TCPで扱うのは1conection, 1streamだが、QUICでは1conectionでmultiple_streamを行う。
    
    UDPのport_numberを有効に利用でき、NATの負担を減らす
    
- retransmission
    
    TCPよりもきめ細かくラウンドトリップ時間を計画し、高精度な再送処理を行う。
    
- retransmission_control, connection_level-flow_control
    
    TCPは一つconectionで1つのstreamを扱うので、packetの喪失が起こると通信が止まる。
    
    QUICでは、1つのconectionでmultiple_streamをcontrolする。
    
- migration of connection
    
    IP_adressが変わった時にconectionが維持される。
    

<aside>
 【UDPを使う理由】
実際のインターネット上で実験しながら拡張が必要。
NATやファイアウォールが使われているので、

</aside>
