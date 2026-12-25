# Mettre l'application en ligne sur o2switch

Tout se fait dans cPanel et dans son Terminal. Dans les commandes, remplacez `anglais.votredomaine.fr` par votre adresse.

## Quelle base de données ?

**SQLite, prévue par défaut : rien à créer ni à configurer.** Elle suffit pour quelques dizaines d'utilisateurs.

Le PostgreSQL inclus chez o2switch ne convient pas : [leur FAQ](https://faq.o2switch.fr/cpanel/bases-de-donnees/postgresql/) annonce la version 9.6, sans mise à jour possible et probablement supprimée à l'avenir. Django exige la version 14. L'application accepte un PostgreSQL externe : voir « Utiliser PostgreSQL ».

MySQL et MariaDB ne conviennent pas : ils n'appliqueraient pas la règle « un seul test ouvert par personne ».

## 1. Récupérer le code

Dans cPanel, ouvrez « Terminal » :

    cd ~ && git clone https://github.com/devhyacinthe/english_learning_c2_objective.git objectif-c2

## 2. Préparer cPanel

1. Créez le (sous-)domaine, activez son certificat SSL, puis la redirection vers HTTPS. Sans HTTPS, ni la connexion ni le microphone ne fonctionnent.
2. Dans « Setup Python App », cliquez sur « Create Application » :

| Champ | Valeur |
|---|---|
| Python Version | la plus récente proposée, 3.10 minimum |
| Application Root | `objectif-c2` (jamais le dossier du domaine : il contiendra les comptes) |
| Application URL | votre (sous-)domaine |
| Application Startup File | `passenger_wsgi.py` |
| Application Entry Point | `application` |

Cliquez sur « Create », puis copiez la commande `source …` affichée en haut de la page.

## 3. Installer

Dans le Terminal, commencez par coller la commande `source …` copiée à l'étape 2. Elle ressemble à ceci, avec votre version de Python :

    source ~/virtualenv/objectif-c2/3.11/bin/activate && cd ~/objectif-c2

Puis :

    git checkout -- passenger_wsgi.py
    pip install -r requirements.txt

La première ligne rétablit le fichier de démarrage, au cas où cPanel l'aurait remplacé. Créez les réglages, en mettant votre adresse sans `https://`. Le code d'invitation est tiré au hasard et s'affiche à la fin :

    echo "SITE_HOSTS=anglais.votredomaine.fr" > .env
    echo "SIGNUP_CODE=$(python -c 'import secrets; print(secrets.token_urlsafe(12))')" >> .env
    chmod 600 .env
    cat .env

Créez la base et votre compte administrateur, puis redémarrez :

    python manage.py migrate
    python manage.py createsuperuser
    mkdir -p tmp && touch tmp/restart.txt

Ouvrez le site. S'il n'a pas changé, cliquez sur « Restart » dans « Setup Python App ». L'administration est à l'adresse `/admin/`.

## Mettre à jour

Envoyez d'abord vos changements sur GitHub (`git push`). Puis dans le Terminal, après la commande `source …` :

    git pull
    pip install -r requirements.txt
    python manage.py migrate
    touch tmp/restart.txt

Les comptes, les résultats et `.env` ne sont pas dans GitHub : ceux du serveur sont conservés. Créez les nouveaux audios sur votre ordinateur (`build_audio`), jamais sur le serveur, et envoyez-les aussi sur GitHub.

## Sauvegarder

Sur le serveur, après la commande `source …` :

    python -c "import sqlite3; sqlite3.connect('db.sqlite3').execute('VACUUM INTO \'copie.sqlite3\'')"
    mkdir -p media && tar czf ~/sauvegarde.tar.gz copie.sqlite3 media && rm copie.sqlite3

Téléchargez ensuite `sauvegarde.tar.gz` avec le gestionnaire de fichiers, puis supprimez-le du serveur.

## Utiliser PostgreSQL

Il faut un PostgreSQL 14 ou plus, hébergé ailleurs, par exemple chez Neon (offre gratuite limitée). Les comptes et les résultats seront alors stockés chez ce prestataire : choisissez une région en Europe.

**Vérifiez d'abord que le serveur o2switch peut le joindre.** Le port 5432 ne figure pas parmi [ceux qu'o2switch permet d'ouvrir](https://faq.o2switch.fr/cpanel/outils/exception-parefeu/). Sur le serveur, avec l'adresse donnée par le prestataire :

    timeout 5 bash -c '</dev/tcp/ADRESSE_POSTGRESQL/5432' && echo OUVERT || echo BLOQUE

Si la réponse est `BLOQUE`, restez sur SQLite. Si elle est `OUVERT`, à la place de `migrate` à l'étape 3 :

    pip install -r requirements-postgres.txt
    nano .env

Ajoutez cette ligne. Dans le mot de passe, les caractères spéciaux doivent être encodés (`@` devient `%40`) :

    DATABASE_URL=postgresql://utilisateur:motdepasse@ADRESSE_POSTGRESQL:5432/base?sslmode=require

Reprenez ensuite à `python manage.py migrate`.

Pour garder les comptes d'une base SQLite déjà en service, exportez-les **avant** d'ajouter `DATABASE_URL` :

    python -X utf8 manage.py dumpdata auth.user training --output donnees.json

Puis, après `migrate`, sans relancer `createsuperuser` :

    python -X utf8 manage.py loaddata donnees.json && rm donnees.json

## En cas de problème

| Symptôme | Solution |
|---|---|
| `git pull` refuse à cause de changements locaux | `git status` montre les fichiers modifiés sur le serveur ; `git checkout -- FICHIER` rétablit celui de GitHub. |
| `No module named 'pysqlite3'` | Le SQLite du serveur est trop ancien : `pip install pysqlite3-binary`, puis reprenez à `migrate`. |
| « Bad Request (400) » | `SITE_HOSTS` ne correspond pas à l'adresse du site. Corrigez `.env`, puis redémarrez. |
| « It works! » ou page de démonstration | `passenger_wsgi.py` a été recréé par cPanel : `git checkout -- passenger_wsgi.py`, puis redémarrez. |
| Connexion refusée (403, CSRF) | Le site est ouvert en `http://` : utilisez `https://`. |
| Page d'erreur sans détail | Consultez « Erreurs » dans cPanel ou `stderr.log` dans le dossier de l'application. |
| `PostgreSQL 14 or later is required` | Le serveur PostgreSQL est trop ancien, comme celui d'o2switch. |
| Mot de passe oublié | `python manage.py changepassword NOM` |
