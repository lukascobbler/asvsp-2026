"""
TODO somthing like this, when this is implemented:

CALL lakehouse.system.rewrite_data_files('bronze.orders')
CALL lakehouse.system.expire_snapshots('bronze.orders', TIMESTAMP '<7 days ago>')
CALL lakehouse.system.remove_orphan_files('bronze.orders')
"""
