# Étape 8 : Analyse du tunnel avec Wireshark

Objectif : observer ce qui passe réellement sur le réseau WAN (WAN-AB) et vérifier que le tunnel IPsec négocie puis chiffre bien les données.

## Capture

Sur gw-a, capture sur l'interface WAN (ens37, 10.0.0.1) :

    sudo tcpdump -i ens37 -w /tmp/tunnel.pcap 'esp or udp port 500 or udp port 4500'

Pendant la capture, le tunnel est redémarré pour observer la négociation, puis 4 pings sont envoyés depuis le LAN A :

    sudo ipsec restart
    ping -c 4 -I 192.168.10.1 192.168.20.1

Résultat : 18 paquets capturés, 0 perdu. Le fichier est ouvert dans Wireshark.

## 1. Négociation IKE (filtre `isakmp`)

![Négociation IKE](wireshark-ike.png)

- `IKE_SA_INIT` : échange des algorithmes (AES-256, SHA-256, MODP2048) et Diffie-Hellman.
- `IKE_AUTH` : authentification des deux passerelles avec la clé pré-partagée, puis création du tunnel.
- `INFORMATIONAL` : message d'arrêt de l'ancien tunnel lors du `ipsec restart`.

## 2. Données chiffrées (filtre `esp`)

![Paquet ESP](wireshark-esp.png)

- Les paquets ESP circulent entre 10.0.0.1 et 10.0.0.2 uniquement.
- Aucune adresse 192.168.x.x n'apparaît : les adresses des PC sont chiffrées dans ESP.
- Les SPI vus dans Wireshark (`0xc263fda3` et `0xc0748ad4`) sont les mêmes que dans `ipsec statusall`.
- Seuls le SPI et le numéro de séquence sont lisibles. Le reste du paquet est illisible.

## Conclusion

Le tunnel négocie correctement (IKEv2), puis le trafic entre les deux sites est transporté chiffré (ESP) sur le WAN.
