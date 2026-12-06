# Étape 6 : Configuration du tunnel IPsec

Tunnel IPsec site-à-site IKEv2 entre `gw-a` (`10.0.0.1`) et `gw-b` (`10.0.0.2`), avec strongSwan (`strongswan-starter`). Les deux passerelles s'authentifient par clé pré-partagée. Le tunnel protège le trafic entre `192.168.10.0/24` (site A) et `192.168.20.0/24` (site B).

## Algorithmes

| Paramètre | Valeur | Rôle |
|---|---|---|
| `ike` | `aes256-sha256-modp2048` | Phase IKE : chiffrement AES-256, intégrité SHA-256, échange de clés Diffie-Hellman 2048 bits |
| `esp` | `aes256-sha256` | Chiffrement et intégrité des paquets de données dans le tunnel |

Le `!` en fin de ligne impose ces algorithmes : aucun autre n'est accepté.

## Configuration de gw-a

Fichier `/etc/ipsec.conf` :

```
config setup

conn site-a-vers-site-b
    keyexchange=ikev2
    authby=secret
    type=tunnel
    left=10.0.0.1
    leftid=10.0.0.1
    leftsubnet=192.168.10.0/24
    right=10.0.0.2
    rightid=10.0.0.2
    rightsubnet=192.168.20.0/24
    ike=aes256-sha256-modp2048!
    esp=aes256-sha256!
    auto=start
```

## Configuration de gw-b

La configuration est le miroir de celle de `gw-a` : `left` et `right` sont inversés.

```
config setup

conn site-b-vers-site-a
    keyexchange=ikev2
    authby=secret
    type=tunnel
    left=10.0.0.2
    leftid=10.0.0.2
    leftsubnet=192.168.20.0/24
    right=10.0.0.1
    rightid=10.0.0.1
    rightsubnet=192.168.10.0/24
    ike=aes256-sha256-modp2048!
    esp=aes256-sha256!
    auto=start
```

## Clé pré-partagée

Le fichier `/etc/ipsec.secrets` contient la même ligne sur les deux passerelles (la clé réelle n'est volontairement pas publiée) :

```bash
KEY='CLE_A_REMPLACER'
echo "10.0.0.1 10.0.0.2 : PSK \"$KEY\"" | sudo tee /etc/ipsec.secrets > /dev/null
sudo chmod 600 /etc/ipsec.secrets
sudo systemctl restart strongswan-starter
```

## Résultat

Le tunnel s'établit : authentification par clé pré-partagée réussie, puis création du tunnel de données entre `192.168.10.0/24` et `192.168.20.0/24`.

![Tunnel établi](tunnel-etabli.png)
