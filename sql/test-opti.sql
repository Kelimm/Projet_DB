--genere avec l'ia
WITH refs AS (
    SELECT
        (SELECT array_agg(id_test_set) FROM Test_set) AS sets,
        (SELECT array_agg(id_tester) FROM Tester) AS testers,
        (SELECT array_agg(id_test) FROM Test) AS tests
)
INSERT INTO Test_passage (test_passage_at, test_state, id_test_set, id_tester, id_test)
SELECT
    TIMESTAMP '2026-01-01 00:00:00' + (random() * interval '365 days'),
    CASE
        WHEN random() < 0.05 THEN 'KO'
        WHEN random() < 0.15 THEN 'WAITING'
        ELSE 'OK'
    END::Type_state,
    refs.sets[1 + (i % array_length(refs.sets, 1))],
    refs.testers[1 + (i % array_length(refs.testers, 1))],
    refs.tests[1 + (i % array_length(refs.tests, 1))]
FROM generate_series(1, 100000) AS i, refs;

-- Mise à jour des statistiques internes de PostgreSQL
ANALYZE Test_passage;
