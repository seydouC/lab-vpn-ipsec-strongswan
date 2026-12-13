# Lab VPN site-à-site IPsec (strongSwan)

Deux sites simulés sous VMware Workstation, reliés par un tunnel VPN IPsec (IKEv2, clé pré-partagée). Chaque site a une passerelle Ubuntu avec strongSwan.

## Schéma

```
Site A 192.168.10.0/24                        Site B 192.168.20.0/24
   LAN-A ── gw-a ══════ tunnel IPsec ══════ gw-b ── LAN-B
       192.168.10.1 | 10.0.0.1   WAN-AB   10.0.0.2 | 192.168.20.1
```

## Plan d'adressage

| Machine | VM dans VMware | Interface | Segment | Adresse |
|---|---|---|---|---|
| gw-a | Ubuntu-SiteA | ens37 | WAN-AB | 10.0.0.1/24 |
| gw-a | Ubuntu-SiteA | ens38 | LAN-A | 192.168.10.1/24 |
| gw-b | Ubuntu-SiteB | ens37 | WAN-AB | 10.0.0.2/24 |
| gw-b | Ubuntu-SiteB | ens38 | LAN-B | 192.168.20.1/24 |

L'interface `ens33` (NAT) sert uniquement à installer les paquets.

## Outils

VMware Workstation, Ubuntu, strongSwan 6.0.4, NetworkManager, tcpdump (Wireshark à venir).

## Étapes

1. [Création de la VM du site A](01-creation-vm-site-a/)
2. [Installation de strongSwan et routage](02-strongswan-routage/)
3. [Ajout des interfaces réseau](03-interfaces-reseau/)
4. [Adressage IP](04-adressage-ip/)
5. [Passerelle du site B](05-passerelle-site-b/)
6. [Configuration du tunnel](06-configuration-tunnel/)
7. [Vérification et chiffrement](07-verification-chiffrement/)
8. [Analyse du tunnel avec Wireshark](08-analyse-wireshark)
9. [Supervision du tunnel avec Python et cron](09-scripts-python)
