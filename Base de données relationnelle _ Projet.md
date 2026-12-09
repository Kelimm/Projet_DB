# Base de données relationnelle : Projet
|||
|-|-|
| *RADI* |*Kelim*|
| *PACHER* |*Tonin*|
| L3 | *Groupe 1* |
## 1\.Analyse du besoin 

Pour faciliter l'analyse du sujet et la construction du modèle MEA, on commence par créer un **dictionnaire de données**. Il recense toutes les informations importantes et nécessaires à la création du MEA.

Dans cette étape, on ne pense pas encore aux tables : on se concentre d'abord sur la **compréhension des informations**.

On fait donc une première analyse du texte pour :
- repérer les informations présentes dans le sujet,
- les classer dans différentes catégories.
![image](https://hackmd.io/_uploads/H1VFxL8Cfl.png)
![image 2](https://hackmd.io/_uploads/SyBce8ICzl.png)

### Dictionnaire de données

### 1. Jaune clair : Plan de test
1. id_plan
2. nom_plan

### 2. Bleu : Test
3. id_test
4. nom_test
5. description_test
6. condition_initiale

### 3. Vert : Campagne
7. id_campagne
8. nom_campagne
9. version_logiciel
10. date_debut
11. date_fin

### 4. Rouge clair : Exigence
12. id_exigence
13. nom_exigence
14. description_exigence

### 5. Rose : Étape
15. id_etape
16. nom_etape
17. description_etape
18. attendu

### 6. Jaune foncé : Testeur
19. id_testeur
20. nom_testeur

### 7. Gris : Jeu de tests
21. id_jeu_test
22. type_jeu_test

### 8. Violet : Passage de test
23. id_passage_test
24. date_passage_test
25. etat_test

### 9. Rouge foncé : Passage d'étape
26. id_passage_etape
27. etat_etape
28. commentaire


### Matrice des dépendances fonctionnelles

Une fois le dictionnaire créé, on remarque que les attributs se regroupent en plusieurs catégories. Dans chaque groupe, on choisit l'attribut le plus approprié, c'est-à-dire l'**identifiant** car unique , et on l'utilise comme **colonne de la matrice des dépendances fonctionnelles**.

Les colonnes retenues sont :
- id_plan
- id_test
- id_campagne
- id_exigence
- id_etape
- id_testeur
- id_jeu
- id_passage_test
- id_passage_etape

On obtient ainsi la matrice des dépendances fonctionnelles suivante :
![image](https://hackmd.io/_uploads/BJxGS8L0fe.png)
### Simplification des DF

À partir de la matrice, on obtient un ensemble de dépendances fonctionnelles. On peut maintenant supprimer :
- les DF **réflexives** (A → A),
- les DF **transitives** (A → C si A → B et B → C).
---
### DF conservées 

| Source | DF conservées |
|---|---|
| 1 (id_plan) | 1→2 |
| 3 (id_test) | 3→1, 3→4, 3→5, 3→6 |
| 7 (id_campagne) | 7→8, 7→9, 7→10, 7→11 |
| 12 (id_exigence) | 12→13, 12→14 |
| 15 (id_etape) | 15→3, 15→16, 15→17, 15→18 |
| 19 (id_testeur) | 19→20 |
| 21 (id_jeu) | 21→7, 21→22 |
| 23 (id_passage_test) | 23→3, 23→19, 23→21, 23→24, 23→25 |
| 26 (id_passage_etape) | 26→15, 26→23, 26→27, 26→28 |

### Pourquoi on supprime les autres

- **3→2** : car 3→1 et 1→2.
- **15→4, 5, 6** : car 15→3.
- **21→8, 9, 10, 11** : car 21→7.
- **23→4, 5, 6** : car 23→3.
- **23→20** : car 23→19.
- **23→22** : car 26→15 (et 15→3).
- **26→16, 17, 18** : car 26→15.
- **26→19, 20, 21, 24, 25** : car 26→23.

Après cette suppression, on obtient une **matrice des DF simplifiée**, qui sert de base à la construction du modèle MEA.

![image](https://hackmd.io/_uploads/ryJfjrvCGl.png)

### Hypothèses de conception et levée d’ambiguïtés

Lors de l'analyse du cahier des charges, plusieurs zones d'ombre ou formulations implicites ont nécessité de plus amples réléxions. Ces hésitations se sont concentrées sur deux phases majeures de la conception : l'élaboration du dictionnaire de données et l'identification des dépendances fonctionnelles.

#### 1. Hypothèses liées à la construction du dictionnaire de données
La première étape a consisté à extraire l'ensemble des propriétés pertinentes du texte, ce qui a soulevé plusieurs interrogations quant à l'utilisation et la nature des attributs :

* **Identification des Testeur :** Le contexte initial décrit le fonctionnement des campagnes et des passages de tests sans mentionner explicitement la notion d'utilisateur. Ce n'est qu'à la lecture des requêtes attendues (notamment les requêtes 12, 13, 18 et 19 mentionnant les « testeurs ») que la nécessité de créer une entité dédiée (`id_testeur`, `nom_testeur`) s'est imposée pour assurer le suivi des exécutions.
* **Propriétés implicites des entités :** L'énoncé précise que chaque test est nommé et composé de conditions initiales et d'étapes, mais n'indique pas s'il possède une description globale. Par souci de clarté fonctionnelle, nous avons fait l'hypothèse d'ajouter un attribut `description_test` (de même que `description_exigence` et `nom_etape`) afin de rendre les objets exploitables en entreprise. De même, pour `Campagne`, l'énoncé mentionne la validation d'une « version du logiciel » ainsi que le filtrage de tests « entre deux dates » (requête 7) : nous en avons déduit la présence des attributs `version_logiciel`, `date_debut` et `date_fin`.
* **Distinction entre données stockées et données calculées :** Le sujet indique que l'application doit fournir « l'état de validation des exigences logicielles en fonction du dernier résultat des tests passés ». Nous avons fait le choix de ne pas intégrer cet état comme un attribut physique dans le dictionnaire de données (ni dans la table `Exigence`), considérant qu'il s'agit d'une donnée calculée, afin d'éviter toute redondance ou incohérence d'information.
* **Statuts  tests et etapes:** L'énoncé évoque un état « Passé » ou « Échoué », mais les spécifications techniques mentionnent également l'état « non passé » lors de l'initialisation, ainsi que « Test en cours » (requête 20). Nous avons donc retenu un domaine pour les attributs d'état (`etat_test` et `etat_etape`) afin de connaître l'état d'une exécution.

#### 2. Hésitation sur les dépendances fonctionnelles (Entités vs Associations)
À ce stade de la modélisation, la principale difficulté concernait le statut de `Passage_test` et `Passage_etape`. Nous avons hésité entre les modéliser comme de simples **associations porteuses d'attributs** (par exemple, une association *Exécuter* reliant un test, un testeur et un jeu de test, portant la date et le résultat) ou comme des **entités à part entière** possédant leur propre identifiant.

Initialement, les transformer en entités semblait discutable, car elles ne contenaient pas d'informations statiques et l'état d'un test résulte d'un calcul automatique à partir de ses étapes. Cependant, après plusieurs itérations sur la matrice des dépendances fonctionnelles, nous avons conclu qu'il était indispensable d'en faire des **entités distinctes** (`id_passage_test` et `id_passage_etape`) pour garantir la **traçabilité** de certaines informations sur les campagnes :
* Un même test peut être exécuté plusieurs fois au sein d'une même campagne (par exemple, un premier passage en échec, suivi d'un correction, puis d'un second passage réussi), ou rejoué par des testeurs différents. 
* Une simple association entre `Test` et `Jeu_test` aurait écrasé l'historique des exécutions précédentes . L'ajout d'identifiants propres permet ainsi de conserver l'ensemble des résultats dans le temps (indispensable pour répondre à la requête 11) et d'isoler chaque exécution d'étape pour y associer un commentaire spécifique.
---
## 2\. MCD

À partir de la matrice des DF simplifiée, on construit le MCD dans Mocodo en appliquant les règles vues en cours.

### Règles utilisées

1. **Attribut source seul → entité**
   L'attribut source devient l'identifiant. Les attributs qu'il détermine deviennent ses propriétés.

2. **Source elementaire -> Source elementaire**
   A → B avec B identifiant d'une autre entité : association entre les deux entités, max 1 côté A, max n côté B.

3. **Source non elementaire → association n,m**
   (A, B) → C : creation d'un lien N,M entre A et B

4. **Aucun attribut ne détermine l'autre → association n,n**
   Max n des deux côtés, elel n'apparait pas dans la matrice il faut les trouvers en analysant le sujet.

5. **Cardinalités**
   - max : vient des DF
   - min : vient des règles de gestion de l'énoncé (0 = facultatif, 1 = obligatoire)


### Choix des cardinalités minimales

Les min ne viennent pas des DF mais de l'énoncé :
- **REQUIREMENT `0,N`**: certaines exigences n'ont aucun test associé (Q 22 : « exigences qui ont au moins un test associé »).
- **TEST `1,N`** côté exigence : un test valide une ou plusieurs exigences.
- **TESTER `0,N`** : un testeur peut exister sans avoir encore passé de test (Q 18).
- **TEST_PASSAGE `1,1`** côté testeur : un passage est toujours réalisé par un testeur.
- **TEST_PASSAGE `0,N`** côté passage d'étape : un test « en cours » n'a pas encore toutes ses étapes passées (Q 20).
On obtient donc le MEA suivant :
![MCD](https://hackmd.io/_uploads/SkkBoB3ymg.svg)

Avec le code suivant : 
```MCD
:
:
:
:
PLAN : id_plan, plan_name
:

CONTAINS, 11 TEST_SET, 1N CAMPAIGN
TEST_SET : id_test_set, type_test_set
EXECUTE, 0N TESTER, 11 TEST_PASSAGE
TESTER : id_tester, tester_name
RELATES, 11 TEST, 1N PLAN
REQUIREMENT : id_requirement, requirement_name, requirement_description

CAMPAIGN : id_campaign, campaign_name, version, start_at, end_at
CONTAINS3, 11 TEST_PASSAGE, 1N TEST_SET
TEST_PASSAGE: id_test_passage, test_passage_date, test_state
RUN2, 0N TEST, 11 TEST_PASSAGE
TEST : id_test, test_name, test_description, condition_init
CHECK, 1N TEST, 0N REQUIREMENT

:
:
CONTAINS2, 0N TEST_PASSAGE, 11 STAGE_PASSAGE
STAGE_PASSAGE : id_stage_passage, stage_state, commentary 
CONTAINS1, 11 STAGE, 1N TEST 
:

:
:
:
RUN1, 11 STAGE_PASSAGE, 0N STAGE
STAGE : id_stage, stage_name, stage_description, expectation
:
```

---

 ### Passage du modèle MEA vers les Tables
 
Pour passer du MEA au modèle relationnel (les tables), on applique les règles suivantes.

### 1. Les entités

- Chaque entité devient une table.
- Son identifiant devient la **clé primaire**, et ses attributs deviennent les colonnes.

### 2. Les associations

Le choix dépend des cardinalités maximales.

- **Association N,M** : on crée une **table de liaison** entre les deux tables. Elle contient les clés étrangères des deux tables, et ces deux clés forment ensemble sa clé primaire.
- **Association 1,N** : la table du côté de cardinalité maximale **1** reçoit, en **clé étrangère**, la clé primaire de la table du côté **N**.
- **Association 1,1** : le choix est libre. En général, la table qui a le moins d'attributs reçoit, en clé étrangère, la clé primaire de celle qui en a le plus.


**Nous obtenons donc les tables suivantes :**

- **CAMPAIGN** (<u>id_campaign</u>, campaign_name, version, start_at, end_at)
- **TEST_SET** (<u>id_test_set</u>, type_test_set, _#id_campaign_)
- **TEST_PASSAGE** (<u>id_test_passage</u>, test_passage_at, test_state, _#id_set_test_, _#id_tester_, _#id_test_)
- **TESTER** (<u>id_tester</u>, tester_name)
- **STAGE_PASSAGE** (<u>id_stage_passage</u>, stage_state, commentary, _#id_test_passage, _#id_stage_)
- **STAGE** (<u>id_etape</u>, stage_name, stage_description, expectation, _#id_test_)
- **TEST** (<u>id_test</u>, test_name, test_description, condition_init, _#id_plan_)
- **PLAN** (<u>id_plan</u>, plan_name)
- **REQUIREMENT_TEST** (<u>_#id_requirement</u>, <u>_#id_test_</u>)
- **REQUIREMENT** (<u>id_requirement</u>, requirement_name, requirement_description)
---
## 3\.	Justification des choix de conception sur ordinateur

### Creation des tables et domaines (SQL)

#### 1. Choix des types de données et domaines
* **Domaines personnalisés (`Type_state`, `Test_set_type`) :** L'utilisation de `CREATE DOMAIN` avec contrainte `CHECK` vérifie les données à l'insertion (`'OK'`, `'KO'`, `'WAITING'` et `'Non_regression'`, `'Functional'`) .
* **Identifiants (`SERIAL PRIMARY KEY`) :** Garantit l'auto-incrémentation et l'unicité des clés primaires sur l'ensemble des entités, à l'exception de la table d'association `Requirement_test` qui utilise une clé primaire composite `(id_test, id_requirement)` pour empêcher les doublons de liaison.
* **Chaînes de caractères bornées (`VARCHAR(n)`) :** Dimensionnées selon l'usage métier : `20` pour un numéro de version, `50` pour les libellés courts (noms), et `255` pour les champs descriptifs (`description`, `expectation`, `initial_condition`, `commentary`) afin de limiter l'empreinte mémoire.
* **Temporalité (`DATE` vs `TIMESTAMP`) :** `DATE` suffit pour bornes au jour près d'une campagne (`start_at`, `end_at`), tandis que `TIMESTAMP` est indispensable sur `test_passage_at` pour tracer le moment exacte de l'exécution d'un test.

#### 2. Gestion des autorisations de NULL
* **Champs obligatoires (`NOT NULL`) :** Tous les noms, résultats attendus (`expectation`), statuts (`DEFAULT 'WAITING'`) et dates de début de campagne sont bloqués à `NOT NULL` pour garantir qu'aucune entité inexploitable ne soit insérée.
* **Champs facultatifs (`NULL` autorisé) :**
  * **Données liées au cycle de vie** (`end_at`, `test_passage_at`) : restent à `NULL` tant que la campagne est en cours ou que le passage de test est en attente (`'WAITING'`).
  * **Assignation humaine** (`id_tester`) : un test peut être planifié dans un jeu de tests avant qu'un testeur ne soit désigné.

#### 3. Stratégies de supression (`ON DELETE`)
* **Suppression en cascade (`ON DELETE CASCADE`) :** Appliquée sur toutes les relations co-dépendantes (ex. : supprimer un `Plan` supprime ses `Test`, qui suppriment leurs `Stage` et leurs associations `Requirement_test`, supprimer une `Campaign` supprime ses `Test_set`, ses `Test_passage` et ses `Stage_passage`). Cela garantit l'absence d'enregistrements orphelins lors de suppression.
* **Mise à `NULL` (`ON DELETE SET NULL`) :** Appliquée uniquement sur `Test_passage(id_tester)`. Si un testeur quitte l'équipe et que son compte est supprimé de `Tester`, l'historique d'exécution des tests et leurs résultats sont conservés en base sans perte de traçabilité.
         

``` sql
---------------------------------------------------
-- DOMAINES
CREATE DOMAIN Type_state 
AS VARCHAR(7)
CHECK (VALUE IN ('OK', 'KO', 'WAITING'));

CREATE DOMAIN Test_set_type
AS VARCHAR(14)
CHECK (VALUE IN ('Non_regression', 'Functional'));
---------------------------------------------------

-- TABLES
CREATE TABLE Requirement (
    id_requirement SERIAL PRIMARY KEY,
    requirement_name VARCHAR(50) NOT NULL,
    requirement_description VARCHAR(255) NOT NULL
);

CREATE TABLE Plan (
    id_plan SERIAL PRIMARY KEY,
    plan_name VARCHAR(50) NOT NULL
);

CREATE TABLE Test (
    id_test SERIAL PRIMARY KEY,
    test_name VARCHAR(50) NOT NULL,
    test_description VARCHAR(255) NOT NULL,
    condition_init VARCHAR(255),
    id_plan INT NOT NULL REFERENCES Plan(id_plan)
    ON DELETE CASCADE
);

CREATE TABLE Requirement_test (
    id_test INT REFERENCES Test(id_test) ON DELETE CASCADE,
    id_requirement INT REFERENCES Requirement(id_requirement)
    ON DELETE CASCADE,
    PRIMARY KEY (id_test, id_requirement)
);

CREATE TABLE Stage (
    id_stage SERIAL PRIMARY KEY,
    stage_name VARCHAR(50) NOT NULL,
    stage_description VARCHAR(255) NOT NULL,
    expectation VARCHAR(255) NOT NULL, 
    id_test INT NOT NULL REFERENCES Test(id_test)
    ON DELETE CASCADE
);

CREATE TABLE Campaign (
    id_campaign SERIAL PRIMARY KEY,
    campaign_name VARCHAR(50) NOT NULL,
    software_version VARCHAR(20) NOT NULL,
    start_at DATE NOT NULL,
    end_at DATE
);

CREATE TABLE Test_set (
    id_test_set SERIAL PRIMARY KEY,
    type_test_set Test_set_type NOT NULL,
    id_campaign INT NOT NULL REFERENCES Campaign(id_campaign)
    ON DELETE CASCADE
);

CREATE TABLE Tester (
    id_tester SERIAL PRIMARY KEY,
    tester_name VARCHAR(50) NOT NULL
);

CREATE TABLE Test_passage (
    id_test_passage SERIAL PRIMARY KEY,
    test_passage_at TIMESTAMP,
    test_state Type_state NOT NULL DEFAULT 'WAITING',
    id_test_set INT NOT NULL REFERENCES Test_set(id_test_set)
    ON DELETE CASCADE,
    id_tester INT REFERENCES Tester(id_tester) 
    ON DELETE SET NULL,
    id_test INT NOT NULL REFERENCES Test(id_test) 
    ON DELETE CASCADE
);

CREATE TABLE Stage_passage (
    id_stage_passage SERIAL PRIMARY KEY,
    state_stage Type_state NOT NULL DEFAULT 'WAITING',
    commentary VARCHAR(255),
    id_stage INT NOT NULL REFERENCES Stage(id_stage) 
    ON DELETE CASCADE,
    id_test_passage INT NOT NULL REFERENCES Test_passage(id_test_passage) 
    ON DELETE CASCADE
);
```
---
### Identification des triggers nécessaires

Les tables étant créées, nous passons à la création des triggers. Pour déterminer lesquels sont nécessaires, nous relisons l'énoncé et repérons les termes comme « automatiquement » ou « en fonction de », qui indiquent qu'une donnée doit être mise à jour d'elle-même à la suite d'un ajout, d'une modification ou d'une suppression dans une autre table. Nous en retenons deux.
![im](https://hackmd.io/_uploads/ryKZILm1Xx.png)

### Trigger 1 (vert) : initialisation des étapes d'un test passé

**Raisonnement :** lorsqu'un test est ajouté à un jeu de tests (`Test_set`), rien n'a encore été exécuté, mais chaque étape du test devra recevoir un résultat. Il faut donc créer automatiquement une ligne de résultat par étape du test, avec l'état initial `WAITING` (« En attente »). 

**Événement déclencheur :**
- **Ajout** d'un test dans un jeu de tests (`INSERT` sur `Test_passage`) : création des lignes `Stage_passage` avec l'état `WAITING`.

```sql
CREATE OR REPLACE FUNCTION init_stage_passage()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO Stage_passage (state_stage, id_stage, id_test_passage)
    SELECT 'WAITING', s.id_stage, NEW.id_test_passage
    FROM Stage AS s
    WHERE s.id_test = NEW.id_test;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER init_stage_passage
    AFTER INSERT ON Test_passage
    FOR EACH ROW
EXECUTE FUNCTION init_stage_passage();
```

---

### Trigger 2 (rouge) : calcul de l'état du test passé et de sa date de passage

**Raisonnement :** l'état d'un test passé est une donnée dérivée de l'état de ses étapes et ne doit pas être saisi manuellement. Chaque fois qu'un résultat d'étape est inséré, modifié ou supprimé, l'état du test passé est recalculé selon la priorité suivante :
- au moins une étape `WAITING` (« En attente ») → **`WAITING`** (la date de passage est remise à `NULL`) ;
- sinon, au moins une étape `KO` (« Échoué ») → **`KO`** ;
- sinon (toutes les étapes sont `OK`) → **`OK`**.

Si le test n'est plus en attente (`OK` ou `KO`), sa date et son heure de passage (`test_passage_at`) sont automatiquement enregistrées via `CURRENT_TIMESTAMP` afin de pouvoir départager plusieurs exécutions effectuées le même jour. De plus, un contrôle préalable vérifie qu'il reste bien des étapes associées au passage (`nb_total > 0`) afin d'éviter toute mise à jour inutile lors d'une suppression en cascade.

**Événement déclencheur** (sur `Stage_passage`, avec mise à jour de `Test_passage`) :
- **Insertion, modification de l'état ou suppression** d'un résultat d'étape (`AFTER INSERT OR UPDATE OF state_stage OR DELETE ON Stage_passage`) : recalcul de l'état et mise à jour de l'horodatage de passage.

```sql
CREATE OR REPLACE FUNCTION update_test_passage_state()
RETURNS TRIGGER AS $$
DECLARE
    target_id  INT;
    new_state  Type_state;
    nb_total   INT;
    nb_ko      INT;
    nb_waiting INT;
BEGIN
    target_id := COALESCE(NEW.id_test_passage, OLD.id_test_passage);

    SELECT COUNT(*) INTO nb_total
    FROM Stage_passage
    WHERE id_test_passage = target_id;

    IF nb_total = 0 THEN
        RETURN COALESCE(NEW, OLD);
    END IF;

    /* Compter les étapes KO de ce test passé */
    SELECT COUNT(*) INTO nb_ko
    FROM Stage_passage
    WHERE id_test_passage = target_id 
      AND state_stage = 'KO';

    /* Compter les étapes en attente de ce test passé */
    SELECT COUNT(*) INTO nb_waiting
    FROM Stage_passage
    WHERE id_test_passage = target_id
      AND state_stage = 'WAITING';

    /* Déduction du résultat du test */
    IF nb_waiting > 0 THEN
        new_state := 'WAITING';
    ELSIF nb_ko > 0 THEN
        new_state := 'KO';
    ELSE
        new_state := 'OK';
    END IF;
    
    /* Mise à jour du test passé */
    IF new_state = 'WAITING' THEN
        UPDATE Test_passage
        SET test_state = new_state,
            test_passage_at = NULL
        WHERE id_test_passage = target_id 
          AND test_state IS DISTINCT FROM new_state;
    ELSE
        UPDATE Test_passage
        SET test_state = new_state,
            test_passage_at = CURRENT_TIMESTAMP
        WHERE id_test_passage = target_id;
    END IF;

    RETURN COALESCE(NEW, OLD);
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER update_test_passage_state
    AFTER INSERT OR UPDATE OF state_stage OR DELETE ON Stage_passage 
    FOR EACH ROW
EXECUTE FUNCTION update_test_passage_state();
```

---

### Trigger 3 (hors texte) : vérification de la cohérence entre l'étape et le test

**Raisonnement :** bien que ce trigger ne soit pas explicitement mentionné dans l'énoncé : lorsqu'un test est effectué, on ne doit pouvoir saisir que les résultats de ses propres étapes, et non celles d'un autre test. Dans le modèle relationnel, `Stage_passage` référence à la fois `Stage` et `Test_passage` (qui pointent tous deux vers `Test`). Une contrainte `CHECK` classique ne pouvant pas vérifier la correspondance entre plusieurs tables, ce trigger contrôle l'appartenance de l'étape au test avant chaque écriture.

**Justification à partir du MEA :**
![image](https://hackmd.io/_uploads/rJQ52lygXl.png)

Sur le modèle entité-association, on observe un cycle entre les entités `PASSAGE_ETAPE`, `ETAPE`, `PASSAGE_TEST` et `TEST`. Une ligne de `PASSAGE_ETAPE` est reliée à un `TEST` par deux chemins distincts : d'une part via l'étape concernée (`PASSAGE_ETAPE` $\rightarrow$ `ETAPE` $\rightarrow$ `TEST`), et d'autre part via le test en cours d'exécution (`PASSAGE_ETAPE` $\rightarrow$ `PASSAGE_TEST` $\rightarrow$ `TEST`).

Or, les cardinalités et clés étrangères du modèle relationnel ne garantissent pas que ces deux chemins aboutissent au **même** `TEST`. Ce trigger est donc nécessaire pour fermer cette contrainte d'intégrité cyclique : il vérifie que le `TEST` associé à `ETAPE` est strictement identique au `TEST` associé à `PASSAGE_TEST` avant d'autoriser l'enregistrement d'un résultat.

**Événement déclencheur** (avant écriture dans `Stage_passage`) :
- **Ajout** d'une ligne de résultat (`BEFORE INSERT` sur `Stage_passage`) : vérification que l'étape appartient bien au test du passage concerné.
- **Modification** de l'étape ou du passage ciblé (`BEFORE UPDATE` de `id_stage` ou `id_test_passage`) : même vérification avant de valider la mise à jour.

```sql
CREATE OR REPLACE FUNCTION check_stage_belongs_to_test()
RETURNS TRIGGER AS $$
DECLARE
    stage_test_id   INT;
    passage_test_id INT;
BEGIN
  SELECT id_test INTO stage_test_id 
  FROM Stage 
  WHERE id_stage = NEW.id_stage;
  SELECT id_test INTO passage_test_id 
  FROM Test_passage 
  WHERE id_test_passage = NEW.id_test_passage;

  IF stage_test_id IS DISTINCT FROM passage_test_id THEN
        RAISE EXCEPTION 'L''étape % n''appartient pas au test du passage %',
            NEW.id_stage, NEW.id_test_passage;
  END IF;

  RETURN NEW;
END;
$$LANGUAGE plpgsql;

CREATE TRIGGER check_stage_belongs_to_test
    BEFORE INSERT OR UPDATE OF id_stage, id_test_passage ON Stage_passage
    FOR EACH ROW
EXECUTE FUNCTION check_stage_belongs_to_test();
```

---
### Note sur le Trigger 4 (suppression des résultats d'un jeu de tests) supprimé finalement

Initialement conçu pour supprimer en cascade les résultats associés (`Stage_passage` et `Test_passage`) lors de la suppression d'un jeu de tests (`Test_set`), ce trigger a finalement été retiré de l'implémentation. L'ajout de contraintes `ON DELETE CASCADE` sur les clés étrangères lors de la création des tables assure désormais ce nettoyage nativement au niveau du schéma relationnel, rendant le trigger redondant.

**Événement déclencheur :**
- **Suppression** d'un jeu de tests (`BEFORE DELETE` sur `Test_set`) : nettoyage en cascade des résultats d'étapes (`Stage_passage`) puis des résultats de tests (`Test_passage`).

```sql
CREATE OR REPLACE FUNCTION delete_test_set_results()
RETURNS TRIGGER AS $$
BEGIN
    DELETE FROM Stage_passage
    WHERE id_test_passage IN (
        SELECT id_test_passage FROM Test_passage WHERE id_test_set = OLD.id_test_set
    );

    DELETE FROM Test_passage
    WHERE id_test_set = OLD.id_test_set;

    RETURN OLD;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER delete_test_set_results
    BEFORE DELETE ON Test_set
    FOR EACH ROW
EXECUTE FUNCTION delete_test_set_results();
```
---

## 4\.	Requêtes

Dans cette partie, les questions sont numérotées comme dans l'énoncé pour éviter toute ambiguïté. Chaque question est traitée en 3 étapes :

1. Screenshot de la question
2. Identification de la demande
3. URL de l'API
4. Requête SQL correspondante
5. Analyse


Pour quelques requêtes relativement courtes, nous ajouterons leur expression en algèbre relationnelle formulée en amont afin de bien formaliser les attentes de la question. Acces requete`/requests/<num>`

---

### Requête 1

![image](https://hackmd.io/_uploads/Hkh77ZMJ7l.png)

**Énoncé :** L'objectif est d'afficher touts les elements de la table requirement 

**URL API** : `/requirements`

$$\pi_{\text{id_requirement}, \text{requirement_name}, \text{requirement_description}}(\text{Requirement})$$
```SQL
SELECT *
FROM requirement;
```

**ANALYSE** : il n'y a pas vraiment d'analyse à faire, on demande toutes les exigences. Comme on dispose déjà d'une table `Requirement`, il suffit d'afficher tout son contenu.

---

### Requête 2
![image](https://hackmd.io/_uploads/Sk1Q3UX1me.png)


**Énoncé :** petite erreur dans la question il faut inverser les mots test et exigence, l'objectif est donc d'afficher tous les tests associé a une exigence précise 
**URL API** : `/requirements/<id>/tests`
$$\pi_{t.ele}\Big(\sigma_{id\_requirement = x}(Requirement\_test) \bowtie_{Requirement\_test.id\_test = Test.id\_test} (Test)\Big)$$

```SQL
SELECT rt.id_test, t.test_name
FROM Test as t, Requirement_test as rt
WHERE t.id_test = rt.id_test
AND rt.id_requirement = %s ;
```

**ANALYSE** : Nous souhaitons trouver les tests qui servent à satisfaire une exigence donné, nous possédons une table de lien etre test et exigence il suffit donc de regarder dans cette table les test ayant pour exigence l'exigence demandé et de retourner l'id de ce test, on réalise une jointure avec test afin de récupérer les noms des tests et rendre le résultat plus lisible


---

### Requête 3

![image](https://hackmd.io/_uploads/Sy384bMyml.png)

**Énoncé :** *L'objectif est de count pour CHAQUE exigences le nombre de test associé dans la table de lien entre les deux*
**URL API** : `/requirements/tests-count`
```SQL
SELECT r.id_requirement, r.requirement_name, count(id_test) as nb_test
FROM Requirement as r
LEFT JOIN Requirement_test as rt
       ON r.id_requirement = rt.id_requirement
GROUP BY r.id_requirement
ORDER BY r.id_requirement;
```

**ANALYSE** : on veut compter un nombre de tests **par exigence**, ce qui implique un `COUNT` et un `GROUP BY`.

Petite subtilité : on veut aussi savoir si une exigence est couverte par **0 test**. C'est là qu'intervient la **jointure gauche** (`LEFT JOIN`) : elle permet de conserver les exigences dont les valeurs côté `Requirement_test` sont à `NULL`.

---

### Requête 4

![image](https://hackmd.io/_uploads/r1JdI-fkme.png)

**Énoncé :** *L'objectif est de faire la synthèse des résultats des tests pour chaque exigences et donc d'accéder par jointure à la table passage test*

**URL API** : `/requirements/passed-tests`

```SQL
SELECT r.id_requirement, r.requirement_name, t.test_name, 
    tp.test_passage_at, tp.test_state, t.id_test, tp.id_test_passage
FROM Requirement as r, Test as t, Test_passage as tp, Requirement_test as rt
WHERE r.id_requirement = rt.id_requirement
  AND rt.id_test = t.id_test
  AND t.id_test = tp.id_test
  "rajout de AND test_state <> 'WAITING' apres reflexion"
ORDER BY r.id_requirement, t.id_test;
```

**ANALYSE** : on remarque tout de suite qu'il faut réaliser plusieurs jointures, car les informations demandées se trouvent dans différentes tables. Les tables nécessaires sont `Requirement`, `Test`, `Requirement_test` et `Test_passage`. Grâce à ces jointures, on obtient toutes les infos nécessaires, aucune condition à ajouter, juste des informations à récupérer.

---

### Requête 5
![image](https://hackmd.io/_uploads/ry5aQUXJQg.png)

**URL API** : `/requirements/state`

```SQL
SELECT r.id_requirement,
       r.requirement_name,
       CASE
           WHEN BOOL_OR(tp.test_state = 'KO') THEN 'KO'
           WHEN BOOL_OR(tp.test_state = 'WAITING') THEN 'WAITING'
           ELSE 'OK'
       END AS requirement_state
FROM requirement r
JOIN requirement_test rt ON r.id_requirement = rt.id_requirement
JOIN test t ON t.id_test = rt.id_test
JOIN test_passage tp ON tp.id_test = t.id_test
JOIN (
    SELECT id_test, max(test_passage_at) AS date_max
    FROM test_passage
    GROUP BY id_test
) last_tp ON tp.id_test = last_tp.id_test
         AND (
             tp.test_passage_at = last_tp.date_max
             OR (tp.test_passage_at IS NULL AND last_tp.date_max IS NULL)
         )
GROUP BY r.id_requirement, r.requirement_name
ORDER BY r.id_requirement;

```
**Etape 1:**
Recherche du dernier passage de chaque test en regroupant par id_test et en cherchant le max(test_passage_at) : 
```sql
SELECT id_test, MAX(test_passage_at) as max_date
FROM test_passage
GROUP BY id_test
```

**Etape 2 :**  
Jointure des exigences avec leurs tests (`requirement` $\rightarrow$ `requirement_test` $\rightarrow$ `test` $\rightarrow$ `test_passage`), puis jointure avec la table dérivée `last_tp` de l'Étape 1 sur l'identifiant du test. 
La condition de jointure gère à la fois l'égalité des dates maximales et le cas des tests en attente (`WAITING`) dont la date est `NULL` (`NULL = NULL` Renvoie `FALSE`) : 
```sql
ON tp.id_test = last_tp.id_test
AND (
    tp.test_passage_at = last_tp.date_max
    OR (tp.test_passage_at IS NULL AND last_tp.date_max IS NULL)
)
```

**Étape 3 :**  
Regroupement par exigence (`GROUP BY r.id_requirement, r.requirement_name`) et calcul de l'état via un `CASE` utilisant la fonction `BOOL_OR` :
```sql
CASE
    WHEN BOOL_OR(tp.test_state = 'KO') THEN 'KO'
    WHEN BOOL_OR(tp.test_state = 'WAITING') THEN 'WAITING'
    ELSE 'OK'
END AS requirement_state
```
- Si au moins l'un des derniers tests associés est en échec (`KO`), l'état global de l'exigence devient `KO`.
- Sinon, si au moins l'un des tests est encore en cours (`WAITING`), l'état devient `WAITING`.
- Sinon (tous les tests terminés sont valides), l'état est `OK`.


---
### Requête 6
![image](https://hackmd.io/_uploads/ry9ey4V17g.png)

**Énoncé :** L'objectif est d'accéder a l'ensemble des etapes qui ont échoué lors d'une campagne.

**URL API** : `/campaigns/<id>/stages-failed`

```sql
SELECT sp.id_stage_passage, s.stage_name, sp.state_stage, sp.commentary
FROM stage_passage sp
JOIN test_passage tp ON sp.id_test_passage = tp.id_test_passage
JOIN test_set ts ON tp.id_test_set = ts.id_test_set
JOIN stage s ON sp.id_stage = s.id_stage
WHERE ts.id_campaign = %s
AND sp.state_stage = 'KO';
```
Afin d'accéder aux étapes liées à une campagne donnée, nous devons impérativement passer par le jeu de tests associé (`test_set`) qui fait le lien entre `campaign` et `test_passage`.
Pour ce faire nous sélectionnons les informations relatives aux résultats d'étapes via `stage_passage`, puis nous remontons à l'aide de jointures successives jusqu'à `test_set` afin récuperer l'id de la campagne.
Une jointure avec `stage` permet d'acceder au nom de l'étape.
La condition final consiste à filtrer uniquement les étapes dont l'etat est `KO`.

---
### Requête 7

![image](https://hackmd.io/_uploads/ByGzaL7JXg.png)

**URL API** : `/tests/dates/<date-debut>/<date-fin>`

**Énoncé :** L'objectif de cette requète est d'accéder à la table `test_passage ` et d'y compare les dates pour voir si elle rentre dans un interval 
**deux version** : nous utilisons la deuxieme dans l'api

**Requete 1 :**
```sql
SELECT t.id_test, t.test_name, tp.id_tester, tp.test_state
FROM Test AS t
JOIN test_passage AS tp ON tp.id_test = t.id_test
WHERE tp.test_passage_at BETWEEN %s AND %s
ORDER BY tp.id_test;
```

**ANALYSE** : 

**Étape 1 :**
Mise en place d'une jointure (`JOIN`) entre `Test` et `Test_passage` sur l'identifiant du test (`tp.id_test = t.id_test`) afin de pouvoir projeter dans le `SELECT` les informations propres à chaque exécution (`tp.id_tester` et `tp.test_state`), ce qu'une simple sous-requête ne permet pas :
```sql
FROM Test AS t
JOIN test_passage AS tp ON tp.id_test = t.id_test
```

**Étape 2 :**
Filtrage direct des passages de tests sur l'intervalle de dates souhaité à l'aide de l'opérateur `BETWEEN` sur la colonne `tp.test_passage_at` :
```sql
WHERE tp.test_passage_at BETWEEN %s AND %s;
```


**Requete 2**
```SQL
SELECT t.id_test, t.test_name
FROM Test AS t
WHERE t.id_test IN (
    SELECT id_test
    FROM Test_passage
    WHERE test_passage_at BETWEEN %s AND %s
);
```
**Étape 1 :**
Recherche des identifiants des tests (`id_test`) ayant été exécutés dans l'intervalle de dates souhaité en filtrant la table `Test_passage` à l'aide de l'opérateur `BETWEEN` sur la colonne `test_passage_at` :
```sql
SELECT id_test
FROM Test_passage
WHERE test_passage_at BETWEEN %s AND %s
```

**Étape 2 :**
Sélection des informations des tests (`t.id_test`, `t.test_name`) depuis la table `Test` dont l'identifiant appartient à la liste retournée par la sous-requête de l'étape 1 via l'opérateur `IN` :

L'utilisation d'une sous-requête avec `IN` permet d'éviter les doublons dans le résultat final lorsqu'un même test a été exécuté plusieurs fois sur la période donnée, tout en étant suffisante puisque seules des colonnes de la table `Test` sont demandées dans le `SELECT`.

---
### Requête 8
![image](https://hackmd.io/_uploads/BJ8Lw4VkQe.png)

**URL API** : `/requirements/nb-test-more-than-3`

```sql
SELECT count(*) as nbexigence
FROM (
    SELECT id_requirement
    FROM requirement_test
    GROUP BY id_requirement
    HAVING count(id_test) > 3
);
```
**Etape 1:** 
```sql
SELECT id_requirement
FROM requirement_test
GROUP BY id_requirement
HAVING count(id_test) > 3
```
Nous regroupons sur la table `requirement_test` par l'id des exigences en filtrant celles qui ont plus de 3 tests.

**Etape 2:**
```sql
SELECT count(*) as nbexigence
FROM (
    SELECT id_requirement
    FROM requirement_test
    GROUP BY id_requirement
    HAVING count(id_test) > 3
);
```
Comptage des exigences retenues par la sous-requête de l'étape 1.

### Requête 9
![image](https://hackmd.io/_uploads/H1KFp44Jmx.png)

**URL API** : `/campaigns/<int:id_c>/test-books`

**Enoncé** : dans cette question on nous demande d'afficher toutes les informations de la campagne dedmandé
```sql
SELECT c.id_campaign,
       c.campaign_name,
       ts.id_test_set,
       ts.type_test_set,
       t.id_test,
       t.test_name,
       t.test_description,
       t.initial_condition,
       tp.id_test_passage,
       tp.test_state,
       tp.test_passage_at,
       s.id_stage,
       s.stage_name,
       s.stage_description,
       s.expectation,
       sp.state_stage,
       sp.commentary
FROM Campaign AS c,
     Test_set AS ts,
     Test_passage AS tp,
     Test AS t,
     Stage AS s,
     Stage_passage AS sp
WHERE c.id_campaign = ts.id_campaign
  AND ts.id_test_set = tp.id_test_set
  AND tp.id_test = t.id_test
  AND t.id_test = s.id_test
  AND s.id_stage = sp.id_stage --passage de la jointure par deux endroit renvoyant au problème du trigger 3
  AND sp.id_test_passage = tp.id_test_passage
  AND c.id_campaign = %s;

```
**Analyse** : 
**Étape 1 :**
Parcours des tables de la campagne jusqu'aux définitions des tests et de leurs étapes via les jointures dans la clause `WHERE` (`Campaign` $\rightarrow$ `Test_set` $\rightarrow$ `Test_passage` $\rightarrow$ `Test` $\rightarrow$ `Stage`) :
```sql
WHERE c.id_campaign = ts.id_campaign
  AND ts.id_test_set = tp.id_test_set
  AND tp.id_test = t.id_test
  AND t.id_test = s.id_test
```


**Étape 2 :**
Filtrage sur l'identifiant de la campagne souhaitée (`AND c.id_campaign = %s`) et sélection de l'ensemble des colonnes descriptives (campagne, jeu de tests, test, étape) ainsi que les états et commentaires associés.


---
### Requête 10 : 
![image](https://hackmd.io/_uploads/BklEX1HEJQe.png)

**URL API** : `/campaigns/nr/<int:id_c>`

**Enoncé** : L'objectif est d'afficher pour tous le jeux de test de la campagne de type regression, tout les tests dans la table passage test qui correspondent 
```sql
SELECT id_test,
       test_state,
       test_passage_at
FROM test_passage
WHERE id_test_set IN (
    SELECT id_test_set
    FROM test_set
    WHERE id_campaign = %s
      AND type_test_set = 'Non_regression'
);
```
**ANALYSE**: 
**Étape 1 :**
Identification des jeux de tests de non-régression associés à la campagne demandée en filtrant la table `test_set` sur l'identifiant de la campagne (`id_campaign = %s`) et le type de jeu de tests (`test_set_type = 'NON_REGRESSION'`) :
```sql
SELECT id_test_set
FROM test_set
WHERE id_campaign = %s
  AND test_set_type = 'Non_regression'
```

**Étape 2 :**
Récupération des identifiants des tests (`id_test`) ainsi que de leurs résultats (`test_state` et `test_passage_at`) depuis la table `test_passage` via un filtrage ensembliste avec l'opérateur `IN`. Les informations de résultat et la référence du test étant directement stockées dans `test_passage`, il est inutile de joindre la table `Test` lorsque seul le bilan d'exécution est attendu.
```sql
WHERE id_test_set IN (...)
```

---
### Requête 11 : 
![image](https://hackmd.io/_uploads/SkGPeHN1mx.png)

**Ennoncé** : L'objectif de cette requete est de récupérer pour un test donné tout les resultats, c'est a dire toutes les fois ou il c'est trouvé dans passage test 

**URL API** : `/tests/history/<int:id_t>`

```sql
SELECT t.id_test,
       t.test_name,
       tp.id_test_passage,
       tp.test_state,
       tp.test_passage_at
FROM Test AS t,
     Test_passage AS tp
WHERE t.id_test = tp.id_test
AND t.id_test = %s;
```
**ANALYSE**:
**Étape 1 :**
Jointure entre les tables `Test` et `Test_passage` via la clé étrangère `tp.id_test` afin d'associer les informations du test (`t.test_name`) à chacun de ses passages (`tp.id_test_passage`, `tp.test_state`, `tp.test_passage_at`). Le résultat global et la date d'exécution étant directement stockés dans `Test_passage`, il est inutile de joindre les tables `Stage_passage`, `Test_set` ou `Campaign`, ce qui limite le coût de la requête aux deux seules tables nécessaires :
```sql
WHERE t.id_test = tp.id_test
```

---
![image](https://hackmd.io/_uploads/BkH7-BVkXg.png)

### Requête 12 : 

**URL API** : `/campaigns/<int:id_c>/count-tester`

$$\pi_{count\_tester}\big(Test\_passage \bowtie_{Test\_passage.id\_test\_set = Test\_set.id\_test\_set} \sigma_{id\_campaign = x}(Test\_set)\big)\Big)$$

```sql 
SELECT count(DISTINCT tp.id_tester) as nombre_de_tester_ayant_participe
FROM test_passage tp
JOIN test_set ts ON ts.id_test_set = tp.id_test_set
WHERE ts.id_campaign = %s;
``` 
**ANALYSE**:
La jointure entre `test_passage` et `test_set` permet de filtrer sur la campagne ciblé, il suffit donc de faire un COUNT sur les différent id_tester, DISTINCT pour ne pas conter le même s'il a réalisé plusieurs testes

---
### Requête 13
![image](https://hackmd.io/_uploads/BJMhUH417x.png)

**URL API** : `/testers/tests-count`

```sql
SELECT tp.id_tester, t.tester_name, count(id_test) as number_of_tests_performed
FROM test_passage tp
JOIN tester t ON t.id_tester = tp.id_tester
GROUP BY tp.id_tester, t.tester_name;
```
**ANALYSE :** 
L'objectif est de comptabiliser le nombre total d'exécutions de tests réalisées par chaque testeur. On effectue une jointure (`JOIN`) entre `test_passage` et `tester` sur l'identifiant du testeur (`id_tester`) afin d'associer son nom à chaque passage enregistré.
On regroupe ensuite les lignes par testeur (`GROUP BY tp.id_tester, t.tester_name`), puis on applique `COUNT(id_test)` pour calculer le nombre de tests effectués par chacun.

---

### Requête 14 
![image](https://hackmd.io/_uploads/B1t9tEikmg.png)


**Énoncé** : L'objectif est, en parcourant plusieurs tables, de retrouver toutes les informations liées à chaque campagne : son nom, ses dates de début et de fin, la liste de ses jeux de tests (avec leur type : fonctionnel ou non-régression), les tests qui les composent et leur résultat.

**URL API** : `/campaigns/info`

```sql
SELECT c.id_campaign, c.campaign_name, c.start_at, c.end_at,
       ts.id_test_set, ts.type_test_set,
       t.id_test, t.test_name, tp.test_state
FROM Campaign AS c, Test_set AS ts, Test_passage AS tp, Test AS t
WHERE c.id_campaign = ts.id_campaign
  AND ts.id_test_set = tp.id_test_set
  AND tp.id_test = t.id_test;
```

**Analyse** : 

**Étape 1 :**
Parcours de la hiérarchie entre les campagnes, les jeux de tests, les passages de tests et les définitions des tests via des jointures internes implicites dans la clause `WHERE` (`Campaign` $\rightarrow$ `Test_set` $\rightarrow$ `Test_passage` $\rightarrow$ `Test`). 
```sql
WHERE c.id_campaign = ts.id_campaign
  AND ts.id_test_set = tp.id_test_set
  AND tp.id_test = t.id_test
```

**Étape 2 :**
Projection des attributs nécessaires dans la clause `SELECT` pour restituer l'ensemble des informations demandées : les caractéristiques de la campagne (`c.id_campaign`, `c.campaign_name`, `c.start_at`, `c.end_at`), l'identification et la nature du jeu de tests (`ts.id_test_set`, `ts.test_set_type`), ainsi que chaque test associé et son état d'exécution (`t.id_test`, `t.test_name`, `tp.test_state`).

---

### Requête 15
![image](https://hackmd.io/_uploads/S1joXrPJXg.png)

**Énoncé :** L'objectif est de trouver les exigences qui, dans la table `Test_passage`, n'ont aucun échec (`'KO'`) associé parmi les tests qu'elles contiennent.

**URL API** : `/requirements/no-fail`

```sql
SELECT *
FROM Requirement
WHERE id_requirement not in (
    SELECT id_requirement
    FROM Requirement_test
    WHERE id_test in (
        SELECT id_test
        FROM Test_passage
        WHERE test_state = 'KO'
    )
);
```

**Analyse :** Ici, on remarque directement que l'on doit afficher des données n'appartenant qu'à une seule table (`Requirement`), on peut donc réaliser la requète de deux facons différente, sous requêtes ou jointure gauche. Une jointure (`JOIN`) ne suffit pas, car elle filtrerait ligne par ligne (une exigence ayant un test `'OK'` et un test `'KO'` resterait affichée).

---
### Requête 16
![image](https://hackmd.io/_uploads/S1TlfeUyme.png)

**URL API** : `/requirements/sorted-by-ok-tests`

```sql
SELECT r.id_requirement, 
       r.requirement_name, 
       r.requirement_description, 
       COUNT(tp.id_test_passage) AS nb_tests_ok
FROM requirement r
LEFT JOIN requirement_test rt ON rt.id_requirement = r.id_requirement
LEFT JOIN test_passage tp ON tp.id_test = rt.id_test AND tp.test_state = 'OK'
GROUP BY r.id_requirement, r.requirement_name, r.requirement_description
ORDER BY nb_tests_ok DESC;
```

**ANALYSE :**

**Étape 1 :**
Mise en place de jointures à gauches (`LEFT JOIN`) successives entre la table des exigences (`requirement`) et l'association (`requirement_test`), puis avec (`test_passage`). L'utilisation du `LEFT JOIN` est ici garantit qu'aucune exigence ne sera omise du classement, y compris celles qui n'ont encore aucun test associé ou qui ne comptabilisent aucun succès à ce jour.

**Étape 2 :**
Filtrage dans la condition de jointure (`AND tp.test_state = 'OK'`) afin de ne comptabiliser que les exécutions de tests ayant abouti à un résultat validé. L'utilisation de  `COUNT(tp.id_test_passage)` permet de dénombrer exactement le nombre de validations obtenues par exigence.

**Étape 3 :**
Regroupement des lignes par (`GROUP BY r.id_requirement, r.requirement_name, r.requirement_description`) et tri décroissant du résultat (`ORDER BY nb_tests_ok DESC`).

---
### Requête 17 

![image](https://hackmd.io/_uploads/rkIbuBDkXx.png)

**Énoncé :** L'objectif est de trouver les tests qui ne se trouvent pas dans `Test_passage`, c'est-à-dire ceux qui n'ont jamais été réalisés.

**URL API** : `/tests/never-played`

$$\pi_{test.element}\Big(Test \triangleright_{Test.id\_test = Test\_passage.id\_test} Test\_passage\Big)$$

```sql
-- Méthode 1 : Sous-requête (NOT IN)
SELECT *
FROM Test
WHERE id_test NOT IN (
    SELECT id_test
    FROM Test_passage
    "WHERE test_state <> 'WAITING' apres reflexion"
);

-- Méthode 2 : Sous-requête corrélée (NOT EXISTS)
SELECT t.*
FROM Test AS t
WHERE NOT EXISTS (
    SELECT *
    FROM Test_passage AS tp
    WHERE tp.id_test = t.id_test
    "rajout de AND test_state <> 'WAITING' apres reflexion"
);
--rappel a moi même, le not exists est mieux car si un NULL se trouve dans les resultats de la sous requete il renvoie le resultat sans probleme alors que le not in renverrai rien a partir du moment ou un seul NULL est présent 
```

**Analyse :** On cherche ici à afficher uniquement les enregistrements de la table `Test` qui ne possèdent aucune correspondance dans `Test_passage`. On utilise donc une sous-requête d'exclusion (`NOT IN` ou `NOT EXISTS`), not exists étant meilleur dans la gestion des valeurs NULL

---

### Requête 18 

![image](https://hackmd.io/_uploads/S1CJOHvJXl.png)

**Énoncé :** L'objectif de cette requête est similaire à celui des requêtes 15/17, mais appliqué cette fois aux testeurs (`Tester`) n'ayant jamais eu de test en échec (`'KO'`).

**URL API** : `/testers/never-failed`

```sql
-- Méthode 1 : Sous-requête (NOT IN)
SELECT *
FROM Tester
WHERE id_tester NOT IN (
    SELECT id_tester
    FROM Test_passage
    WHERE test_state = 'KO'
);

-- Méthode 2 : Jointure externe gauche (LEFT JOIN / IS NULL)
SELECT DISTINCT te.*
FROM Tester AS te
LEFT JOIN Test_passage AS tp
       ON te.id_tester = tp.id_tester
      AND tp.test_state = 'KO' 
      --ligne autorisé a se coller au coté tester au lieu de se mettre a NULL
WHERE tp.id_test_passage IS NULL; 
--a partir du moment ou y en a un c'est eliminé
```

**Analyse :** Comme précédemment, on ne souhaite afficher que les attributs d'une seule table (`Tester`) sous une contrainte d'absence dans `Test_passage`. Deux approches sont possibles : l'exclusion par sous-requête (`NOT IN` ou `NOT EXISTS`) ou le `LEFT JOIN` filtré sur `IS NULL`. Dans la seconde méthode, le placement de la condition `tp.test_state = 'KO'` directement dans la clause `ON` permet de conserver les testeurs n'ayant jamais eu d'échec tout en éliminant ceux ayant au moins un `'KO'`.


---
### Requête 19
![image](https://hackmd.io/_uploads/H1OIzSwkQl.png)

**URL API** : `/testers/above-average-tests`

```sql
SELECT t.id_tester, t.tester_name, count(id_test) as number_of_tests_performed
FROM test_passage tp
JOIN tester t ON t.id_tester = tp.id_tester
GROUP BY t.id_tester, t.tester_name
HAVING count(id_test) > (
    SELECT AVG(number_of_tests_performed) as average
    FROM (
        SELECT tp.id_tester, 
            t.tester_name, 
            count(id_test) as number_of_tests_performed
        FROM test_passage tp
        JOIN tester t ON t.id_tester = tp.id_tester
        GROUP BY tp.id_tester, t.tester_name
    )
);
```

**ANALYSE :**

**Étape 1 :**
Réalisation d'une jointure (`JOIN`) entre `test_passage` et `tester` pour associer chaque passage de test au nom de l'utilisateur l'ayant effectué. 

**Étape 2 :**
Regroupement des lignes par identifiant et nom du testeur `GROUP BY t.id_tester, t.tester_name` et calcul du nombre total de tests exécutés par chacun à l'aide de la fonction `COUNT(id_test)`.

**Étape 3 :**
Filtrage du résultat à l'aide de `HAVING`. Il compare le total de tests de chaque testeur au résultat d'une sous-requête. Cette sous-requête calcule la moyenne `AVG(nb_tests)` du nombre d'exécutions réalisées par l'ensemble des testeurs.

---
### Requête 20
![image](https://hackmd.io/_uploads/BJYCVSP1Ql.png) 

**URL API** : `/tests-sets/<id_ts>/tests`

$$\pi_{test.element}\Big(\sigma_{id\_test\_set = x}(Test\_passage) \bowtie_{Test\_passage.id\_test = Test.id\_test} Test\Big)$$

```sql
SELECT t.id_test, t.test_name, t.test_description, t.condition_init, t.id_plan,
       CASE
           WHEN (tp.test_state = 'KO') THEN 'Test echoue'
           WHEN (tp.test_state = 'OK') THEN 'Test passe'
           WHEN (tp.test_state = 'WAITING') THEN 'Test en cours'
       END
FROM test_passage tp
JOIN test t ON t.id_test = tp.id_test
WHERE tp.id_test_set = %s;
```
**ANALYSE :**

**Étape 1 :**
Mise en place d'une jointure(`JOIN`) entre `test_passage` et `test` sur l'identifiant commun (`tp.id_test = t.id_test`). Cela permet de lier l'historique d'un passage aux informations du test concerné (nom, description, conditions initiales et plan associé).

**Étape 2 :**
Filtrage des résultats par l'identifiant du jeu de tests (`WHERE tp.id_test_set = %s`) passé en paramètre de la requête API.

**Étape 3 :**
Récupération de l'état d'exécution de chaque test (`tp.test_state`), permettant ainsi d'obtenir le niveau d'avancement du jeu de tests et formattage en fonction de ce dernier.

---
### Requête 21 
![image](https://hackmd.io/_uploads/rJjcaBOJQl.png)

**URL API** : `/requirements/sorted-by-last-test-date`

```sql
SELECT r.*, MAX(tp.test_passage_at) as last_test_at
FROM requirement r
JOIN requirement_test rt ON r.id_requirement = rt.id_requirement
JOIN test_passage tp ON tp.id_test = rt.id_test
WHERE (tp.id_test, tp.test_passage_at) IN (
    SELECT id_test, MAX(test_passage_at)
    FROM test_passage
    GROUP BY id_test
)
GROUP BY r.id_requirement, r.requirement_name, r.requirement_description
ORDER BY last_test_at ASC;
```
**Analyse**

**Étape 1 :**
Mise en place d'une sous-requête permettant d'isoler le dernier passage pour chaque test (`SELECT id_test, MAX(test_passage_at) FROM test_passage GROUP BY id_test`).

**Étape 2 :**
Réalisation de jointures successives entre la table des exigences (`requirement`), la table `requirement_test` et la table filtrée des passages de tests (`test_passage`).

**Étape 3 :**
Regroupement des lignes par les attributs de l'exigence (`GROUP BY r.id_requirement, r.requirement_name, r.requirement_description`) et calcul de la date de la dernière activité  pour chaque exigence via `MAX(tp.test_passage_at)`. Le résultat est ensuite trié par ordre chronologique croissant (`ORDER BY last_test_at ASC`) pour faire apparaître en premier les exigences testées le plus anciennement.

---
### Requête 22
![image](https://hackmd.io/_uploads/ryojTHukXl.png)

**Énoncé :** L'objectif de cette derniere question est de récupérer plusieurs infos sur les exigences en mélangeant un grand nombre de notion du sql.

**URL API** : `/requirements/summary`

```sql
SELECT
  r.id_requirement,
  r.requirement_name,
  -- distincte si un test est passé plusieurs fois
  COUNT(DISTINCT rt.id_test) AS nb_test_total,
  CASE
    -- des qqu'un test est ko on STOP
    WHEN COUNT(CASE WHEN tp.test_state = 'KO' THEN 1 END) > 0
      THEN 'KO'
    WHEN COUNT(CASE WHEN tp.test_state = 'WAITING' THEN 1 END) > 0
      THEN 'WAITING'
    -- grace a la jointure gauche on a aussi les non teste
    WHEN COUNT(tp.id_test_passage) = 0
      THEN 'Non testée'
    ELSE 'OK'
  END AS etat_exigence,
  -- condition ici afin de ne pas supprimer pour les autres
  -- resultat avec un where
  COUNT(
    DISTINCT CASE
      WHEN tp.test_state = 'KO' THEN tp.id_test
    END
  ) AS nb_tests_ko,
  -- RANK() et OVER trouvés sur internet car on ne connaissait pas :
  -- permet de classer les exigences selon leur nombre de tests KO
  -- croissant sans écraser les lignes du GROUP BY
  RANK() OVER (
    -- pareil que pour conter le nombre de test KO au dessus
    ORDER BY COUNT(
      DISTINCT CASE
        WHEN tp.test_state = 'KO' THEN tp.id_test
      END
    ) ASC
  ) AS rang
FROM Requirement AS r
JOIN Requirement_test AS rt
  ON r.id_requirement = rt.id_requirement
-- LEFT join afin de garder aussi les exigences dont les tests ne
-- sont pas encore réalisé
LEFT JOIN Test_passage AS tp
  ON rt.id_test = tp.id_test
GROUP BY
  r.id_requirement,
  r.requirement_name
-- tri final pour afficher les lignes dans l'ordre du classement
ORDER BY rang ASC;
```

**Analyse et démarche :**
Pour construire cette requête complexe, nous avons procédé par étapes successives :
1. **Base de départ (`JOIN` et `GROUP BY`) :** Nous avons d'abord relié `Requirement` et `Requirement_test` en regroupant par exigence afin de ne conserver que celles ayant au moins un test associé et d'en compter le total (avec `DISTINCT` pour éviter les doublons liés aux passages multiples).
2. **Intégration des résultats (`LEFT JOIN`) :** Nous avons ensuite rattaché la table `Test_passage` via une jointure externe gauche pour récupérer l'état des tests sans perdre les exigences dont les tests n'ont pas encore été joués.
3. **Comptage des échecs et synthèse (`CASE WHEN`) :** Plutôt que de filtrer avec un `WHERE` (ce qui aurait supprimé les exigences à 0 échec), nous avons utilisé des conditions `CASE WHEN` directement dans le `SELECT` pour compter les tests `'KO'` et déduire l'état global de chaque exigence (`'KO'`, `'Non testée'` ou `'OK'`).
4. **Classement (`RANK() OVER`) :** Ne connaissant pas de méthode native en SQL pour établir un rang après un `GROUP BY`, des recherches sur Internet nous ont permis de découvrir et d'appliquer la syntaxe `RANK() OVER (ORDER BY ... ASC)`, complétée par un `ORDER BY` final pour afficher les résultats dans l'ordre du classement.

---
### Optimisation physique et structures d'indexation(perspectives futurs)

Comme vu en cours, lorsque le volume de données augmente (notamment sur la table `Test_passage` qui accumule l'historique de toutes les exécutions), le parcours séquentiel des blocs(pages) disque devient coûteux en entrées/sorties. Pour optimiser ces temps d'accès, plusieurs structures d'indexation vues en cours pourraient être mises en place selon la nature des requêtes :

* **Index en arbre B+ (*B+ Tree*) :** C'est la structure idéale (et utilisée par défaut par PostgreSQL) pour indexer les clés étrangères de jointure (`id_campaign`, `id_test_set`, `id_test`) ainsi que les attributs impliqués dans des recherches par intervalle. Grâce au chaînage séquentiel de ses feuilles et à sa faible hauteur équilibrée, l'arbre B+ permet à la fois un accès logarithmique rapide et un parcours ordonné sans tri supplémentaire.
```sql
CREATE INDEX idx_test_passage_id_test ON Test_passage (id_test);
CREATE INDEX idx_test_passage_id_test_set ON Test_passage (id_test_set);
CREATE INDEX idx_test_set_id_campaign ON Test_set (id_campaign);
```
* **Hachage statique et dynamique :** Pour les requêtes reposant exclusivement sur des recherches par égalité stricte(comme le filtrage sur un identifiant précis `id_test = x` ou sur l'état `test_state = 'KO'`), car le hachage empêche les recherches par plage de valeur, une indexation par hachage offre un accès quasi immédiat en temps constant de 1. Toutefois, contrairement au **hachage statique** dont le nombre fixe de paniers entraîne rapidement des chaînes de débordement coûteuses (création de page de débordement) lors de l'insertion massive de nouveaux passages de tests, le **hachage dynamique** vu en cours permet d'adapter dynamiquement la taille de l'index à la croissance de la base tout en évitant la dégradation des performances en fonction du nombre de bit pris en compte pour le tri.
```sql
CREATE INDEX idx_test_passage_state_hash ON Test_passage USING hash (test_state);
CREATE INDEX idx_stage_passage_state_hash ON Stage_passage USING hash (state_stage);
--hachage dynamique d'office sur postgres sql c'est mieux pas besoin de préciser
```

#### Analyse comparative des performances : avec et sans indexation

Afin de mesurer concrètement l'impact des index sur les temps de réponse, nous avons rempli la table `Test_passage` avec **100 000 enregistrements** générés aléatoirement.

Notre test porte sur une recherche par égalité stricte sur la clé étrangère `id_test`. En effet, contrairement aux clés primaires (`PRIMARY KEY`) et aux contraintes d'unicité (`UNIQUE`), **PostgreSQL ne crée pas d'index automatiquement sur les clés étrangères** : sans intervention manuelle, poqtgres est contraint de parcourir l'intégralité de la table.

Pour observer le comportement interne de l'optimiseur et mesurer le coût réel des opérations, nous utilisons la commande :

```sql
EXPLAIN (ANALYZE, BUFFERS)
```
devant chaque requete que l'on execute
##### 1. Exécution sans index (balayage séquentiel)

Dans un premier temps, nous exécutons la recherche avant toute création d'index :

![Résultat EXPLAIN sans index](https://hackmd.io/_uploads/rJ1-TrylQe.png)

Les trois informations entourées en rouge mettent en évidence le coût de cette recherche :
1. **Méthode d'accès (`Seq Scan on test_passage`) :** PostgreSQL effectue un balayage séquentiel complet de la table, lisant les 100 000 lignes une par une.
2. **Entrées/Sorties (`Buffers: shared hit=1594`) :** Le moteur doit lire **1 594 pages mémoire** pour filtrer les enregistrements.
3. **Temps d'exécution (`Execution Time: 10.747 ms`) :** Le temps total nécessaire pour résoudre la requête.

##### 2. Création des index pertinents

Nous appliquons ensuite notre stratégie d'indexation en créant notamment un **index par hachage dynamique (`USING hash`)** sur `id_test`, particulièrement adapté aux recherches par égalité stricte (`=`) :

![Création des index](https://hackmd.io/_uploads/HJFrwHJe7x.png)

##### 3. Exécution avec index par hachage

En relançant la recherche sur `id_test` dans `Test_passage`, le plan d'exécution change radicalement :

![Résultat EXPLAIN avec index Hash](https://hackmd.io/_uploads/HJjwTByx7l.png)

On observe immédiatement trois améliorations majeures :
1. **Méthode d'accès (`Index Scan using idx_tp_id_test_hash`) :** PostgreSQL s'appuie sur l'index de hachage pour calculer directement l'adresse du panier cible en complexité $O(1)$, sans parcourir la table.
2. **Entrées/Sorties (`Buffers: shared hit=2`) :** Seules **2 pages de 8 Ko** sont lues (la méta-page de l'index et le panier correspondant).
3. **Temps d'exécution (`Execution Time: 0.051 ms`) :** Le temps de réponse devient quasi instantané.

##### 4. Bilan chiffré des gains obtenus

| Indicateur | Sans index (`Seq Scan`) | Avec index (`Hash`) | Gain / Facteur d'amélioration |
| :--- | :--- | :--- | :--- |
| **Blocs de 8 Ko lus (`Buffers`)** | 1 594 pages ($\approx 12,75\text{ Mo}$) | 2 pages ($16\text{ Ko}$) | **797× moins** de blocs lus  |
| **Temps d'exécution** | $10,747\text{ ms}$ | $0,051\text{ ms}$ | **210,7× plus rapide**  |

* **Réduction des entrées/sorties (blocs de 8 Ko lus) :**
  $$\frac{1\,594}{2} = 797 $$
* **Accélération du temps de calcul :**
  $$\frac{10,747}{0,051} \approx 210,7 $$
----
## Conclusion
Ce projet nous a permis de concevoir et de développer une solution complète de gestion et de suivi de campagnes de tests logiciels, allant de la modélisation conceptuelle des données jusqu'à leur exploitation au sein d'une application web.

Sur le plan des bases de données, la phase de conception (MCD) a abouti à un schéma relationnel normalisé sous **PostgreSQL**, garantissant l'intégrité et la cohérence des informations manipulées (campagnes, jeux de tests, cas de tests, testeurs et historiques d'exécution). L'ajout de contraintes d'intégrité et de déclencheurs (*triggers*) permet d'automatiser les règles métiers directement au niveau du SGBD. Par ailleurs, la traduction des requêtes en algèbre relationnelle ainsi que la mise en place d'une stratégie d'indexation ciblée (**arbres B+** pour les recherches par intervalles et **hachage dynamique** sur les clés étrangères pour les égalités strictes) ont permis d'optimiser drastiquement les accès aux données, comme l'ont confirmé nos mesures de performance (`EXPLAIN (ANALYZE, BUFFERS)`) réalisées sur un jeu de 100 000 enregistrements.

Côté applicatif, le développement d'une API REST en **Python avec Flask et `psycopg2`** a permis d'assurer l'interface entre le serveur de base de données et les utilisateurs.

Enfin, plusieurs pistes d'amélioration pourraient prolonger ce travail :
- **Sécurité et gestion des droits :** mise en place d'une authentification couplée à des rôles PostgreSQL restreints pour différencier les privilèges selon le profil, peut etre sous forme de trigger (administrateur, chef de projet, testeur).
- **Interface utilisateur et visualisation :** enrichissement du front-end avec des tableaux de bord graphiques (taux de réussite par campagne, évolution des anomalies) et export automatique des bilans de campagne au format PDF.


# Retour d'expérience 

Cette section a pour objectif de présenter le bilan critique de notre projet à l'issue des échanges avec M. Frédéric Salvo et de l'observation des réalisations des autres groupes. Nous détaillerons ainsi les points forts de notre solution ainsi que les axes d'amélioration identifiés.

## Amélioration 

après analyse plusieurs axes d'améliorations sont possible avec chacune un degres d'importance différent nous allons commencer par le plus important et finiront par ce avec le moin d'importance 

#### 1. Distinction entre l'état « en attente » et « en cours » (`IN_PROGRESS`)

En fonction du point de vue notre principale limite de conception pourrait être l'absence de distinction entre un test simplement planifié (non démarré) et un test en cours d'exécution : les deux cas étaient regroupés sous l'unique état `'WAITING'`, en partant du principe qu'une campagne n'est créée qu'au moment où elle débute.

Pour affiner le suivi de l'avancement, l'amélioration nécessaire consiste à introduire un quatrième état `'IN_PROGRESS'` dans le domaine `Type_state` (en ajustant la taille du `VARCHAR` à 11 caractères pour accueillir cette valeur) :

```sql
CREATE DOMAIN Type_state 
AS VARCHAR(11)
CHECK (VALUE IN ('OK', 'KO', 'WAITING', 'IN_PROGRESS'));
```

Suite à cette évolution, les **requêtes 4 et 17** doivent être légèrement ajustées si l'on considère qu'un « test passé » désigne exclusivement un test entièrement terminé (`'OK'` ou `'KO'`), en excluant les tests planifiés (`'WAITING'`) ou en cours (`'IN_PROGRESS'`) :

* **Requête 4 (synthèse des tests passés par exigence) :**

```sql
SELECT r.id_requirement, r.requirement_name, t.test_name, 
       tp.test_passage_at, tp.test_state, t.id_test, tp.id_test_passage
FROM Requirement AS r, Test AS t, Test_passage AS tp, Requirement_test AS rt
WHERE r.id_requirement = rt.id_requirement
  AND rt.id_test = t.id_test
  AND t.id_test = tp.id_test
  -- ---------------------
  AND (tp.test_state = 'OK' OR tp.test_state = 'KO') -- ligne ajoute
  -- ---------------------
ORDER BY r.id_requirement, t.id_test;
```

* **Requête 17 (tests n'ayant encore jamais été joués) :**

```sql
SELECT *
FROM Test
WHERE id_test NOT IN (
    SELECT id_test
    FROM Test_passage
    -- ------------------
    WHERE (test_state = 'OK' OR test_state = 'KO') -- ligne ajouté
    -- ------------------
);
```

#### 2. Ajout de test unitaire plus poussé 

Intégrer aux scripts de tests une validation automatique des données retournées par l'API (contrôle du contenu JSON), accompagnée de messages d'erreur plus explicites afin de faciliter le debug.
- **Vérification automatique des données :** ajouter des contrôles (`assert`) dans notre script Python pour vérifier que les résultats sont bons sans tout relire à la main (bonnes pratiques de [Software Engineering at Google](https://abseil.io/resources/swe-book/html/ch12.html)) et comparer automatiquement les résultats entre plusieurs requêtes ([test métamorphique de Chen et al.](https://arxiv.org/abs/2002.12543)).
- **Normalisation de l'API :** décrire les routes de l'API avec la norme [OpenAPI 3.1](https://spec.openapis.org/oas/v3.1.0.html) et uniformiser les codes de retour HTTP ainsi que les messages d'erreur JSON selon les standards [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) et [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html).

Créer une vue pour le résultats d'une exigence, permet de réduire la taille des codes 

#### 3. Ajout de verification 
Renforcer l'intégrité des données à l'aide de contraintes CHECK supplémentaires sur les tables, notamment sur Campaign afin de garantir la cohérence chronologique des dates 
```sql
(CHECK (end_at IS NULL OR start_at <= end_at))
```

#### 4. Création d'une vue pour le calcul du résultat d'une exigence

Afin d'éviter la redondance de code SQL et de centraliser la logique métier dans plusieurs requêtes (notamment les requêtes 5, 15 et 22), il serait pertinent de créer une vue dédiée calculant automatiquement l'état global de chaque exigence :

```sql
CREATE OR REPLACE VIEW v_requirement_result AS
SELECT
  r.id_requirement,
  r.requirement_name,
  CASE
    WHEN COUNT(CASE WHEN tp.test_state = 'KO' THEN 1 END) > 0 
    THEN 'KO'
    WHEN COUNT(CASE WHEN tp.test_state = 'WAITING' THEN 1 END) > 0 
    THEN 'WAITING'
    WHEN COUNT(tp.id_test_passage) = 0 THEN 'Non testée'
    ELSE 'OK'
  END AS etat_exigence
FROM Requirement AS r
LEFT JOIN Requirement_test AS rt
  ON r.id_requirement = rt.id_requirement
LEFT JOIN Test_passage AS tp
  ON rt.id_test = tp.id_test
GROUP BY
  r.id_requirement,
  r.requirement_name;
```

Cette vue simplifie ensuite les requêtes applicatives (par exemple `SELECT * FROM v_requirement_result;`) et assure l'indépendance logique des données selon l'architecture à trois niveaux **ANSI/SPARC** vu en cours et rappelé en dessous
![image](https://hackmd.io/_uploads/Hkt_G-Pe7e.png)
En isolant ce calcul dans une vue (niveau externe du modèle ANSI/SPARC), l'API interroge uniquement une interface simple et stable sans dépendre de la structure interne des tables : si la base de données évolue, seule la vue est modifiée sans impacter le code de l'application.

---
## Atouts

#### 1. Optimisation et choix des structures d'indexation

Plutôt que d'appliquer des index par défaut, nous avons analysé le comportement de nos requêtes afin de sélectionner la structure physique la plus adaptée en fonction de la donnée souhaité :

- **Arbres B+**
- **Hachage**

La mesure concrète des temps d'exécution avant et après permet de quantifier objectivement les gains de performance obtenus et donne à notre démarche une réelle plus-value technique.

#### 2. Ajout de tests API pour valider simultanément la syntaxe des requêtes

Afin d'éviter une vérification manuelle fastidieuse et de détecter immédiatement toute erreur de syntaxe SQL ou de liaison avec la base de données, nous avons mis en place un script Python automatisé interrogeant l'ensemble des 22 routes de l'API ainsi que toutes les requêtes CRUD. Ce script contrôle automatiquement les codes de retour HTTP (`200`, `404`, ...) ainsi que la structure JSON des réponses renvoyées, ce qui permet de valider en une seule exécution le bon fonctionnement global des requêtes et de gagner un temps précieux lors des futures modifications (tests de non-régression).

#### 3.imager et annoter le contrendu 
Tout au long de notre démarche, nous avons choisi d'illustrer et d'annoter systématiquement nos schémas et captures d'écran pour deux raisons complémentaires :

- **Faciliter notre propre relecture :** disposer de repères visuels clairs afin de retrouver rapidement la logique de conception et les choix effectués si nous reprenons le projet plus tard.
- **Guider le correcteur :** rendre notre méthode de travail immédiatement lisible et retracer explicitement le cheminement intellectuel qui nous a conduits à nos choix, y compris à l'origine de certaines erreurs d'analyse.
