#!/bin/bash
# Simple script to back up the SQLite database
DATE=$(date +%Y-%m-%d_%H-%M-%S)
BACKUP_DIR="./backups"
mkdir -p $BACKUP_DIR
cp cloud_ops.db "$BACKUP_DIR/cloud_ops_backup_$DATE.db"
echo "Backup successfully created: $BACKUP_DIR/cloud_ops_backup_$DATE.db"
