/* debut requete sql*/

-- question 1
SELECT *
FROM requirement;

--question 2
SELECT rt.id_test, t.test_name
FROM Test as t, Requirement_test as rt
WHERE t.id_test = rt.id_test
  AND rt.id_requirement = %s ;

--question3
SELECT r.id_requirement, r.requirement_name, count(id_test) as nb_test
FROM Requirement as r
LEFT JOIN Requirement_test as rt
       ON r.id_requirement = rt.id_requirement
GROUP BY r.id_requirement
ORDER BY r.id_requirement;

--question4
SELECT r.id_requirement, r.requirement_name, t.test_name, tp.test_passage_at, tp.test_state, t.id_test, tp.id_test_passage
FROM Requirement AS r, Test as t, Test_passage as tp, Requirement_test as rt
WHERE r.id_requirement = rt.id_requirement
  AND rt.id_test = t.id_test
  AND t.id_test = tp.id_test
ORDER BY r.id_requirement, t.id_test;

--question 5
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

--question 6
SELECT sp.id_stage_passage, s.stage_name, sp.state_stage, sp.commentary
FROM stage_passage sp
JOIN test_passage tp ON sp.id_test_passage = tp.id_test_passage
JOIN test_set ts ON tp.id_test_set = ts.id_test_set
JOIN stage s ON sp.id_stage = s.id_stage
WHERE ts.id_campaign = %s
  AND sp.state_stage = 'KO';

--question 7
SELECT t.id_test, t.test_name, tp.id_tester, tp.test_state
FROM Test AS t
JOIN test_passage AS tp ON tp.id_test = t.id_test
WHERE tp.test_passage_at BETWEEN %s AND %s
ORDER BY tp.id_test;
--question 8
SELECT count(*) as nbexigence
FROM (
    SELECT id_requirement
    FROM requirement_test
    GROUP BY id_requirement
    HAVING count(id_test) > 3
);

--question8
SELECT count(*) as nbexigence
FROM (
    SELECT id_requirement
    FROM requirement_test
    GROUP BY id_requirement
    HAVING count(id_test) > 3
);
--question 9
--réalisé our montrer que la sous requete aurai était possible seulement si on nous demandais les éléments d'une seule table dans le select
SELECT *
FROM Test
WHERE id_test IN (
    SELECT id_test
    FROM Test_passage
    WHERE id_test_set IN (
        SELECT id_test_set
        FROM Test_set
        WHERE id_campaign = %s
    )
);

SELECT c.id_campaign,
       c.campaign_name,
       ts.id_test_set,
       ts.type_test_set,
       t.id_test,
       t.test_name,
       t.test_description,
       t.condition_init,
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
  AND s.id_stage = sp.id_stage
  AND sp.id_test_passage = tp.id_test_passage
  AND c.id_campaign = %s;

--question 10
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

--question 11
SELECT t.id_test,
       t.test_name,
       tp.id_test_passage,
       tp.test_state,
       tp.test_passage_at
FROM Test AS t,
     Test_passage AS tp
WHERE t.id_test = tp.id_test
  AND t.id_test = %s;

--question 12
SELECT count(DISTINCT tp.id_tester) as nombre_de_tester_ayant_participe
FROM test_passage tp
JOIN test_set ts ON ts.id_test_set = tp.id_test_set
WHERE ts.id_campaign = %s;

--question 13
SELECT tp.id_tester, t.tester_name, count(id_test) as number_of_tests_performed
FROM test_passage tp
JOIN tester t ON t.id_tester = tp.id_tester
GROUP BY tp.id_tester, t.tester_name;

--question 14
SELECT c.id_campaign, c.campaign_name, c.start_at, c.end_at,
       ts.id_test_set, ts.type_test_set,
       t.id_test, t.test_name, tp.test_state
FROM Campaign AS c, Test_set AS ts, Test_passage AS tp, Test AS t
WHERE c.id_campaign = ts.id_campaign
  AND ts.id_test_set = tp.id_test_set
  AND tp.id_test = t.id_test;

--ATTENTION on nous demande la raison pour laquel le test a etait réalisé mais ici les tests en waiting ne sont pas réalisé donc ambiguité

