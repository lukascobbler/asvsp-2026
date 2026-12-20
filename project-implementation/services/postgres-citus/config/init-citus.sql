SELECT citus_set_coordinator_host('citus-coordinator', 5432);

SELECT citus_add_node('citus-worker1', 5432)
WHERE NOT EXISTS (SELECT FROM pg_dist_node WHERE nodename = 'citus-worker1');

SELECT citus_add_node('citus-worker2', 5432)
WHERE NOT EXISTS (SELECT FROM pg_dist_node WHERE nodename = 'citus-worker2');