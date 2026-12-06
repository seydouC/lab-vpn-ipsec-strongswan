# Étape 5 : Passerelle du site B

Création de la VM `Ubuntu-SiteB` (`gw-b`) par clonage complet de `Ubuntu-SiteA` dans VMware Workstation (*Manage → Clone → Create a full clone*). La carte WAN reste sur le segment `WAN-AB`, partagé avec le site A, et la carte LAN passe sur un nouveau segment `LAN-B`.

Carte 2 sur le segment `WAN-AB` :

![Carte 2 : WAN-AB](vmware-siteb-carte2-wan-ab.png)

Carte 3 sur le segment `LAN-B` :

![Carte 3 : LAN-B](vmware-siteb-carte3-lan-b.png)

## Adapter le clone

Le clone reprend tout de `gw-a`. On change le nom d'hôte, l'identifiant de la machine, les adresses IP et le nom du profil réseau LAN :

```bash
sudo hostnamectl set-hostname gw-b
sudo rm /etc/machine-id
sudo systemd-machine-id-setup
sudo nmcli con mod WAN-AB ipv4.addresses 10.0.0.2/24
sudo nmcli con mod LAN-A ipv4.addresses 192.168.20.1/24
sudo nmcli con mod LAN-A connection.id LAN-B
sudo systemctl reboot -i
```

## Résultat

Après redémarrage, `gw-b` a bien `10.0.0.2/24` sur `ens37` et `192.168.20.1/24` sur `ens38` :

![Adresses de gw-b](gwb-ip-br-a.png)

Un ping vers `10.0.0.1` (`gw-a`) aboutit sans perte : les deux passerelles se voient sur le réseau WAN simulé.

![Ping de gw-b vers gw-a](gwb-ping-gwa.png)
