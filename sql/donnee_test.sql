-- ============================================================================
-- JEU DE DONNÉES FINAL (Validation Triggers & 22 Requêtes)
-- Projet : Gestion des tests fonctionnels
-- ============================================================================

BEGIN;

-- 1. Nettoyage complet des tables et réinitialisation des compteurs SERIAL à 1
TRUNCATE TABLE 
    Stage_passage, 
    Test_passage, 
    Requirement_test, 
    Stage, 
    Test, 
    Test_set, 
    Campaign, 
    Tester, 
    Plan, 
    Requirement 
RESTART IDENTITY CASCADE;

-- 2. Plans de test (Plan)
INSERT INTO Plan (plan_name) VALUES
('Plan_Auth'),   -- id_plan = 1
('Plan_Panier'); -- id_plan = 2

-- 3. Exigences logicielles (Requirement)
INSERT INTO Requirement (requirement_name, requirement_description) VALUES
('REQ-1', 'Connexion utilisateur'),    -- id_requirement = 1
('REQ-2', 'Ajout article au panier'),  -- id_requirement = 2
('REQ-3', 'Export PDF (sans test)');   -- id_requirement = 3 (sans test pour valider les LEFT JOIN)

-- 4. Tests fonctionnels (Test)
INSERT INTO Test (test_name, test_description, condition_init, id_plan) VALUES
('Test_1', 'Login valide', 'Compte actif', 1),                           -- id_test = 1
('Test_2', 'Login invalide', 'Compte actif', 1),                         -- id_test = 2
('Test_3', 'Ajout produit', 'Utilisateur logge', 2),                     -- id_test = 3
('Test_4_Jamais_Joue', 'Test en attente de planification', 'Aucune', 1); -- id_test = 4 (pour valider la Q17)

-- 5. Association Exigences <-> Tests (Requirement_test)
INSERT INTO Requirement_test (id_test, id_requirement) VALUES
(1, 1), -- Test_1 couvre REQ-1
(2, 1), -- Test_2 couvre REQ-1
(3, 2); -- Test_3 couvre REQ-2

-- 6. Étapes des tests (Stage)
INSERT INTO Stage (stage_name, stage_description, expectation, id_test) VALUES
('Etape_1_1', 'Saisir login', 'Champ rempli', 1),         -- id_stage = 1 (Test 1)
('Etape_1_2', 'Valider', 'Connexion OK', 1),              -- id_stage = 2 (Test 1)
('Etape_2_1', 'Saisir mauvais mdp', 'Champ rempli', 2),   -- id_stage = 3 (Test 2)
('Etape_2_2', 'Valider', 'Message erreur', 2),            -- id_stage = 4 (Test 2)
('Etape_3_1', 'Cliquer Ajouter', 'Panier = 1', 3);        -- id_stage = 5 (Test 3)

-- 7. Campagnes de test (Campaign)
INSERT INTO Campaign (campaign_name, software_version, start_at, end_at) VALUES
('Campagne_1', '1.0', '2026-10-01', '2026-10-15'), -- id_campaign = 1
('Campagne_2', '2.0', '2026-11-01', NULL);         -- id_campaign = 2

-- 8. Jeux de tests (Test_set)
INSERT INTO Test_set (type_test_set, id_campaign) VALUES
('Functional', 1),     -- id_test_set = 1 (Campagne 1)
('Non_regression', 2); -- id_test_set = 2 (Campagne 2)

-- 9. Testeurs (Tester)
INSERT INTO Tester (tester_name) VALUES
('Alice'), -- id_tester = 1
('Bob');   -- id_tester = 2

-- ============================================================================
-- 10. Passages de tests (Test_passage)
-- Le Trigger 1 génère automatiquement toutes les lignes dans Stage_passage en 'WAITING'
-- ============================================================================
INSERT INTO Test_passage (id_test_set, id_tester, id_test) VALUES
(1, 1, 1), -- id_test_passage = 1 : Test_1 (Functional, Alice)    -> finira OK
(1, 2, 2), -- id_test_passage = 2 : Test_2 (Functional, Bob)      -> finira KO
(2, 1, 3), -- id_test_passage = 3 : Test_3 (Non_regression, Alice)-> restera WAITING
(2, 1, 1); -- id_test_passage = 4 : Test_1 (Non_regression, Alice)-> finira OK (historique)

-- ============================================================================
-- 11. Mise à jour des étapes (Stage_passage)
-- Le Trigger 2 recalcule automatiquement l'état (OK, KO) et la date dans Test_passage
-- ============================================================================

-- Passage 1 (Test_1) : toutes les étapes à OK -> Test_passage 1 devient 'OK'
UPDATE Stage_passage
SET state_stage = 'OK', commentary = 'RAS'
WHERE id_test_passage = 1;

-- Passage 2 (Test_2) : étape 4 en échec -> Test_passage 2 devient 'KO'
UPDATE Stage_passage
SET state_stage = 'OK', commentary = 'Saisie OK'
WHERE id_test_passage = 2 AND id_stage = 3;

UPDATE Stage_passage
SET state_stage = 'KO', commentary = 'Message erreur absent'
WHERE id_test_passage = 2 AND id_stage = 4;

-- Passage 3 (Test_3) : aucune mise à jour -> Test_passage 3 reste 'WAITING'

-- Passage 4 (Test_1 en non-régression) : toutes les étapes à OK -> Test_passage 4 devient 'OK'
UPDATE Stage_passage
SET state_stage = 'OK', commentary = 'OK en non-regression'
WHERE id_test_passage = 4;

COMMIT;
