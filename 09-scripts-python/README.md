# Étape 9 : Supervision du tunnel avec un script Python

Objectif : surveiller le tunnel automatiquement, le relancer s'il tombe et garder une trace datée de chaque vérification.

## Le script : `check_tunnel.py`

Le script, lancé sur gw-a :

1. exécute `ipsec statusall` et cherche `ESTABLISHED` et `INSTALLED` ;
2. si le tunnel est actif, écrit `tunnel actif` ;
3. sinon, écrit une alerte, relance le tunnel avec `ipsec up site-a-vers-site-b`, puis vérifie qu'il est revenu ;
4. écrit chaque résultat, avec la date et l'heure, dans `/var/log/check_tunnel.log`.

## Exécution automatique avec cron

Le script est lancé toutes les 5 minutes par la table cron de root (`sudo crontab -e`) :

    PATH=/usr/sbin:/usr/bin:/sbin:/bin
    */5 * * * * /usr/bin/python3 /home/meyes/scripts/check_tunnel.py >> /var/log/check_tunnel_cron.err 2>&1

La ligne `PATH` est nécessaire : cron ne connaît pas `/usr/sbin`, où se trouve la commande `ipsec`.

## Test

Le tunnel est coupé volontairement (`sudo ipsec down site-a-vers-site-b`) puis on n'intervient plus. Au passage suivant de cron, le script détecte la coupure, relance le tunnel et l'écrit dans le journal.

![Journal de supervision](supervision-log.png)

- `22:32:37` : coupure manuelle du tunnel ;
- `22:35:01` : alerte, tentative de relance, puis `tunnel relancé avec succès`, écrits automatiquement par cron.

## Limites

- Le script ne tourne que lorsque la VM est allumée.
- Si l'autre passerelle est éteinte, la relance échoue : le script écrit alors `ECHEC de la relance du tunnel`.
