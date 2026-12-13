import subprocess
from datetime import datetime

NOM_TUNNEL = "site-a-vers-site-b"
FICHIER_LOG = "/var/log/check_tunnel.log"


def tunnel_actif():
    resultat = subprocess.run(["ipsec", "statusall"], capture_output=True, text=True)
    sortie = resultat.stdout
    return "ESTABLISHED" in sortie and "INSTALLED" in sortie


def ecrire(message):
    maintenant = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ligne = maintenant + " : " + message
    print(ligne)
    with open(FICHIER_LOG, "a") as fichier:
        fichier.write(ligne + "\n")


if tunnel_actif():
    ecrire("tunnel actif")
else:
    ecrire("ALERTE tunnel tombé, tentative de relance")
    subprocess.run(["ipsec", "up", NOM_TUNNEL], capture_output=True, text=True)
    if tunnel_actif():
        ecrire("tunnel relancé avec succès")
    else:
        ecrire("ECHEC de la relance du tunnel")
