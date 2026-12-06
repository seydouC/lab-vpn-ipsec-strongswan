# Étape 2 : Installation de strongSwan et routage

Installation de strongSwan 6.0.4 sur `gw-a` avec le paquet `strongswan-starter` (configuration par `/etc/ipsec.conf`). Le routage IPv4 est activé de façon persistante pour que la machine puisse transférer les paquets entre ses réseaux. Le pare-feu `ufw` est inactif et le service `strongswan-starter` est actif et lancé au démarrage.

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install -y strongswan-starter
echo "net.ipv4.ip_forward=1" | sudo tee /etc/sysctl.d/99-forwarding.conf
sudo sysctl --system
```

## Vérifications

Version de strongSwan :

![Version de strongSwan](strongswan-version.png)

Routage IPv4 activé (`1`) et pare-feu `ufw` inactif :

![Routage activé et ufw inactif](routage-ip-forward.png)

Service actif :

![Service strongSwan actif](service-strongswan.png)
