# Étape 4 : Adressage IP

## Identifier les interfaces

Pour savoir quelle interface Ubuntu correspond à quelle carte VMware, on compare les adresses MAC : celle affichée dans VMware (*Network Adapter → Advanced…*) et celle vue dans Ubuntu avec `ip -br link`.

| Carte VMware | Segment | Adresse MAC | Interface Ubuntu |
|---|---|---|---|
| Network Adapter 2 | WAN-AB | 00:0C:29:CA:BA:CE | ens37 |
| Network Adapter 3 | LAN-A | 00:0C:29:CA:BA:D8 | ens38 |

Adresses MAC vues depuis Ubuntu :

![ip -br link](mac-ip-br-link.png)

Adresse MAC de la carte 2 dans VMware :

![MAC de la carte 2](mac-vmware-carte2.png)

## Configuration des adresses

Adresses statiques avec NetworkManager : `10.0.0.1/24` sur `ens37` (WAN) et `192.168.10.1/24` sur `ens38` (LAN).

```bash
sudo nmcli con add type ethernet ifname ens37 con-name WAN-AB ipv4.method manual ipv4.addresses 10.0.0.1/24 ipv6.method disabled connection.autoconnect-priority 100
sudo nmcli con add type ethernet ifname ens38 con-name LAN-A ipv4.method manual ipv4.addresses 192.168.10.1/24 ipv6.method disabled connection.autoconnect-priority 100
sudo nmcli con up WAN-AB
sudo nmcli con up LAN-A
```

Aucune passerelle par défaut n'est configurée sur ces deux cartes : l'accès à internet reste assuré par `ens33` (NAT).

## Résultat

![Adresses des interfaces](adressage-ip-br-a.png)
