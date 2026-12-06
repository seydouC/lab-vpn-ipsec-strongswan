# Étape 3 : Ajout des interfaces réseau

Ajout de deux cartes réseau à la VM `Ubuntu-SiteA` (`gw-a`) dans VMware Workstation, en plus de la carte NAT d'origine :

- carte 2 sur le segment LAN `WAN-AB` : le réseau WAN simulé, partagé avec le site B ;
- carte 3 sur le segment LAN `LAN-A` : le réseau interne du site A.

La carte NAT reste utilisée pour installer les paquets.

## Réglages VMware

Carte 2 sur le segment `WAN-AB` :

![Carte 2 : WAN-AB](vmware-carte2-wan-ab.png)

Carte 3 sur le segment `LAN-A` :

![Carte 3 : LAN-A](vmware-carte3-lan-a.png)

## Interfaces vues depuis Ubuntu

Les trois interfaces apparaissent : `ens33` (NAT, avec une adresse) et `ens37`, `ens38` (pas encore d'adresse IPv4) :

![Interfaces réseau](interfaces-ip-br-a.png)
