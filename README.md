# <p align="center"><img src="images/logo@2x.png" alt="Domolink Alarm Logo" width="120"><br>🚨 Domolink Alarm</p>

[![Documentation Officielle](https://img.shields.io/badge/Documentation-socratemobile.fr-06b6d4.svg?logo=googlechrome&logoColor=white)](https://socratemobile.fr/integration.html?id=domolink-alarm)

> 🌐 **Site officiel & Documentation complète** : Retrouvez le guide d'installation pas à pas, les entités supportées et les exemples d'automatisations sur [socratemobile.fr](https://socratemobile.fr/integration.html?id=domolink-alarm).


<p align="center">
  <strong>La centrale d'alarme intelligente la plus puissante, complète et modulaire jamais conçue pour Home Assistant.</strong><br>
  <em>Sécurité certifiable NF A2P • Multi-Cloud & NAS • Apple CarPlay & Android Auto • Rapports PDF SHA-256</em>
</p>

<p align="center">
  <a href="https://github.com/SocrateMobile/Domolink-Alarm/releases"><img src="https://img.shields.io/github/v/release/SocrateMobile/Domolink-Alarm?style=for-the-badge&color=f59e0b&label=Version" alt="Version"></a>
  <a href="https://github.com/SocrateMobile/Domolink-Alarm/actions"><img src="https://img.shields.io/github/actions/workflow/status/SocrateMobile/Domolink-Alarm/validate.yml?branch=main&style=for-the-badge&label=CI%20Validation&color=10b981" alt="CI Status"></a>
  <a href="https://hacs.xyz"><img src="https://img.shields.io/badge/HACS-Custom%20%26%20Default-orange.svg?style=for-the-badge" alt="HACS"></a>
  <a href="https://www.home-assistant.io"><img src="https://img.shields.io/badge/Home%20Assistant-2024.1%2B-blue?style=for-the-badge&logo=home-assistant" alt="HA Version"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/SocrateMobile/Domolink-Alarm?style=for-the-badge&color=64748b" alt="Licence"></a>
  <a href="https://buymeacoffee.com/Socrate"><img src="https://img.shields.io/badge/Buy%20Me%20A%20Coffee-Socrate-FFDD00?style=for-the-badge&logo=buy-me-a-coffee&logoColor=000000" alt="Buy Me A Coffee"></a>
</p>

---

<p align="center">
  <img src="images/dashboard_preview.png" alt="Tableau de bord Domolink Alarm" width="860" style="border-radius:16px; box-shadow:0 20px 40px rgba(0,0,0,0.5);">
</p>

---

## 🚀 Nouveautés de la Version 3.0.1

[![Buy Me A Coffee](https://img.buymeacoffee.com/button-api/?text=Buy+me+a+coffee&emoji=☕&slug=Socrate&button_colour=FFDD00&font_colour=000000&font_family=Poppins&outline_colour=000000&coffee_colour=ffffff)](https://www.buymeacoffee.com/Socrate)

- **Correction de la sauvegarde des paramètres (Compatibilité Home Assistant 2024.10+ / DEV)** :
  - Déclaration explicite du schéma de validation (`schema=vol.Schema({}, extra=vol.ALLOW_EXTRA)`) sur `update_settings` et l'ensemble des services d'administration (`async_register_admin_service`), résolvant l'erreur de validation `not a valid option at 'name'` lors de la sauvegarde.
- **Diagnostic et Test Google Drive en temps réel** :
  - Support de la transmission immédiate des identifiants et de l'URL Webhook saisis dans le formulaire vers le service `test_google_drive`, permettant de tester la connexion avant même l'enregistrement de la configuration.

## 🚀 Nouveautés de la Version 0.9.95

[![Buy Me A Coffee](https://img.buymeacoffee.com/button-api/?text=Buy+me+a+coffee&emoji=☕&slug=Socrate&button_colour=FFDD00&font_colour=000000&font_family=Poppins&outline_colour=000000&coffee_colour=ffffff)](https://www.buymeacoffee.com/Socrate)

- **Désarmement par Géolocalisation interne** :
  - Correction de l'auto-désarmement par présence / géolocalisation (`_async_handle_person_changed`) via `async_internal_disarm("Géolocalisation")`, évitant l'erreur de validation PIN lorsque des codes utilisateurs sont configurés.

## 🚀 Nouveautés de la Version 0.9.94

[![Buy Me A Coffee](https://img.buymeacoffee.com/button-api/?text=Buy+me+a+coffee&emoji=☕&slug=Socrate&button_colour=FFDD00&font_colour=000000&font_family=Poppins&outline_colour=000000&coffee_colour=ffffff)](https://www.buymeacoffee.com/Socrate)

- **Conformité HACS & Sécurité Renforcée** :
  - **Stockage Médias Authentifié & Signature à la Demande** : Les captures photos et vidéos d'intrusion sont stockées hors du dossier public `www` (`/config/domolink_alarm_media/`), exposées sous forme de chemins neutres dans l'état et servies exclusivement via une vue HTTP authentifiée (`/api/domolink_alarm/media/...`) avec signature éphémère à la demande dans le panneau (`auth/sign_path`).
  - **Zéro Stockage PIN Navigateur** : Suppression complète du stockage local de code PIN dans le navigateur (`localStorage`) pour garantir que les codes ne résident jamais côté client.
  - **Contrôle d'Accès Administrateur Strict** : Vérification stricte des privilèges administrateur sur les services de diagnostic et de configuration (`test_ftp`, `test_webdav`, `test_google_drive`, `reveal_secret`, `generate_incident_report`), et isolation des identifiants stockés lors des tests d'hôtes personnalisés.
  - **Programmation Horaire & I/O Asynchrone** : Utilisation des méthodes internes d'armement/désarmement pour la planification horaire et exécution de toutes les opérations de fichiers (y compris la résolution de chemins `realpath`) en tâche de fond (`async_add_executor_job`) avec mise en cache de la médiathèque.

## 🚀 Nouveautés de la Version 0.9.81

- **Architecture Modulaire Réécrite & Découplée** :
  - Décomposition du moteur en 5 sous-gestionnaires spécialisés et autonomes : `CloudUploader` (FTPS, SFTP, WebDAV, GDrive, Telegram), `MediaManager` (snapshots, flux 30s, surveillance MP4 et purge FIFO intelligente), `NotificationManager` (Push Companion, SMS Free, iCloud Find My, failover GSM), `PresenceSimulator` (rejeu J-7 avec gigue temporelle) et `GeofenceManager` (proximité GPS et rappels avec snooze).
- **Sécurité Cryptographique Renforcée (PBKDF2-HMAC-SHA256)** :
  - Hachage salé des codes PIN et du code de contrainte (100 000 itérations).
  - Validation en temps constant pour contrer les attaques temporelles (*timing attacks*).
  - **Auto-migration transparente** : Vos codes existants sont automatiquement et instantanément convertis au format sécurisé dès leur première saisie.
- **Protection Totale contre les Fuites de Secrets** :
  - Masquage intégral (`••••••••`) de tous les identifiants et tokens dans les attributs d'état, flux WebSocket et logs MQTT/système.
  - Protection contre les attaques *Path Traversal* sur les fichiers médias.
  - Validation stricte des certificats TLS par défaut sur les flux FTPS avec option explicite pour certificats locaux auto-signés.
- **Suite Complète de 21 Tests Automatisés** :
  - Tests unitaires complets couvrant la sécurité cryptographique, la machine à états, la double détection **NF A2P** et la gestion des médias.

## 🚀 Nouveautés de la Version 0.9.80

- **Synergie DomoLink-BackUp (Emergency Snapshot)** : Si une intrusion est détectée et que DomoLink-BackUp est installé, la centrale déclenche instantanément une sauvegarde d'urgence asynchrone des répertoires `www` (caméras/snapshots) et de la base de données. Vos preuves restent en sécurité sur un NAS ou le Cloud même si la box domotique est détruite.
- **Synergie Mistral IA** : Les derniers évènements critiques de l'alarme sont désormais exposés de manière compacte dans l'attribut `ai_recent_events`. Mistral IA peut donc lire et résumer instantanément pourquoi l'alarme a sonné.

## 💎 Pourquoi Domolink Alarm surpasse les solutions existantes ?

La plupart des alarmes domotiques se limitent à déclencher une sirène sur un simple changement d'état. **Domolink Alarm réinvente la sécurité résidentielle** en intégrant les fonctionnalités réservées jusqu'alors aux centrales professionnelles haut de gamme (**Ajax, Daitem, Somfy Pro**) tout en restant **100% locale, souveraine et personnalisable**.

```
  ┌─────────────────────────────────────────────────────────────────────────────┐
  │                               DOMOLINK ALARM                                │
  │    La convergence entre sécurité certifiée et domotique ultra-connectée    │
  └───────┬───────────────────────────────┬─────────────────────────────┬───────┘
          ▼                               ▼                             ▼
   🛡️ FIABILITÉ PRO               ☁️ SOUVERAINETÉ MULTI-CLOUD    🚗 MOBILITÉ TOTALE
   Norme NF A2P anti-faux          FTP (512 Ko/bloc), FTPS,       Apple CarPlay, Android Auto,
   positifs, codes invités &       SFTP, SAMBA, WebDAV Nextcloud  Apple Watch, Wear OS, Kiosque
   rapport PDF officiel SHA-256    et Google Drive automatique    Mural OLED & Tablettes de bord
```

---

## ⚔️ Tableau Comparatif : Domolink Alarm vs Alarmes Standards

| Fonctionnalité | Domolink Alarm | Alarmes Standards (Alarmo, etc.) | Centrales Propriétaires (Ajax / Daitem) |
| :--- | :---: | :---: | :---: |
| **Interface de Gestion Dédiée (Sidebar Panel)** | **✅ Oui (Panneau complet Glassmorphism)** | ⚠️ Panneau basique | ❌ Application fermée |
| **Double Détection / Confirmation NF A2P** | **✅ Oui (Fenêtre 30s-180s configurable)** | ❌ Non | ✅ Oui (sur modèles haut de gamme) |
| **Rapport d'Incident Certifié PDF (Assurance & Police)** | **✅ Oui (A4 officiel + signature SHA-256)** | ❌ Non | ❌ Non |
| **Sauvegarde Multi-Cloud Externe Instantanée** | **✅ FTP (512K), FTPS, SFTP, SMB, WebDAV, G-Drive**| ❌ Local uniquement | ⚠️ Cloud propriétaire payant |
| **Profils Invités, Nounou, Ménage & Usage Unique** | **✅ Oui (Avec créneaux et validité calendaire)**| ⚠️ Codes basiques sans plages | ⚠️ Limité |
| **Mode Voiture Dédié (Apple CarPlay & Android Auto)** | **✅ Oui (Boutons tactiles XXL 80px & contrastés)**| ❌ Non | ❌ Non |
| **Mode Kiosque Mural & Écran Tactile OLED** | **✅ Oui (Plein écran, économiseur noir & réveil tap)**| ❌ Non | ❌ Non |
| **Support Montres Connectées (Apple Watch & Wear OS)** | **✅ Oui (Capteur compact & Complications dédiées)**| ⚠️ Partiel | ⚠️ Application mobile |
| **Simulation de Présence par Réapprentissage J-7** | **✅ Oui (Rejoue l'historique réel de la maison)**| ⚠️ Simple aléatoire | ❌ Non |
| **Secours Réseau / 4G (Failover Alerting & Free SMS)**| **✅ Oui (Bascule automatique SMS / Sirène locale)**| ❌ Non | ⚠️ Nécessite carte SIM payante |
| **Levée de Doute Photo & Vidéo Multi-Caméras (30s)** | **✅ Oui (Toutes caméras simultanées + Arlo)** | ⚠️ 1 seule photo | ⚠️ Option payante |

---

## 🏛️ Architecture & Flux de Sécurité

```mermaid
graph TD
    subgraph CAPTEURS [1. DÉTECTIONS 24/7 & PÉRIMÈTRE]
        C1[Ouvertures Portes & Fenêtres]
        C2[Radars Volumétriques & Présence]
        C3[Capteurs de Sabotage Tamper 24/7]
        C4[Capteurs Techniques : Fumée, Gaz, Inondation]
    end

    subgraph MOTEUR [2. CERVEAU CENTRAL DOMOLINK]
        M1[Filtre Anti-Faux Positifs] --> M2{Double Détection NF A2P ?}
        M2 -- Oui ou Sabotage --> M3[Déclenchement Alerte Immédiate]
        M2 -- Non (1ère impulsion) --> M4[Pré-Alerte Silencieuse 30-180s]
        M4 -- 2ème détection --> M3
    end

    subgraph ACTIONNEURS [3. DISSUASION & ACTIONNEURS]
        A1[Sirènes Extérieures & Intérieures]
        A2[Flashs & Éclairages Rouges Dissuasifs]
        A3[Messages Vocaux TTS Multi-Niveaux]
        A4[Capture Multi-Caméras Photos & Vidéos 30s]
    end

    subgraph EXPEDITION [4. RÉSILIENCE & DIFFUSION MULTI-CANAUX]
        E1[Téléversement Sécurisé NAS & Multi-Cloud]
        E2[Notifications Critiques iOS / Android]
        E3[Secours Réseau SMS Free Mobile 4G]
        E4[Génération Rapport PDF Certifié SHA-256]
    end

    CAPTEURS --> MOTEUR
    M3 --> ACTIONNEURS
    M3 --> EXPEDITION
```

---

## 🌟 Les 7 Piliers d'Excellence de Domolink Alarm

### 🛡️ 1. Double Détection & Confirmation d'Intrusion (Norme NF A2P)
* **Zéro Faux Positifs** : L'alarme ne s'emballe jamais pour une simple mouche ou un voilage qui bouge. L'alarme générale exige **soit 2 capteurs distincts**, soit **deux sollicitations du même capteur** dans un intervalle réglable (30s à 180s).
* **Pré-Alerte Visuelle & Décompte** : En cas de première impulsion suspecte, un bandeau de pré-alerte s'affiche en direct avec décompte des secondes et carillon préventif avant la mise en route des sirènes hurlantes.

---

### 👥 2. Profils Personnalisés, Invités & Codes à Usage Unique
* **Rôles Dédiés** : Créez des profils nominatifs adaptés à votre quotidien (*Famille, Invité, Aide ménagère, Nounou, Artisan, Voisin*).
* **Usage Unique Instantané** : Le code PIN est automatiquement détruit dès le premier désarmement réussi (parfait pour les livraisons ou dépannages en votre absence).
* **Plages Horaires & Calendrier** : Autorisez l'accès uniquement le lundi et jeudi de 08:00 à 12:00, ou définissez une date limite de validité.
* **Traçabilité Totale** : Chaque action est consignée dans le journal avec le nom de l'utilisateur (*« Désarmé par Nounou (Code temporaire) »*).

---

### 📑 3. Rapport d'Incident Certifié PDF (Export Assurances & Police)
* **Attestation Officielle A4** : En cas de tentative d'effraction ou d'intrusion confirmée, Domolink génère instantanément un rapport officiel imprimable en 1 clic au format A4 (`@media print`).
* **Empreinte Cryptographique SHA-256** : Chaque rapport calcule une clé de hachage infalsifiable garantissant l'intégrité des preuves (horodatage à la seconde, liste exhaustive des capteurs sollicités, réactions des sirènes et notifications).
* **Conformité Judiciaire** : Conçu spécifiquement pour accélérer vos déclarations auprès des compagnies d'assurance et des dépôts de plainte.

---

### ☁️ 4. Sauvegardes Multi-Cloud & NAS Haute Performance
* **Transfert FTP Accéléré (Blocksize 512 Ko)** : Téléversement jusqu'à **10x plus rapide** des clips vidéo lourds (10 à 50 Mo) sans bloquer le réseau local.
* **Sélecteur Multi-Protocoles** :
  - **FTP standard** (port 21)
  - **FTPS explicite chiffré SSL/TLS** avec protection du canal de données (`prot_p`)
  - **SFTP** sécurisé via SSH (port 22)
  - **Partage Réseau SAMBA / SMB** (port 445) avec lien direct `smb://` pour macOS et Windows
  - **WebDAV / Nextcloud** (port 5006 HTTPS)
  - **Google Drive Cloud** (Webhook Google Apps Script déployable en 1 minute sans abonnement)
* **Rétention & Rotation FIFO** : Définissez une limite de stockage (ex: 5 Go) et une durée de conservation (ex: 30 jours) : les enregistrements les plus anciens sont automatiquement purgés.

---

### 🚗 5. Mobilité & Véhicules (Apple CarPlay, Android Auto & Smartwatches)
* **Mode Voiture Haute Visibilité** : Conçu pour les systèmes embarqués (Apple CarPlay, Android Auto, Tesla, tablettes de bord).
  - Boutons d'armement tactiles géants de **80px** de haut, prévenant toute fausse manipulation en conduisant.
  - Pavé numérique grand format avec touches C (Effacer) et ✓ (Valider).
  - Accès direct via URL `?mode=car` ou bouton dédié dans le bandeau.
* **Apple Watch & Wear OS** : Entité compacte dédiée `sensor.domolink_watch_status` spécialement optimisée pour les complications de cadrans au poignet.
* **Geofencing Intelligent & Rappels Prédictifs** : Rappel d'oubli d'armement à 500 m du domicile avec bouton d'action rapide et rappel temporaire (*Snooze 15 min*).

---

### 📺 6. Mode Kiosque Mural & Expérience Écran Tactile
* **Affichage Plein Écran Kiosque** : Masque les barres de navigation superflues d'un seul tap pour transformer n'importe quelle tablette murale (iPad, Galaxy Tab, Fire HD) en véritable centrale d'alarme de luxe.
* **Économiseur d'Écran OLED Noir Profond** : Protection anti-marquage d'écran (burn-in) avec horloge discrète en mouvement lent et réveil instantané au simple effleurement de la dalle.

---

### 💡 7. Simulation de Présence Intelligente & Dissuasion Réflexe
* **Rejeu d'Historique Réel à J-7** : Dès que l'alarme est armée en mode Absent, le système rejoue à la seconde près les allumages de lumières et prises enregistrés une semaine plus tôt dans la base de données Home Assistant. Les cambrioleurs ont l'illusion parfaite d'une maison occupée.
* **Mode Carillon Vocal (Chime)** : Annonce vocale douce sur vos enceintes lors de l'ouverture d'une porte lorsque l'alarme est désarmée (*« Porte d'entrée ouverte »*).
* **Lumières de Panique** : Flash stroboscopique dissuasif de vos ampoules connectées dès le début du délai d'entrée pour faire fuir l'intrus avant même que la sirène ne retentisse.

---

## 📲 Installation Express (HACS)

1. Ouvrez **HACS** dans votre Home Assistant.
2. Cliquez sur les 3 points en haut à droite ➔ **Dépôts personnalisés**.
3. Ajoutez l'URL suivante :
   ```text
   https://github.com/SocrateMobile/Domolink-Alarm
   ```
   *Catégorie : Intégration*
4. Cliquez sur **Télécharger**, puis redémarrez Home Assistant.
5. Rendez-vous dans **Paramètres > Appareils et services > Ajouter une intégration** et sélectionnez **Domolink Alarm**.
6. Laissez-vous guider par l'assistant de configuration UI !

---

## 🎛️ Intégration Dashboard Lovelace (Optionnel)

En plus de son panneau dédié dans la barre latérale, Domolink Alarm peut s'intégrer directement au cœur de vos tableaux de bord Lovelace grâce à son design *Liquid Glass* moderne :

```yaml
type: vertical-stack
cards:
  - type: alarm-panel
    entity: alarm_control_panel.domolink_alarm
    states:
      - arm_home
      - arm_away
      - arm_night
    card_mod:
      style: |
        ha-card {
          background: rgba(255, 255, 255, 0.08) !important;
          backdrop-filter: blur(20px);
          border: 1px solid rgba(255, 255, 255, 0.2);
          border-radius: 24px;
          box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
        }
  - type: horizontal-stack
    cards:
      - type: custom:mushroom-template-card
        primary: "{{ state_attr('alarm_control_panel.domolink_alarm', 'last_user') or '—' }}"
        secondary: Dernier utilisateur
        icon: mdi:account-check
        icon_color: teal
      - type: custom:mushroom-template-card
        primary: "{{ state_attr('alarm_control_panel.domolink_alarm', 'system_version') }}"
        secondary: Version Système
        icon: mdi:shield-check
        icon_color: amber
```

---

## 🎙️ Scénarios Vocaux & Enchaînement (Amplis, TV, Scripts HA)

Domolink Alarm permet d'enchaîner automatiquement l'allumage de vos diffuseurs (`switch.ampli_salon`, `media_player.tv_salon`, prises connectées) avant de diffuser un message vocal adapté à chaque situation :
- **Incendie / Gaz (`fire`)** : *"Alerte d'urgence : détection de fumée ou de gaz sur {sensor} ! Évacuez immédiatement."*
- **Inondation (`flood`)** : *"Alerte inondation : détection d'eau sur {sensor} !"*
- **Intrusion (`intrusion`)** : message de dissuasion configurable
- **Porte ouverte trop longtemps (`door_open`)** : alerte vocale après X minutes d'ouverture en mode désarmé (`{sensor}`, `{minutes}`)
- **Pré-alerte (`pre_alert`)** & **Désarmement (`disarm`)**

Vous pouvez également appeler le service `domolink_alarm.play_voice_scenario` dans vos automatisations ou enchaîner un script Home Assistant (`tts_script_entity`) qui reçoit `situation`, `message`, `sensor`, `user`, `zone` et `minutes`.

## 🗺️ Zones Multiples & Exclusions par Mode

- **Zones (`zone_labels` & `active_zones`)** : filtrez les zones actives via l'onglet *Paramètres → Zones* ou le service `domolink_alarm.set_active_zones`.
- **Exclusions par mode** : excluez des capteurs spécifiques (ex: portes intérieures) en **Mode Partiel / Nuit** (`partial_excluded_sensors`) ou en **Mode Absent** (`away_excluded_sensors`).

---

## 🤝 Contribution & Support

* 🙏 **Remerciements** : Merci à **@4ntec44** pour ses retours détaillés et sa contribution sur le parsing des dates d'activités récentes (`_toDate`).
* 🐛 **Signaler un problème ou une suggestion** : Ouvrez un ticket sur l'espace [Issues GitHub](https://github.com/SocrateMobile/Domolink-Alarm/issues).
* ⭐ **Vous aimez cette intégration ?** N'hésitez pas à laisser une étoile sur le dépôt pour soutenir le projet !
* ☕ **Offrir un café** : Si vous souhaitez soutenir le développement et la maintenance de cette intégration, vous pouvez [m'offrir un café sur Buy Me a Coffee](https://buymeacoffee.com/Socrate) !

<p align="center">
  <a href="https://buymeacoffee.com/Socrate" target="_blank"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me A Coffee" height="50" width="210"></a>
</p>

---

<p align="center">
  Conçu avec passion pour la communauté Home Assistant francophone et internationale 🇫🇷 🌍<br>
  <strong>Domolink Alarm — Votre foyer sous haute protection.</strong>
</p>