--question15 (deux versions car on demadande que des elemnts d'une table on peut donc faire sous requete et jointure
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

SELECT r.*
FROM Requirement AS r
WHERE NOT EXISTS (
    SELECT *
    FROM Requirement_test AS rt,
         Test_passage AS tp
    WHERE rt.id_requirement = r.id_requirement
      AND rt.id_test = tp.id_test
      AND tp.test_state = 'KO'
);

--question 16
SELECT r.id_requirement, r.requirement_name, r.requirement_description, COUNT(tp.id_test_passage) AS number_of_tests_OK
FROM requirement r
LEFT JOIN requirement_test rt ON rt.id_requirement = r.id_requirement
LEFT JOIN test_passage tp ON tp.id_test = rt.id_test AND tp.test_state = 'OK'
GROUP BY r.id_requirement, r.requirement_name, r.requirement_description
ORDER BY number_of_tests_OK DESC;

--question17
SELECT t.*
FROM Test AS t
WHERE NOT EXISTS (
    SELECT *
    FROM Test_passage AS tp
    WHERE tp.id_test = t.id_test;

--question18 deux version pareil bien pour montrer au prof qu'on a bien compris
SELECT *
FROM Tester
WHERE id_tester not in (
    SELECT id_tester
    FROM Test_passage
    WHERE test_state = 'KO'
);

SELECT DISTINCT te.*
FROM Tester AS te
LEFT JOIN Test_passage AS tp
       ON te.id_tester = tp.id_tester
      AND tp.test_state = 'KO'
WHERE tp.id_test_passage IS NULL;

--question 19
SELECT t.id_tester, t.tester_name, count(id_test) as number_of_tests_performed
FROM test_passage tp
JOIN tester t ON t.id_tester = tp.id_tester
GROUP BY t.id_tester, t.tester_name
HAVING count(id_test) > (
    SELECT AVG(number_of_tests_performed) as average
    FROM (
        SELECT tp.id_tester, t.tester_name, count(id_test) as number_of_tests_performed
        FROM test_passage tp
        JOIN tester t ON t.id_tester = tp.id_tester
        GROUP BY tp.id_tester, t.tester_name
    )
);

--question 20
SELECT t.id_test, t.test_name, t.test_description, t.condition_init, t.id_plan,
       CASE
           WHEN (tp.test_state = 'KO') THEN 'Test echoue'
           WHEN (tp.test_state = 'OK') THEN 'Test passe'
           WHEN (tp.test_state = 'WAITING') THEN 'Test en cours'
       END
FROM test_passage tp
JOIN test t ON t.id_test = tp.id_test
WHERE tp.id_test_set = %s;

--question 21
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

--question 22
SELECT r.id_requirement,
       r.requirement_name,
       COUNT(DISTINCT rt.id_test) AS nb_test_total, --distincte si un test est passé plusieurs fois
       CASE
           WHEN COUNT(CASE WHEN tp.test_state = 'KO' THEN 1 END) > 0 THEN 'KO' -- des qqu'un test est ko on STOP
           WHEN COUNT(CASE WHEN tp.test_state = 'WAITING' THEN 1 END) > 0 THEN 'WAITING'
           WHEN COUNT(tp.id_test_passage) = 0 THEN 'Non testée' -- grace a la jointure gauche on a aussi les non teste
           ELSE 'OK'
       END AS etat_exigence,
       COUNT(DISTINCT CASE WHEN tp.test_state = 'KO' THEN tp.id_test END) AS nb_tests_ko, --condition ici afin de ne pas supprimer pour les autres resultat avec un where
       -- RANK() et OVER trouvés sur internet car on ne connaissait pas : permet de classer les exigences selon leur nombre de tests KO croissant sans écraser les lignes du GROUP BY
       RANK() OVER (
           ORDER BY COUNT(DISTINCT CASE WHEN tp.test_state = 'KO' THEN tp.id_test END) ASC -- pareil que pour conter le nombre de test KO au dessus
       ) AS rang
FROM Requirement AS r
JOIN Requirement_test AS rt
  ON r.id_requirement = rt.id_requirement
LEFT JOIN Test_passage AS tp --LEFT join afin de garder aussi les exigences dont les tests ne sont pas encore réalisé
       ON rt.id_test = tp.id_test
GROUP BY r.id_requirement, r.requirement_name
ORDER BY rang ASC; --tri final pour afficher les lignes dans l'ordre du classement
