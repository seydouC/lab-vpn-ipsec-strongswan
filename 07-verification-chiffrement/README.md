# Étape 7 : Vérification du tunnel et du chiffrement

## État du tunnel

La commande `sudo ipsec statusall` sur chaque passerelle montre une association IKE `ESTABLISHED` (clé pré-partagée, AES-256, SHA-256, MODP 2048) et un tunnel de données `INSTALLED, TUNNEL` entre `192.168.10.0/24` et `192.168.20.0/24`.

Sur `gw-a` :

![Statut du tunnel sur gw-a](statut-gw-a.png)

Sur `gw-b` :

![Statut du tunnel sur gw-b](statut-gw-b.png)

Les SPI changent à chaque négociation du tunnel : ceux-ci diffèrent de ceux de la capture `tcpdump` plus bas, prise lors d'une session précédente.

## Test de connectivité entre les deux sites

On teste avec un ping entre les adresses LAN des deux passerelles. L'option `-I` force l'adresse source : la règle du tunnel ne concerne que le trafic entre `192.168.10.0/24` et `192.168.20.0/24`. Sans `-I`, le ping partirait avec l'adresse WAN (`10.0.0.x`) et ne passerait pas dans le tunnel.

De `gw-a` vers `gw-b` :

```bash
ping -c 3 -I 192.168.10.1 192.168.20.1
```

![Ping de gw-a vers gw-b](ping-a-vers-b.png)

De `gw-b` vers `gw-a` :

```bash
ping -c 3 -I 192.168.20.1 192.168.10.1
```

![Ping de gw-b vers gw-a](ping-b-vers-a.png)

Les deux pings aboutissent sans perte : le trafic circule dans les deux sens.

## Preuve du chiffrement

Capture du trafic sur `gw-a` pendant un ping :

```bash
sudo tcpdump -i any esp
```

![Trafic ESP](trafic-esp.png)

On voit des paquets **ESP** entre `10.0.0.1` et `10.0.0.2`, avec leurs numéros de séquence, et non des paquets ICMP lisibles : le trafic entre les deux sites traverse le réseau WAN simulé chiffré. Les deux SPI de la capture (`c107d40f` et `c971f7b3`) sont ceux du tunnel établi à l'étape 6.
