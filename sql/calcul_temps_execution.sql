--b+arbre
EXPLAIN (ANALYZE, BUFFERS)
SELECT id_test, test_state, test_passage_at
FROM Test_passage
WHERE test_passage_at BETWEEN '2026-10-01 00:00:00' AND '2026-10-05 23:59:59';

--hachage
EXPLAIN (ANALYZE, BUFFERS)
SELECT id_test_passage, test_state, test_passage_at
FROM Test_passage
WHERE id_test = (SELECT MIN(id_test) + 10 FROM Test);

